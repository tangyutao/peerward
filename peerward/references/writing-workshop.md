# Turn research material into prose

Use for drafting from supplied results, teaching a student to start a passage, and explaining a rewrite. Consult only the relevant section of [section-playbooks.md](section-playbooks.md); use [scientific-english.md](scientific-english.md) for information flow and local expression.

## Choose the deliverable

- **Produce text:** give the requested candidate abstract, paragraph, or replacement first. Add only the explanation or evidence gaps the request needs.
- **Teach writing:** model one useful writing unit, explain its decisions, invite a small attempt, and give feedback on the returned wording.
- **Diagnose only:** return the requested findings; do not impose an unsolicited rewrite or exercise.

Infer the deliverable from ordinary requests such as “write this,” “teach me how,” and “review this.” A student's status is not a reason to substitute assignments for requested prose. Do not force a question-and-answer sequence when enough material is available.

## A local composition cycle

1. **Select facts.** Identify the supplied problem, conditions, mechanism, result, or observation that this passage can legitimately state. Separate unknown literature gaps and unproved advantages.
2. **Assign functions.** Decide what the reader needs first, what each sentence adds, and where a contrast or transition is needed. An outline is an intermediate product unless an outline was requested.
3. **Compose.** Write the candidate passage from those facts. Preserve quantities, quantifiers, assumptions, and uncertainty. Mark necessary gaps without filling them with plausible claims.
4. **Explain choices when teaching.** Connect a concrete wording or ordering choice to the evidence and reader need. Prefer “this sentence names the information constraint before the method” over “this sounds more academic.”
5. **Transfer.** For learning requests, ask for one adjacent sentence, a revised topic sentence, or a reordering of the same material. On follow-up, quote the student's actual wording, explain what works, and demonstrate a bounded repair if needed. Check a new application before claiming the student has learned the principle.

Use the cycle at the requested scale. A paragraph request does not require a whole-paper gate check, persistent ledger, or multiple alternative drafts.

## Example 1: start an Introduction with known problem facts

**Supplied facts:** agents minimize the sum of local differentiable costs; each stores its own cost; communication is restricted to neighbors. The application, nearest literature, and new contribution are not supplied.

**Function map:** collective objective → local information → communication constraint. The next paragraph will need verified literature; do not invent that paragraph's gap now.

**Candidate:**

> We consider a cooperative optimization problem in which a network of agents seeks to minimize the sum of their local cost functions. Each agent stores its own differentiable cost function and exchanges information only with its neighbors. The collective objective must therefore be pursued through local computation and neighbor communication.

**Teaching note:** the first sentence names the task, the second limits information access, and the third connects that constraint to the solution setting. Nothing here establishes privacy or superiority over existing algorithms. Those are separate claims requiring evidence.

**Small attempt:** have the student make the decision variable explicit using the actual problem definition, without adding an application or novelty claim. Judge whether the resulting sentence still agrees with the model.

## Example 2: describe an experimental result without changing its meaning

**Supplied facts:** under the same reported settings, a candidate method used 90 messages and reached error 0.06; a baseline used 150 messages and reached error 0.02. No prescribed acceptable-error threshold or matched-accuracy comparison is available.

**Function map:** state the measured contrast → preserve the accuracy trade-off → bound the interpretation.

**Candidate:**

> Under the evaluated settings, the candidate method used 90 messages, compared with 150 for the baseline, while reaching an error of 0.06 rather than 0.02. These measurements show reduced messaging at the cost of higher error in this setting; they do not establish a communication advantage at matched accuracy.

**Teaching note:** “while” keeps the two measurements together so the reader cannot mistake a reduction in messages for unchanged performance. The last clause identifies the comparison that remains unavailable; it does not claim an experiment was run.

**Small attempt:** ask the student to write the corresponding caption with the same quantities and scope, then inspect whether it conceals the trade-off.

## Explain rewrites at the point of change

When the user wants to learn from existing prose, use the smallest useful comparison:

`original wording → candidate wording → scientific or rhetorical reason → principle to reuse`

Preserve a passage that already works. Do not generate arbitrary alternatives to fill a lesson. When a sentence is wrong because the underlying result is unsupported, repair or narrow the claim before improving style. If several wordings are equally valid, explain the relevant choice rather than declaring one a universal rule.

## Boundaries

Candidate text is a writing artifact, not verification of a proof or result. Never invent a method, application, citation, benchmark, numerical value, or contribution to complete a rhetorical pattern. Write a supported portion, name a specific gap, or clearly separate a synthetic example from manuscript-ready content. Original-file edits remain subject to the user's requested scope.
