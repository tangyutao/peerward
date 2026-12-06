# Optional mechanical revision checker

Use this helper only when exact textual anchors would help verify completed
revision promises. It is not required for ordinary review or mentoring. No
ledger is needed unless this helper is useful for the task.

The Python standard-library script is read-only. It does not call a network,
run subprocesses, compile LaTeX, execute manuscript code, or write manuscript
files. It prints item IDs and fixed diagnostic codes, without manuscript text,
notes, or file paths.

From the repository root, try the entirely fictional example:

```console
python peerward/scripts/check_revision.py --root examples/revision-check ledger.json
```

## Input version 1

```json
{
  "schema_version": 1,
  "items": [
    {
      "id": "R1-1",
      "commitment": "completed",
      "current": {"path": "current.tex", "quote": "The graph is weight-balanced."},
      "baseline": {"path": "baseline.tex"},
      "evidence_note": "Check separately whether this condition resolves the concern."
    },
    {
      "id": "R1-2",
      "commitment": "planned",
      "evidence_note": "The constant-bias experiment has not been run."
    }
  ]
}
```

Top-level keys are exactly `schema_version` and `items`. Each item has a unique
`id` and one `commitment`: `completed`, `planned`, `deferred`, or `disagreement`.
IDs use 1–80 ASCII letters, digits, underscores, periods, or hyphens and begin
with a letter or digit. Unknown fields, duplicate IDs/JSON keys, invalid types,
and unsupported schema versions are input errors.

- `completed` requires a nonempty `current.path` and literal `current.quote`.
  A `baseline` object is optional, with exactly one `path` field.
- Other commitments require a nonempty `evidence_note` explaining their status
  or reason. They do not imply a completed change and need no file anchor.
  Optional file anchors still undergo input validation; their presence is not
  evaluated as evidence of completion.
- `evidence_note` is optional for completed items. Its content is never evaluated
  or printed. A note alone cannot establish a completed change.

All paths, including the ledger name, must be relative to the explicit `--root`.
Absolute/drive-qualified paths, `..`, and symlinks escaping that root are rejected.
Text inputs must be regular `.md`, `.txt`, `.tex`, or `.csv` files encoded as
UTF-8 (an optional BOM is accepted), without NUL characters. Unsupported file
types, unavailable files, invalid UTF-8, and oversized inputs fail closed before
any positive findings are emitted. Limits are 1 MiB for the JSON ledger, 2 MiB
per text file, 32 MiB across distinct text files, 500 items, and 16,384 characters
per quote or note.

## Interpret the findings

For completed items, the checker searches the current file for the exact quote,
normalizing only newline conventions. It compares the supplied files and searches
the whole baseline for the same quote, even if the passage moved to a new section.

| Code | Mechanical meaning |
|---|---|
| `CURRENT_QUOTE_PRESENT` | The literal quote occurs in the current file. |
| `CURRENT_QUOTE_MISSING` | The claimed anchor does not occur: a failure. |
| `FILES_IDENTICAL` | The complete supplied file bytes are identical: a completed-change claim needs correction or different evidence. |
| `FILES_DIFFER` | File bytes differ; the change may be irrelevant, formatting, or relocation. |
| `QUOTE_ALREADY_IN_BASELINE` | This anchor cannot demonstrate new text; it may have been relocated or retained. A warning, since relevant changes may exist elsewhere. |
| `QUOTE_ABSENT_FROM_BASELINE` | The literal current anchor is absent from this baseline; this does not establish a new scientific result. |
| `BASELINE_MISSING_NEWNESS_UNKNOWN` | Current presence can be checked, but change/newness cannot. |
| `NO_COMPLETED_CHANGE_CLAIM` | Planned, deferred, or disagreement; never treated as completed. |

Exit status is **0** if there are no mechanical failures (warnings may remain),
**1** for mechanical failures, and **2** for invalid or unreadable inputs. A warning
with exit status 0 does not establish revision closure. The
output always labels the check `mechanical-only`; it has no semantic `verified`
or submission-readiness verdict. An unchanged file can still contain a valid
existing answer: correct the response's claim of a completed manuscript change
and assess that answer separately.

## Required human/agent interpretation

Independently compare each atomic reviewer concern and response promise with
the relevant manuscript, baseline, and supporting artifacts. Decide whether the
change is added, corrected, clarified, relocated, or already present, and whether
it actually addresses the concern. Inspect assumptions, quantities, direction,
claim strength, and remaining limits. A literal match or new phrase is insufficient.

The helper cannot check semantic adequacy, mathematical correctness, full comment
coverage, whether the baseline is the correct revision, changes beyond the supplied
files, figures/data not opened by it, or the truth of notes and commitments. It
does not recognize paraphrases or prove that text was newly authored. A zero
exit status proves none of these. Missing baselines remain an explicit limit;
never substitute current presence for verified revision history.
