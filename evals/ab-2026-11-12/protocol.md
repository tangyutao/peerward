# Exploratory paired evaluation: 2026-11-12

## Question and versions

Does the current Peerward instruction package improve answers relative to the pre-update repository package at commit `82c3bfb92f3b82301df7e85ee99a011e5ab55d56`?

This baseline already includes intent-aware routing. It isolates the latest update rather than conflating it with older changes absent from the previously installed initial release.

The packages are frozen outside the working tree before answers are generated. Their relative file names and contents are hashed. Version identities are hidden behind opaque runner labels; judges receive only anonymous answer pairs. No skill files are revised during the trial.

## Tasks and generation controls

- An independent fresh-context designer creates eight wholly synthetic, self-contained tasks without reading either skill or earlier evaluation cases: four ordinary research-writing tasks, two complex-evidence tasks, and two scope/completion tasks.
- Each task has four predeclared criteria, scored 0, 1, or 2, and explicit critical failures. Correct answers must follow from supplied evidence, not external mathematical knowledge.
- The prompts and rubrics are frozen and hashed before generation. Runners see only the prompts and their assigned package; judges receive the rubrics. All cases are retained regardless of result.
- Fresh-context runners use the same inherited model and reasoning configuration, identical generation instructions, material, tool limits, and response budget. Each runner reads only its assigned package and the case prompts. No web, external literature, manuscript execution, editing, or skill installation is allowed.
- Run two fresh repetitions per version, producing 32 answers. Each repetition is a new agent. Within a repetition the cases share a runner context; this is a limitation, not eight independent sessions.
- Answers are delivered in Chinese with a common maximum of 500 Chinese characters per case, except equations and essential short replacements. This limit is a shared resource constraint, not a scoring reward.

The tool does not expose a pinned provider model build, temperature, random seed, or exact per-answer token and latency accounting. The experiment controls what the host exposes and records the rest as unavailable.

## Blind assessment

Two fresh-context judges inspect the same anonymous pairs against the frozen rubric. Answer positions are randomized per pair and reversed for the second judge. Judges cannot inspect the packages, version mapping, generation history, or each other's results. They identify evidence for each score and any critical failure; length and wording alone are not quality.

The two repetitions are assessed in sequential eight-pair packets as generation finishes. A judge's first-packet scores are retained unchanged when the second packet is delivered. Both judges see the same answer content with reversed A/B positions.

Primary descriptive measures:

1. Mean rubric score out of eight, with per-task paired differences.
2. Critical-failure counts, reported separately rather than hidden by a total.
3. Pairwise wins, ties, and losses under the rubric for each judge.
4. Disagreements between judges and consistency across the two repetitions.

Answer length is recorded only as a rough burden measure. It is not a substitute for correctness or a token-cost measurement. Judge scores are subjective assessments of synthetic artifacts, not calibrated psychometrics.

## Interpretation and next evidence

A larger score with fewer critical failures and no material regression would support a narrow claim of improvement on these tasks. A tie, ceiling effect, inconsistent repetitions, or reviewer disagreement must be reported. Do not discard inconvenient cases or tune the skill on this set and then report the same set as unseen validation.

Eight tasks with two repetitions are an exploratory study. Two model judges are correlated raters, not additional independent task samples. No significance, acceptance-probability, or broad real-manuscript claim follows from this trial.

Operational note: three initial runner attempts could not read an ephemeral sandbox directory and produced no answers. The identical frozen packages were reconstructed in a shared workspace and their hashes checked against the original snapshot hashes. All counted answers come from four fresh replacement runners; infrastructure failures are disclosed but are not scored as skill-answer errors.

For stronger evidence, freeze a larger held-out set of authorized, de-identified real manuscript revisions with expert-verified outcomes, use a genuinely isolated session for every task, run several repetitions with a pinned model configuration, and obtain blinded domain-expert judgments. Keep a development set separate from the final validation set. Evaluate both benefits and regressions before adopting further changes.
