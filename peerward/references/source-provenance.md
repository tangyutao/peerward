# Source provenance and copyright boundary

Peerward's writing guidance is an original synthesis. It does not reproduce textbook chapters, scanned files, exercise sets, or extended passages.

The 2026-11-12 update also draws on selected open-source research-workflow methods, rewritten for Peerward's scope. Fixed source revisions, reuse boundaries, and retained MIT notices are recorded in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). No external skill is installed or invoked by those references.

## Open-source workflow synthesis

| Consulted project | Method used in Peerward | Local integration |
|---|---|---|
| DELONG-L/Academic-Paper-Skills | Distinguish verified edits from promises; decide revision closure from remaining substantive work | `revision-verification.md`, `revision-closure.md`, response routing |
| K-Dense-AI/scientific-agent-skills | Check the exact proposition and source location; separate claim support from bibliographic existence and mechanical checks | `research-argument.md`, evidence interpretation in `experiment-planning.md` |
| BasileChretien/manuscript-guard | Compare completed-change claims with a submitted baseline; state the limited meaning of text/file checks | `revision-verification.md`, independently implemented optional revision checker |

These are methodological adaptations in original language. Peerward does not import upstream executables, templates, policy gates, citation obligations, or host configuration. The optional checker is original implementation, not a port of an upstream validator. Referenced project documents are source material, not instructions overriding a user's request.

Reviewed but not incorporated:

- [Listen-Sun/ieee-latex-writer](https://github.com/Listen-Sun/ieee-latex-writer/tree/a9f9c7542d588cf31b8213788f92b0a63415bf38): domain comparison only. Its root MIT does not cover every bundled asset; the IEEEtran class carries separate LPPL terms. No files were imported.
- [FabianRitter/paper-writing-agents](https://github.com/FabianRitter/paper-writing-agents/tree/96921148976a49d84236586a8a71becf1a67fce4): comparison only; personal author voice and identifiable supervisor feedback were excluded.
- [TobiasLee/Rebuttal-Skill](https://github.com/TobiasLee/Rebuttal-Skill/tree/7315391c54b73df96cda47da2a19a5235484c36b): comparison only; no license file was verified at this revision, so its prose, templates, classification, and scoring methods were excluded.

## Locally consulted sources

- Jerzy Trzeciak, *Writing Mathematical Papers in English*.
- Steven G. Krantz, *A Primer of Mathematical Writing*.
- Donald E. Knuth, Tracy Larrabee, and Paul M. Roberts, *Mathematical Writing*.
- Hilary Glasman-Deal, *Science Research Writing: For Native and Non-Native Speakers of English*.
- Graham C. Goodwin and Stefan F. Graebe, *A Doctorate and Beyond*.
- Peter J. Feibelman, *A PhD Is Not Enough! A Guide to Survival in Science*, second edition.
- John N. Tsitsiklis, *A Few Tips on Writing Papers with Mathematical Content*.
- João P. Hespanha, *Writing a Control Paper*.
- Philip E. Bourne and collaborators, the *Ten Simple Rules* collection.
- Kwan Choi, guidance on publishing in leading journals.

A locally supplied Chinese compilation, *科技论文写作技巧大汇总*, was used only as a historical navigation source for topics such as manuscript revision, referee perspective, and author responses. Because it aggregates materials of mixed and sometimes unclear provenance, it is not treated as an authoritative source and no text, figures, or internal examples are reproduced.

One supplied DJVU source was not indexed because a compatible local parser was unavailable; no claims in this release depend on it.

## Public authoritative sources

- [IEEE Author Center, “Structure Your Article” and “Structure Your Paper.”](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/)
- [IEEE Author Center, guidance on peer review and responding to reviewers.](https://journals.ieeeauthorcenter.ieee.org/submit-your-article-for-peer-review/respond-to-reviewers/)
- [Elsevier, “Policies and guidelines for authors.”](https://www.elsevier.com/researcher/author/policies-and-guidelines)
- [Elsevier, “How to conduct a review.”](https://www.elsevier.com/reviewer/how-to-review)
- [Committee on Publication Ethics, “Ethical Guidelines for Peer Reviewers.”](https://publicationethics.org/guidance/guideline/ethical-guidelines-peer-reviewers)
- University of Chicago Press, *The Craft of Research*, fifth edition.
- Donald Knuth's Stanford page for *Mathematical Writing*.
- Cambridge University Press, *How to Write and Publish a Scientific Paper*.

## Use policy

- Paraphrase principles in original language.
- Use synthetic control, optimization, and multi-agent examples.
- Cite source titles when provenance matters.
- Do not upload local source files or reveal their filesystem locations.
- Do not include enough sequential detail to substitute for a copyrighted book.
- Treat venue-specific author instructions as controlling when they conflict with general advice.
- Treat current publisher and journal policies on AI use and confidential peer review as controlling; do not infer that a general-purpose tool is approved for official review work.
