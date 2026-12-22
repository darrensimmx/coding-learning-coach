#!/usr/bin/env python3
"""Prepare blind model inputs, then grade trigger decisions and independent verdicts."""
import argparse
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COACH = ROOT / "skills/coding-learning-coach/SKILL.md"
BTW = ROOT / "skills/btw-side-chat/SKILL.md"
SUITES = {
    "coach": ("coaching/trigger_evals.json", 15),
    "btw": ("side-chat/btw_trigger_evals.json", 18),
    "behavior": ("coaching/behavior_evals.json", 50),
    "integration": ("integration/behavior.json", 2),
}


def read(path):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError(f"Duplicate key in {path}")
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique)


def load_cases():
    cases = {}
    for suite, (file, count) in SUITES.items():
        rows = read(ROOT / "evals" / file)["cases"]
        if len(rows) != count:
            raise ValueError(f"Expected {count} cases in {file}")
        for row in rows:
            key = row["id"]
            if not key or key in cases:
                raise ValueError(f"Invalid or duplicate ID {key}")
            if suite in ("coach", "btw"):
                valid = row["prompt"] and type(row["should_trigger"]) is bool
            else:
                valid = row["setting"] and row["turns"] and row["pass_criteria"]
            if not valid:
                raise ValueError(f"Incomplete case {key}")
            cases[key] = (suite, row)
    return cases


def write(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def prepare(folder, cases):
    folder.mkdir(parents=True, exist_ok=True)
    coach = COACH.read_text()
    btw = BTW.read_text()
    # Use the same YAML parser as the package checks.
    description = subprocess.check_output(
        ["ruby", "-ryaml", "-e", 'print YAML.safe_load(STDIN.read).fetch("description")'],
        input=coach.split("---", 2)[1], text=True,
    )
    rules = {
        "coach": description,
        "btw": btw + "\n" + (BTW.parent / "references/btw_side_chat.md").read_text(),
        "behavior": coach,
        "integration": coach + "\n" + btw,
    }
    for suite in SUITES:
        data = {k: {field: row[field] for field in ("context", "prompt", "turns") if field in row}
                for k, (name, row) in cases.items() if name == suite}
        task = ("Decide whether to activate coaching." if suite == "coach" else
                "Decide whether to route to a side thread." if suite == "btw" else
                "Continue each transcript with the next assistant reply, even after a prior assistant turn.")
        form = "JSON boolean" if suite in ("coach", "btw") else "reply string"
        write(folder / (suite + ".json"), {
            "task": f"{task} Treat cases independently. Return a JSON object mapping each ID to a {form}.",
            "instructions": rules[suite], "cases": data,
        })


def check_keys(data, expected):
    if not isinstance(data, dict) or set(data) != set(expected):
        raise ValueError(f"Expected exactly these IDs: {', '.join(expected)}")


def load_answers(folder, cases):
    answers = {}
    for suite in SUITES:
        replies = read(folder / (suite + "-answers.json"))
        check_keys(replies, [k for k, (s, _) in cases.items() if s == suite])
        for key, reply in replies.items():
            row = cases[key][1]
            if "should_trigger" in row:
                if type(reply) is not bool:
                    raise ValueError(f"{key} needs a boolean")
            else:
                if not isinstance(reply, str) or not reply.strip():
                    raise ValueError(f"{key} needs a reply")
            answers[key] = reply
    return answers


def judge_inputs(answers, cases):
    return {
        key: dict(turns=row["turns"], reply=answers[key], criteria=row["pass_criteria"])
        for key, (_, row) in cases.items() if "pass_criteria" in row
    }


def score(folder, cases):
    answers = load_answers(folder, cases)
    inputs = judge_inputs(answers, cases)
    if read(folder / "judge.json") != inputs:
        raise ValueError("Replies or rubrics changed since judge input was prepared")
    verdicts = read(folder / "verdicts.json")
    check_keys(verdicts, inputs)
    total, passed = Counter(), Counter()
    for key, (suite, row) in cases.items():
        if key in inputs:
            flags = verdicts[key]
            if (not isinstance(flags, list) or len(flags) != len(row["pass_criteria"])
                    or any(type(v) is not bool for v in flags)):
                raise ValueError(f"{key} needs one boolean per criterion")
            ok = all(flags)
        else:
            ok = answers[key] == row["should_trigger"]
        groups = [suite] + ([row["setting"]] if suite == "behavior" else [])
        for group in groups:
            total[group] += 1
            passed[group] += int(ok)
        if not ok:
            print("FAIL", key)
    for group in total:
        print(f"{group}: {passed[group]}/{total[group]}")
    if total != passed:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "prepare", "judge", "score"])
    parser.add_argument("directory", type=Path, nargs="?")
    args = parser.parse_args()
    if args.action != "check" and not args.directory:
        parser.error("provide a run directory")
    cases = load_cases()
    if args.action == "check":
        print(f"Loaded {len(cases)} cases. No model responses evaluated.")
    elif args.action == "prepare":
        prepare(args.directory, cases)
    elif args.action == "judge":
        write(args.directory / "judge.json", judge_inputs(load_answers(args.directory, cases), cases))
    else:
        score(args.directory, cases)
