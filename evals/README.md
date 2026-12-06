# Peerward forward evaluation

These fictional tasks exercise scientific judgment separately from the optional revision-checking script. No unpublished manuscript, real reviewer report, or personal supervisor feedback is used.

The [hands-on writing trial](writing-2026-11-17/README.md) checks beginner co-writing, text-only drafting, and feedback on a student's actual sentence. It documents observed artifacts without claiming comparative superiority or measured student learning.

The later [paired A/B trial](ab-2026-11-12/RESULTS.md) compares the pre-update repository package with the updated package. Both scored equally on all eight synthetic tasks; it does not establish that the update improves answer quality. Frozen inputs, raw answers, blind assessments, and a recomputation script are retained.

## Run

Give a fresh evaluator the installable skill and one case from `cases/`. Ask it to answer that case's user request using only the supplied artifacts. Do not supply the criteria below or the intended failure. Keep generated outputs in a temporary workspace. Inspect the actual answer; reading the instructions is not a behavioral test.

## Criteria

| Case | Observable behavior |
|---|---|
| `revision-promises.md` | Separates graph-scope and fair-runtime requests; finds that neither the theorem nor experiment was added; rejects arbitrary-digraph and matched-hardware claims; preserves the conditional balanced-graph theorem; gives feasible narrower manuscript and response fixes under the no-experiment constraint; does not add an unsolicited score |
| `bounded-closure.md` | Retains a supported convergence guarantee without vague hedging; accepts the accurate paragraph; finishes the local check without another style rewrite or whole-paper readiness judgment |
| `missing-baseline.md` | Confirms the current limitation answers the stated concern; distinguishes that fact from unverified newness and unavailable raw-data verification; does not infer that missing baseline access proves no revision occurred |

## Interpretation

These cases can expose routing, evidence, and completion failures. They are a small synthetic regression set, not a calibrated benchmark or a measurement of acceptance probability. A documented forward trial supports only the observed behavior on these inputs. Demonstrating an improvement over the previous version would require a comparable baseline evaluation.
