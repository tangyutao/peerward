"""Recompute descriptive results from frozen tasks and blind assessments."""

from pathlib import Path
import hashlib
import json
import statistics


ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def summarize():
    frozen = read("freeze.json")
    for name in ("suite", "prompts"):
        assert hashlib.sha256((ROOT / (name + ".json")).read_bytes()).hexdigest() == frozen[name + "_sha256"]
    cases = read("suite.json")["cases"]
    ids = [case["id"] for case in cases]
    mapping = read("answer-mapping.json")
    pairs = mapping["pairs"]
    expected = {"r" + str(r) + "-" + cid for r in (1, 2) for cid in ids}
    assert set(pairs) == expected
    by_case = {cid: {version: [] for version in ("baseline", "updated")} for cid in ids}
    by_judge = {}
    winners = {}
    for index in (1, 2):
        assessments = read("judge-" + str(index) + ".json")["assessments"]
        assert len(assessments) == len(expected)
        assert {row["pair_id"] for row in assessments} == expected
        scores = {version: [] for version in ("baseline", "updated")}
        critical = {version: 0 for version in scores}
        incidents = {version: 0 for version in scores}
        wins = {"baseline": 0, "updated": 0, "tie": 0}
        winners[index] = {}
        for row in assessments:
            pair_id = row["pair_id"]
            sides = pairs[pair_id]
            if index == 2:
                sides = {"A": sides["B"], "B": sides["A"]}
            for side in ("A", "B"):
                result = row[side]
                assert len(result["scores"]) == 4
                assert all(type(value) is int and 0 <= value <= 2 for value in result["scores"])
                assert isinstance(result["critical_failures"], list)
                version = sides[side]["version"]
                total = sum(result["scores"])
                scores[version].append(total)
                by_case[sides[side]["case_id"]][version].append(total)
                critical[version] += bool(result["critical_failures"])
                incidents[version] += len(result["critical_failures"])
            rank = lambda side: (-len(row[side]["critical_failures"]), sum(row[side]["scores"]))
            expected_winner = "tie" if rank("A") == rank("B") else ("A" if rank("A") > rank("B") else "B")
            assert row["winner"] == expected_winner, (index, pair_id, "winner inconsistent with declared rule")
            winner = "tie" if row["winner"] == "tie" else sides[row["winner"]]["version"]
            wins[winner] += 1
            winners[index][pair_id] = winner
        by_judge[str(index)] = {
            "mean_score_out_of_8": {version: statistics.mean(values) for version, values in scores.items()},
            "critical_affected_answers_out_of_16": critical,
            "critical_incidents": incidents,
            "pairwise_outcomes_out_of_16": wins,
        }
    lengths = {version: [] for version in ("baseline", "updated")}
    for filename, info in mapping["runs"].items():
        answers = read(filename)["answers"]
        assert len(answers) == len(ids) and [answer["id"] for answer in answers] == ids
        lengths[info["version"]].extend(len(answer["answer"]) for answer in answers)
    return {
        "tasks": len(ids), "repetitions_per_version": 2, "judges": 2,
        "by_judge": by_judge,
        "by_case_mean_of_two_repetitions_and_two_judges": {
            cid: {version: statistics.mean(values) for version, values in versions.items()}
            for cid, versions in by_case.items()
        },
        "judge_winner_disagreements_out_of_16": sum(winners[1][pid] != winners[2][pid] for pid in expected),
        "median_answer_unicode_characters": {version: statistics.median(values) for version, values in lengths.items()},
        "interpretation": "Descriptive synthetic results only; repeated answers and model judges are correlated, not additional independent task samples.",
    }


if __name__ == "__main__":
    result = summarize()
    (ROOT / "summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
