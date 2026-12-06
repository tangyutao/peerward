# Choose experiments that answer a scientific doubt

Use when a reviewer or author asks for additional validation, or when several possible experiments compete for time. Reuse the existing theory/experiment/comparison/explanation/scope-correction categories; do not create another scoring system.

## Choose the action before the protocol

1. Name the specific claim and uncertainty. Does the question concern correctness, mechanism, comparative advantage, robustness, or applicability?
2. Inspect evidence already available. A clearer explanation may suffice; a theorem gap needs a derivation or a narrower theorem, even if simulations look persuasive.
3. Identify the smallest interpretable contrast that could change the scientific conclusion. Avoid adding plots solely to demonstrate effort.
4. Rank necessary work by centrality, unresolved evidence, likely information gained, dependencies, and feasible cost. A repeated concern is a useful signal, not proof that the criticism is correct.

Use supplied deadlines and resources. If they are unknown, state the dependency rather than inventing a run time or compute budget. Do not infer an acceptance probability from reviewer scores.

## Minimum experiment brief

For each recommended experiment, specify only the fields applicable to it:

| Field | Decision it supports |
|---|---|
| Claim and concern IDs | Which uncertainty the result would reduce |
| Controlled contrast | What changes and what remains comparable |
| Baseline and fairness | Comparable information, preprocessing, tuning, resources, and stopping criteria; explain unavoidable differences |
| Metric and conditions | Which quantity, units, operating range, and failure boundary matter |
| Repetition or uncertainty | Appropriate seeds, instances, variability, or deterministic coverage; do not impose random seeds on a deterministic proof example |
| Evidence to retain | Actual logs, tables, scripts, or derivations needed to inspect the result |
| Interpretation | What supportive, negative, mixed, or inconclusive outcomes would permit the author to claim |
| Fallback | Existing explanation, explicit limitation, narrower claim, or substantive work deferred |

Define the question and interpretation before seeing outcomes. Any decision threshold must have a scientific rationale; do not choose it after a favorable run.

## Separate the next actions

- **Necessary now:** resolves a central evidence gap with an interpretable and feasible test or derivation.
- **Existing evidence or clarification:** locate and explain what already answers the question.
- **Optional extension:** adds breadth after the current claim is adequately supported.
- **Deferred substantive work:** cannot be completed credibly under the constraints; keep the unresolved consequence visible.

If no new experiment can be run, still complete supported corrections and explain what must be narrowed. Infeasibility does not turn missing evidence into a result.

## Interpret before writing the response

Check the completed protocol against the planned comparison. Report failures and departures that affect interpretation. A negative result can justify a narrower claim; an inconclusive result cannot establish equivalence or robustness. Carry the resulting scope through the abstract, contribution list, theorem interpretation, figures, conclusion, and response letter.

Synthetic example: a disturbance sweep for one weight-balanced graph may test disturbance sensitivity in that setting. It cannot establish convergence for every directed graph or replace a missing graph-theoretic proof.
