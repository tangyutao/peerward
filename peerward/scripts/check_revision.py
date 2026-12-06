#!/usr/bin/env python3
"""Optional, read-only checks of exact revision anchors. No semantic verdicts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys

SCHEMA_VERSION = 1
MAX_LEDGER_BYTES = 1_048_576
MAX_TEXT_BYTES = 2_097_152
MAX_TOTAL_TEXT_BYTES = 33_554_432
MAX_ITEMS = 500
MAX_QUOTE_CHARS = 16_384
TEXT_SUFFIXES = {".md", ".txt", ".tex", ".csv"}
COMMITMENTS = {"completed", "planned", "deferred", "disagreement"}
ID_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z")


class InputError(Exception):
    def __init__(self, code: str, item_id: str | None = None):
        self.code = code
        self.item_id = item_id


def finding(item_id: str | None, level: str, code: str) -> dict:
    return {"id": item_id, "level": level, "code": code}


def report(findings: list[dict]) -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "check": "mechanical-only",
        "findings": findings,
        "counts": {level: sum(f["level"] == level for f in findings)
                   for level in ("info", "warning", "fail", "input-error")},
    }


def resolve_inside(root: Path, relative: str, suffixes: set[str],
                   item_id: str | None = None) -> Path:
    if (not isinstance(relative, str) or not relative or "\x00" in relative
            or any(0xD800 <= ord(char) <= 0xDFFF for char in relative)):
        raise InputError("INVALID_PATH", item_id)
    windows = PureWindowsPath(relative)
    posix = PurePosixPath(relative)
    parts = relative.replace("\\", "/").split("/")
    if (windows.drive or windows.root or posix.is_absolute()
            or ".." in parts or ":" in relative):
        raise InputError("PATH_OUTSIDE_ROOT", item_id)
    candidate = root.joinpath(*parts)
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except ValueError:
        raise InputError("PATH_OUTSIDE_ROOT", item_id) from None
    except (OSError, RuntimeError):
        raise InputError("FILE_UNAVAILABLE", item_id) from None
    if not resolved.is_file():
        raise InputError("NOT_A_FILE", item_id)
    if candidate.suffix.lower() not in suffixes or resolved.suffix.lower() not in suffixes:
        raise InputError("UNSUPPORTED_FILE_TYPE", item_id)
    return resolved


def read_bytes(path: Path, limit: int, item_id: str | None = None) -> bytes:
    try:
        with path.open("rb") as stream:
            data = stream.read(limit + 1)
    except OSError:
        raise InputError("FILE_UNREADABLE", item_id) from None
    if len(data) > limit:
        raise InputError("FILE_TOO_LARGE", item_id)
    return data


def decode_text(data: bytes, item_id: str | None = None) -> str:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeError:
        raise InputError("INVALID_UTF8", item_id) from None
    if "\x00" in text:
        raise InputError("NOT_PLAIN_TEXT", item_id)
    return text.replace("\r\n", "\n").replace("\r", "\n")


def reject_duplicates(pairs: list[tuple]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise InputError("DUPLICATE_JSON_KEY")
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise InputError("INVALID_JSON")


def load_ledger(data: bytes) -> dict:
    try:
        ledger = json.loads(decode_text(data), object_pairs_hook=reject_duplicates,
                            parse_constant=reject_constant)
    except (ValueError, RecursionError):
        raise InputError("INVALID_JSON") from None
    if not isinstance(ledger, dict) or set(ledger) != {"schema_version", "items"}:
        raise InputError("INVALID_SCHEMA")
    if type(ledger["schema_version"]) is not int or ledger["schema_version"] != SCHEMA_VERSION:
        raise InputError("UNSUPPORTED_SCHEMA_VERSION")
    items = ledger["items"]
    if not isinstance(items, list) or not 1 <= len(items) <= MAX_ITEMS:
        raise InputError("INVALID_ITEMS")
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise InputError("INVALID_ITEM")
        item_id = item.get("id")
        if not isinstance(item_id, str) or not ID_PATTERN.fullmatch(item_id):
            raise InputError("INVALID_ID")
        if item_id in seen:
            raise InputError("DUPLICATE_ID", item_id)
        seen.add(item_id)
        if set(item) - {"id", "commitment", "current", "baseline", "evidence_note"}:
            raise InputError("UNKNOWN_ITEM_FIELD", item_id)
        commitment = item.get("commitment")
        if not isinstance(commitment, str) or commitment not in COMMITMENTS:
            raise InputError("INVALID_COMMITMENT", item_id)
        if "evidence_note" in item and (not isinstance(item["evidence_note"], str)
                                         or not item["evidence_note"].strip()
                                         or len(item["evidence_note"]) > MAX_QUOTE_CHARS):
            raise InputError("INVALID_EVIDENCE_NOTE", item_id)
        if commitment != "completed" and "evidence_note" not in item:
            raise InputError("REASON_REQUIRED", item_id)
        if commitment == "completed" and "current" not in item:
            raise InputError("CURRENT_REQUIRED", item_id)
        for key, fields in (("current", {"path", "quote"}), ("baseline", {"path"})):
            if key not in item:
                continue
            entry = item[key]
            if not isinstance(entry, dict) or set(entry) != fields:
                raise InputError("INVALID_ANCHOR", item_id)
            if not isinstance(entry["path"], str) or not entry["path"]:
                raise InputError("INVALID_PATH", item_id)
            if key == "current":
                quote = entry["quote"]
                if (not isinstance(quote, str) or not quote.strip()
                        or len(quote) > MAX_QUOTE_CHARS or "\x00" in quote):
                    raise InputError("INVALID_QUOTE", item_id)
        if "baseline" in item and "current" not in item:
            raise InputError("BASELINE_WITHOUT_CURRENT", item_id)
    return ledger


def check(root: Path, ledger_name: str) -> tuple[dict, int]:
    """Return machine-readable findings and exit code; never write source files."""
    try:
        try:
            root = root.resolve(strict=True)
        except (OSError, RuntimeError):
            raise InputError("INVALID_ROOT") from None
        if not root.is_dir():
            raise InputError("INVALID_ROOT")
        ledger_path = resolve_inside(root, ledger_name, {".json"})
        ledger = load_ledger(read_bytes(ledger_path, MAX_LEDGER_BYTES))
        # Validate and read all supplied files before returning any positive findings.
        prepared = []
        cache = {}
        total_bytes = 0
        for item in ledger["items"]:
            contents = {}
            for key in ("current", "baseline"):
                if key not in item:
                    continue
                path = resolve_inside(root, item[key]["path"], TEXT_SUFFIXES, item["id"])
                if path not in cache:
                    raw = read_bytes(path, MAX_TEXT_BYTES, item["id"])
                    total_bytes += len(raw)
                    if total_bytes > MAX_TOTAL_TEXT_BYTES:
                        raise InputError("TOTAL_TEXT_TOO_LARGE", item["id"])
                    cache[path] = (raw, decode_text(raw, item["id"]))
                contents[key] = cache[path]
            prepared.append((item, contents))
        findings = []
        for item, contents in prepared:
            item_id = item["id"]
            if item["commitment"] != "completed":
                findings.append(finding(item_id, "info", "NO_COMPLETED_CHANGE_CLAIM"))
                continue
            current_raw, current = contents["current"]
            quote = item["current"]["quote"].replace("\r\n", "\n").replace("\r", "\n")
            present = quote in current
            findings.append(finding(item_id, "info" if present else "fail",
                                    "CURRENT_QUOTE_PRESENT" if present else "CURRENT_QUOTE_MISSING"))
            if "baseline" not in contents:
                findings.append(finding(item_id, "warning", "BASELINE_MISSING_NEWNESS_UNKNOWN"))
                continue
            baseline_raw, baseline = contents["baseline"]
            if current_raw == baseline_raw:
                findings.append(finding(item_id, "fail", "FILES_IDENTICAL"))
            else:
                findings.append(finding(item_id, "info", "FILES_DIFFER"))
            if quote in baseline:
                findings.append(finding(item_id, "warning", "QUOTE_ALREADY_IN_BASELINE"))
            elif present:
                findings.append(finding(item_id, "info", "QUOTE_ABSENT_FROM_BASELINE"))
        return report(findings), int(any(f["level"] == "fail" for f in findings))
    except InputError as error:
        return report([finding(error.item_id, "input-error", error.code)]), 2


class QuietParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        print(json.dumps(report([finding(None, "input-error", "INVALID_ARGUMENTS")])))
        raise SystemExit(2)


def main(argv: list[str] | None = None) -> int:
    parser = QuietParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Explicit directory containing all inputs")
    parser.add_argument("ledger", help="Root-relative UTF-8 JSON ledger")
    args = parser.parse_args(argv)
    result, code = check(args.root, args.ledger)
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
