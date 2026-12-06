# Verify a revision against its promises

Use for actual reviewer responses, author revision plans, and follow-up mentoring. For one small issue, the same reasoning can fit in a few sentences; no ledger or new directory is required.

## Preserve the question and the round

Retain the supplied comment identifier and split independently answerable requests into subpoints, such as `R1-C2a` and `R1-C2b`. Preserve the parent wording in the authorized local record. Do not silently drop a request when grouping similar comments from several reviewers.

For each subpoint, connect:

`request → concern [inference/confidence] → chosen action → promised outcome → current evidence/location → resolution`

Keep the response's commitment state separate from verification:

- **Completed claim:** the author says the action has happened; inspect it.
- **Planned:** a next action, not a result that may be described in the past tense.
- **Deferred:** an explicit postponement with reason and consequence for the claim.
- **Reasoned disagreement:** an answer supported by evidence; a manuscript change is not required merely to make every row look complete.

## Establish the comparison

Identify the version sent to the reviewer and the current version using supplied files, tags, or commits. Record the versions inspected. If revisions already started, obtain the submitted version from existing history; do not treat the current manuscript as its own pre-revision baseline. A read-only Git comparison is usually sufficient; do not create manuscript copies unnecessarily.

When the baseline is unavailable, assess what the current text says, but mark whether it is new as unknown. Missing access is not evidence that the author failed to revise. Refresh section and equation references after reorganization.

Where versions are available, describe the observed action as added, corrected, clarified, relocated, or already present. These descriptions explain the evidence; they do not replace the scientific verification status.

## Check both occurrence and adequacy

| Layer | What to inspect | What it cannot establish |
|---|---|---|
| Coverage | Every supplied request and each response promise has a disposition | That the response answers the scientific question |
| Occurrence | Exact current passage, equation, result, figure, or source; comparison with the baseline when available | That any changed byte or existing file is a sufficient revision |
| Adequacy | The change addresses the concern under the stated assumptions, comparison conditions, and evidence limits | General correctness beyond the inspected proof, data, and scope |

Examples:

- A file changed only in its caption: do not credit a promised proof repair.
- A requested limitation was moved to another section: confirm its current location and reader visibility; movement alone is not new evidence.
- A plot exists in both versions: inspect the protocol and result before saying a robustness experiment was added.
- A quoted replacement sentence exists, but the response names the wrong section: correct the location, then assess the sentence's scientific content.
- A reference identifier resolves: open the relevant proposition before treating it as support for the author's claim.

For numeric promises, inspect the underlying result, conditions, metric, units, comparison target, and uncertainty where relevant. A response letter or a generated summary cannot verify itself. For a proof repair, inspect the replaced step and its dependencies, not just a new lemma heading.

## Use existing verification statuses precisely

Keep Peerward's existing statuses:

- **verified:** the available evidence supports the promised action and its resolution of the concern. Qualify separately when newness is unknown because no baseline is available.
- **partial:** a relevant action occurred, but a material part of the concern remains or the change is weaker than promised.
- **response-only:** the letter explains or promises a manuscript action that has not been verified. A completed claim contradicted by the inspected manuscript is a failure, not an innocent future task.
- **not-found:** the claimed artifact or location is absent from the material actually inspected. State coverage limits before treating this as global absence.
- **uncertain:** a needed baseline, result, proof step, source, or interpretation cannot be assessed.

A supported disagreement can be verified as an answer without claiming an edit occurred. Deferred work remains deferred; state whether a narrower current claim resolves the concern or leaves it open.

For a substantial round, use a table with subpoint ID, response commitment, action, current locator, baseline comparison, adequacy evidence, verification status, and remaining work. Preserve earlier decisions across rounds; changed evidence invalidates dependent completion claims until rechecked.

## Repair the response after checking

Make tense and scope match the evidence. Separate what was done, what is proposed, and what will not be done. Give the direct answer, supporting evidence, actual manuscript location, and remaining limitation. Retain unresolved points visibly; do not make a complete-looking letter by inventing numbers or hiding failed experiments.

Only report numerical response scores when requested. A verification request normally needs dispositions and fixes, not a global grade. Use [revision-closure.md](revision-closure.md) to decide what necessary work remains.

For optional text-presence checks on a large round, see [revision-checker.md](revision-checker.md). These checks cannot assign scientific adequacy or a `verified` status.
