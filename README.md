# Peerward

[English](README.md) | [简体中文](README.zh-CN.md)

Copy-ready workflows: [Prompt Library](PROMPTS.md) | [中文提示词库](PROMPTS.zh-CN.md) | [Changelog](CHANGELOG.md)

**Guide every draft toward peer review.**

Peerward is an evidence-based AI research-writing mentor for the full lifecycle of a scientific paper. It guides students from research results to a first draft, improves scientific arguments and mathematical exposition, evaluates manuscript quality, generates professional mock reviews, plans reviewer-driven revisions, and verifies response-letter quality.

The name combines *peer* with the directional suffix *-ward*: the system helps move each draft toward the standard expected in supervisor and peer review without claiming to guarantee correctness or acceptance.

It is designed for research in control, optimization, multi-agent systems, autonomous systems, and AI for control. The Skill focuses on why a revision is needed, not merely how a sentence should be polished.

## Latest update

**2026-11-17:** Drafting and guided co-writing now have explicit deliverables. A writing lesson turns supplied evidence into a local candidate passage, explains the sentence choices, and gives the student a small next attempt. A request for finished prose receives candidate prose first; a diagnosis-only request remains a diagnosis. Missing material is identified while supported parts can still be written.

Peerward now separates an edit's presence from its scientific adequacy, checks claim support at the exact source location, plans additional validation around interpretable outcomes, and closes revision when the requested scope is satisfied. An optional offline text checker helps inspect completed-change claims; it cannot establish scientific correctness. Selected open-source workflow methods and retained MIT notices are documented in [source provenance](peerward/references/source-provenance.md) and [third-party notices](peerward/THIRD_PARTY_NOTICES.md).

Peerward now routes requests by the user's intended outcome. Requests asking how to improve a manuscript default to actionable **author revision** guidance; quality scoring and mock-review formats are used when requested. Critical and high-priority diagnoses are converted into a traceable chain from manuscript evidence to revision action and validation. See the [Changelog](CHANGELOG.md).

## Install

Copy the `peerward` directory into your Codex skills directory, then invoke it with:

```text
$peerward help me turn these research notes into a draft paragraph.
```

You can provide research notes, manuscript sections, reviewer comments, response letters, Git history, or versioned LaTeX files. Peerward can help structure a paper from scratch or diagnose an existing one. Missing evidence is reported rather than invented.

If reviewer comments or a response letter are unavailable, Peerward can still reconstruct author-side revision decisions from Git and manuscript diffs. It reports observed changes separately from inferred purposes and never invents reviewer causality.

## Knowledge modes

- evidence-grounded drafting and rewriting from supplied research material;
- guided co-writing, first-draft teaching, and multi-round mentoring;
- research question and argument design;
- paper and section architecture;
- mathematical definitions, notation, theorem statements, and proofs;
- scientific English for multilingual authors;
- evidence-indexed manuscript quality evaluation;
- professional mock peer review;
- reviewer-driven revision and verified response strategy.

Requests distinguish direct drafting, guided co-writing, author revision, quality evaluation, mock review, reviewer revision, response evaluation, and student guidance. The requested deliverable controls the response; being a student does not automatically imply an evaluation or an assignment.

The writing guidance is an original synthesis of established research-writing and mathematical-writing sources. Source titles are recorded for provenance, but copyrighted textbook text is not included.

## How to use the method

Invoke `$peerward` and provide the available evidence together with the decision you need to make. Useful inputs include a research question, manuscript section, LaTeX source, reviewer comments, response letter, or Git revision range. Keep confidential material in your local workspace; do not paste it into public issues or commits.

Peerward analyzes a paper in this order:

1. research question and reader need;
2. claim, reasons, evidence, assumptions, and limitations;
3. paper and section architecture;
4. mathematical definitions, notation, theorems, and proofs;
5. paragraph flow and sentence-level English;
6. reviewer concern, revision action, validation evidence, and response strategy.

The method records the causal chain

```text
reviewer comment → underlying concern → revision strategy
→ actual or proposed modification → validation evidence → transferable lesson
```

It therefore explains **why** a change is needed instead of merely reporting that text, theory, or experiments were added.

### Example prompts

For complete project-context, paper-design, reviewer-response, Git-history, mathematical-audit, privacy-audit, and GitHub-maintenance prompts, see the [Prompt Library](PROMPTS.md).

Write a paragraph together:

```text
$peerward help me write the first paragraph of the Introduction from these research notes. Show one evidence-grounded candidate paragraph, explain each sentence's role, then give me one small revision to try. Mark missing facts without inventing literature or results.
```

Draft directly:

```text
$peerward draft an English abstract from these verified results. Return the candidate abstract first and briefly identify any unresolved information.
```

Plan a paper before drafting:

```text
$peerward turn these research notes into a claim map and paper outline.
```

Revise a manuscript section:

```text
$peerward diagnose the scientific and mathematical weaknesses in this introduction and theorem section. Prioritize structural issues before language polishing.
```

Respond to reviewers:

```text
$peerward analyze these reviewer comments with the related manuscript and response letter. For each concern, recommend a revision, decide whether theory or experiments are needed, and draft a response strategy.
```

Learn from revision history:

```text
$peerward compare these LaTeX revisions or Git commits, identify the key scientific-writing decisions, and extract 3–10 transferable lessons.
```

Expected outputs may include candidate manuscript prose, annotated writing examples, a claim map, revision priorities, section-level actions, theory/experiment/comparison judgments, response-letter guidance, evidence gaps, and a `case_summary.md` when case-level evidence is available.

## Student use

For hands-on writing, start with [From material to a paragraph](PROMPTS.md#19-from-material-to-a-paragraph). The synthetic case in `examples/synthetic-case/` exercises reviewer concerns and revision reasoning; it contains no real manuscript, author, reviewer, institution, submission identifier, or confidential review material.

## Optional revision checks

For substantial response rounds, the [revision checker](peerward/references/revision-checker.md) can check explicit text anchors against current and baseline plain-text files. It is optional; ordinary paragraph advice needs no JSON ledger. It runs locally with Python's standard library and does not modify manuscripts or call external services.

Try the entirely synthetic example from the repository root:

```bash
python peerward/scripts/check_revision.py --root examples/revision-check ledger.json
```

Run the helper's behavioral tests with `python -m unittest discover -s tests -v`. The [forward-evaluation cases](evals/README.md) exercise scientific judgment separately. Mechanical checks and synthetic trials do not establish performance on real manuscripts or predict acceptance. The earlier [eight-task A/B trial](evals/ab-2026-11-12/RESULTS.md) found no answer-quality difference between versions; it did not establish improved writing instruction or student learning.

## Privacy boundary

This repository contains only generalized workflow rules and synthetic teaching data. Do not commit unpublished manuscripts, real reviewer reports, response letters, submission IDs, personal data, local absolute paths, API credentials, or private Git history. See [PRIVACY.md](PRIVACY.md).

For authorship, confidential peer review, AI-use disclosure, scoring limits, and human accountability, see [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md).

## License

MIT License. See [LICENSE](LICENSE).
