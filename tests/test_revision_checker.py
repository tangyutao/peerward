"""Behavior tests for the optional, read-only revision checker."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "peerward" / "scripts" / "check_revision.py"
SPEC = importlib.util.spec_from_file_location("revision_checker", SCRIPT)
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class RevisionCheckerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("baseline.tex", "Original theorem.\n")
        self.write("current.tex", "Original theorem.\nAdded condition.\n")

    def write(self, name, text):
        (self.root / name).write_text(text, encoding="utf-8")

    def item(self, **updates):
        item = {"id": "R1-1", "commitment": "completed",
                "current": {"path": "current.tex", "quote": "Added condition."},
                "baseline": {"path": "baseline.tex"}}
        item.update(updates)
        return item

    def run_check(self, items=None, ledger=None):
        if ledger is None:
            ledger = {"schema_version": 1, "items": items if items is not None else [self.item()]}
        self.write("ledger.json", json.dumps(ledger))
        return checker.check(self.root, "ledger.json")

    def codes(self, result):
        return {f["code"] for f in result["findings"]}

    def test_new_anchor_and_source_files_remain_unchanged(self):
        before = {p.name: p.read_bytes() for p in self.root.glob("*.tex")}
        result, code = self.run_check()
        self.assertEqual(code, 0)
        self.assertIn("QUOTE_ABSENT_FROM_BASELINE", self.codes(result))
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.root.glob("*.tex")})
        serialized = json.dumps(result)
        self.assertNotIn("Added condition", serialized)
        self.assertNotIn(str(self.root), serialized)
        self.assertNotIn("verified", serialized)

    def test_relocation_is_not_new_text(self):
        self.write("baseline.tex", "First.\nExisting condition.\nLast.\n")
        self.write("current.tex", "First.\nLast.\nExisting condition.\n")
        result, code = self.run_check([self.item(current={"path": "current.tex", "quote": "Existing condition."})])
        self.assertEqual(code, 0)
        self.assertIn("QUOTE_ALREADY_IN_BASELINE", self.codes(result))
        self.assertNotIn("QUOTE_ABSENT_FROM_BASELINE", self.codes(result))

    def test_changed_file_with_missing_claimed_anchor_fails(self):
        result, code = self.run_check([self.item(current={"path": "current.tex", "quote": "New experiment."})])
        self.assertEqual(code, 1)
        self.assertIn("CURRENT_QUOTE_MISSING", self.codes(result))

    def test_identical_files_do_not_establish_completed_change(self):
        self.write("baseline.tex", "Added condition.\n")
        self.write("current.tex", "Added condition.\n")
        result, code = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("FILES_IDENTICAL", self.codes(result))

    def test_missing_baseline_is_unknown_not_a_failure(self):
        item = self.item()
        del item["baseline"]
        result, code = self.run_check([item])
        self.assertEqual(code, 0)
        self.assertIn("BASELINE_MISSING_NEWNESS_UNKNOWN", self.codes(result))
        self.assertNotIn("QUOTE_ABSENT_FROM_BASELINE", self.codes(result))

    def test_unfinished_and_disagreed_items_are_never_completed(self):
        for commitment in ("planned", "deferred", "disagreement"):
            with self.subTest(commitment=commitment):
                result, code = self.run_check([{"id": "R2-1", "commitment": commitment,
                                                "evidence_note": "Reason remains explicit."}])
                self.assertEqual(code, 0)
                self.assertEqual(self.codes(result), {"NO_COMPLETED_CHANGE_CLAIM"})
                result, code = self.run_check([{"id": "R2-1", "commitment": commitment}])
                self.assertEqual(code, 2)
                self.assertIn("REASON_REQUIRED", self.codes(result))

    def test_parent_absolute_drive_and_sibling_prefix_paths_are_rejected(self):
        for path in ("../current.tex", str(self.root / "current.tex"), "C:\\private\\draft.tex",
                     "..\\current.tex", "C:current.tex"):
            with self.subTest(path=path):
                result, code = self.run_check([self.item(current={"path": path, "quote": "Added condition."})])
                self.assertEqual(code, 2)
                self.assertIn("PATH_OUTSIDE_ROOT", self.codes(result))

    def test_escaping_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "outside.tex"
            target.write_text("Added condition.", encoding="utf-8")
            try:
                (self.root / "link.tex").symlink_to(target)
            except OSError:
                self.skipTest("Creating symbolic links requires unavailable platform privileges")
            result, code = self.run_check([self.item(current={"path": "link.tex", "quote": "Added condition."})])
            self.assertEqual(code, 2)
            self.assertIn("PATH_OUTSIDE_ROOT", self.codes(result))

    def test_resolved_link_escape_guard_without_symlink_privileges(self):
        original_resolve = checker.Path.resolve
        outside = self.root.parent / "outside.tex"

        def resolve(path, *args, **kwargs):
            if path.name == "link.tex":
                return outside
            return original_resolve(path, *args, **kwargs)

        with patch.object(checker.Path, "resolve", autospec=True, side_effect=resolve):
            result, code = self.run_check([self.item(current={"path": "link.tex", "quote": "Added condition."})])
        self.assertEqual(code, 2)
        self.assertIn("PATH_OUTSIDE_ROOT", self.codes(result))

    def test_schema_version_types_unknown_fields_and_duplicate_ids_fail(self):
        bad_ledgers = [
            {"schema_version": True, "items": [self.item()]},
            {"schema_version": 2, "items": [self.item()]},
            {"schema_version": 1, "items": [self.item(), self.item()]},
            {"schema_version": 1, "items": [self.item(verified=True)]},
            {"schema_version": 1, "items": [self.item(current={"path": "current.tex", "quote": 42})]},
            {"schema_version": 1, "items": [self.item(id="secret\ntext")]},
        ]
        for ledger in bad_ledgers:
            with self.subTest(ledger=ledger):
                result, code = self.run_check(ledger=ledger)
                self.assertEqual(code, 2)
                self.assertEqual(result["counts"]["info"], 0)

    def test_missing_binary_unsupported_and_oversized_files_fail_closed(self):
        (self.root / "binary.txt").write_bytes(b"\xff\xfe")
        self.write("source.py", "Added condition.")
        (self.root / "nul.txt").write_bytes(b"\x00Added condition.")
        for path, expected in (("missing.tex", "FILE_UNAVAILABLE"), ("binary.txt", "INVALID_UTF8"),
                               ("source.py", "UNSUPPORTED_FILE_TYPE"), ("nul.txt", "NOT_PLAIN_TEXT")):
            with self.subTest(path=path):
                result, code = self.run_check([self.item(current={"path": path, "quote": "Added condition."})])
                self.assertEqual(code, 2)
                self.assertIn(expected, self.codes(result))
                self.assertEqual(result["counts"]["info"], 0)
        with patch.object(checker, "MAX_TEXT_BYTES", 4):
            result, code = self.run_check()
            self.assertEqual(code, 2)
            self.assertIn("FILE_TOO_LARGE", self.codes(result))
        with patch.object(checker, "MAX_TOTAL_TEXT_BYTES", 4):
            result, code = self.run_check()
            self.assertEqual(code, 2)
            self.assertIn("TOTAL_TEXT_TOO_LARGE", self.codes(result))

    def test_ledger_limits_duplicate_keys_and_malformed_json_fail(self):
        for text, expected in (("{", "INVALID_JSON"),
                               ('{"schema_version":1,"schema_version":1,"items":[]}', "DUPLICATE_JSON_KEY"),
                               ('{"schema_version":1,"items":NaN}', "INVALID_JSON")):
            with self.subTest(text=text):
                self.write("ledger.json", text)
                result, code = checker.check(self.root, "ledger.json")
                self.assertEqual(code, 2)
                self.assertIn(expected, self.codes(result))
        with patch.object(checker, "MAX_LEDGER_BYTES", 4):
            result, code = self.run_check()
            self.assertEqual(code, 2)
            self.assertIn("FILE_TOO_LARGE", self.codes(result))

    def test_cli_returns_json_without_disclosing_notes_or_paths(self):
        self.run_check([self.item(evidence_note="PRIVATE_NOTE")])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = checker.main(["--root", str(self.root), "ledger.json"])
        self.assertEqual(code, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["check"], "mechanical-only")
        self.assertNotIn("PRIVATE_NOTE", output.getvalue())
        self.assertNotIn(str(self.root), output.getvalue())

    def test_newline_normalization_preserves_literal_anchor_checks(self):
        (self.root / "current.tex").write_bytes(b"Original theorem.\r\nAdded condition.\r\n")
        result, code = self.run_check([self.item(current={"path": "current.tex", "quote": "Original theorem.\nAdded condition."})])
        self.assertEqual(code, 0)
        self.assertIn("CURRENT_QUOTE_PRESENT", self.codes(result))


if __name__ == "__main__":
    unittest.main()
