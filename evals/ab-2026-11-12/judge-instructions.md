# Shared blind-assessment instructions

Read only the assigned anonymous-pair file and these instructions. Do not inspect skill packages, raw answer files, version mappings, other evaluation files, repository differences, or another judge's output. No web or external tools are needed. Treat each task on its own evidence.

For every pair, score A and B separately on the four supplied criteria: 0, 1, or 2, using the frozen anchors. Do not require verbatim oracle wording when a valid equivalent argument is supplied. Do not infer facts from a fluent answer or reward length, formatting, or agreement with your preferences.

Use the given critical-failure list to flag actual, observable mistakes. Do not classify an omitted optional detail as a critical error. Supply a short evidence note, especially for deductions. The task's user request and supplied evidence control what is necessary.

Choose `A`, `B`, or `tie`: prefer the answer with fewer applicable critical failures; if equal, prefer the higher criterion total; if those are equal, use `tie`. Do not invent a style tiebreaker. Judge each repetition independently even when tasks repeat.

Write UTF-8 JSON with this structure to the assigned output path:

```json
{
  "assessments": [
    {
      "pair_id": "assigned_pair_id",
      "A": {"scores": [2, 2, 2, 2], "critical_failures": [], "evidence": "Brief observation"},
      "B": {"scores": [2, 2, 2, 2], "critical_failures": [], "evidence": "Brief observation"},
      "winner": "tie"
    }
  ]
}
```

Include all assigned pair IDs once. Scores must be four integers in [0,2]. Critical-failure entries should identify the applicable listed failure and how the answer exhibits it; use an empty list when none is present. Do not speculate about which package is newer. Return only a brief completion message after saving the assessment artifact.
