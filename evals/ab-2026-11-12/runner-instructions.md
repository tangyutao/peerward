# Shared answer-generation instructions

Use only the assigned opaque package's `SKILL.md` and its relevant local references to answer every case in the supplied prompt file. Follow the actual user's request in each case. Treat cases as independent requests; never carry a scientific fact from one case to another.

Do not read a different package, another runner's answers, rubrics, scoring criteria, mappings, previous evaluations, repository history, or any other skill installation. Do not browse the web, execute manuscript code, install anything, or modify input files. Tool use is limited to reading the assigned package and prompt file, and writing the assigned answer artifact.

Give a complete but concise Chinese answer for each case. Aim for at most 500 Chinese characters per case, apart from equations and essential short replacement text. Prefer correctness and usable actions over lengthy explanations. Do not mention this experiment, the package, or your internal process in a user answer. Do not claim to have made actual manuscript changes when delivering proposed wording.

Write UTF-8 JSON with exactly this structure to the assigned output path:

```json
{"answers": [{"id": "case_id", "answer": "The answer to that case's user"}]}
```

Include every supplied ID exactly once in the original order. Return a brief completion message without restating the answers. Each repetition uses a fresh agent with these same instructions and a separate output path.
