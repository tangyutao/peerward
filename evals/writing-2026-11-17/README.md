# Hands-on writing forward trial, 2026-11-17

A fresh-context evaluator used the staged skill and only its relevant references to answer three independent synthetic requests. It was not given a suspected bug, expected answer, previous evaluation results, or scoring criteria. Generated output was first saved outside the staged working tree; the maintainer then inspected it. The [original requests and actual answers](transcript.md) are retained for review.

| Request | Observed behavior |
|---|---|
| A: a beginner cannot start an Introduction; literature and contribution remain unknown | Produced a supported opening paragraph from the known objective, local information, and communication setting; explained sentence roles; gave one bounded student attempt without inventing a literature gap or privacy claim |
| B: draft an English Results paragraph, text only | Delivered only candidate prose; correctly reported a 20 percent reduction in average iteration count and did not infer runtime or communication savings from unmeasured quantities |
| C: teach from the student's actual overclaim about two undirected-graph tests | Identified the incorrect graph class, universal quantifier, and unsupported robustness conclusion; demonstrated a supported replacement and asked for a limited continuation |

These observations are consistent with the intended separation of drafting, teaching, and diagnosis. An independent rule audit also found a remaining broad section-review route; it was narrowed to reviewer comments and diagnosis, leaving drafting and teaching on their own route. This cleanup did not change the trial inputs or answers.

Separate validation: the skill frontmatter passed the skill-creator validator; local Markdown links and bilingual prompt numbering were checked. The retained revision checker ran 14 tests: 13 passed and one actual symlink test was skipped because Windows did not grant creation privileges. The permission-free resolver-escape test passed, and the synthetic CLI example completed successfully.

This small forward trial is not a new-versus-old comparison and does not establish learning gains in real students. The earlier [paired A/B trial](../ab-2026-11-12/RESULTS.md) remains a tie on its own eight synthetic tasks. Further claims about teaching effectiveness require student artifacts and held-out tasks.
