"""Test the evaluation pipeline with synthetic answers. No model calls."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scripts import evals


class EvalTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.folder = Path(work.name)
        self.cases = evals.load_cases()
        evals.prepare(self.folder, self.cases)

    def test_blind_inputs(self):
        for suite in evals.SUITES:
            task = evals.read(self.folder / (suite + ".json"))
            for case in task["cases"].values():
                self.assertLessEqual(set(case), {"context", "prompt", "turns"})
            if suite == "coach":
                self.assertNotIn("# Coding learning coach", task["instructions"])
                self.assertTrue(0 < len(task["instructions"]) <= 1024)

    def test_scoring_and_invalid_results(self):
        for suite in evals.SUITES:
            answers = {key: row.get("should_trigger", "sample")
                       for key, (name, row) in self.cases.items() if name == suite}
            evals.write(self.folder / (suite + "-answers.json"), answers)
        replies = evals.load_answers(self.folder, self.cases)
        judge = evals.judge_inputs(replies, self.cases)
        evals.write(self.folder / "judge.json", judge)
        verdicts = {key: [True] * len(row["criteria"]) for key, row in judge.items()}
        path = self.folder / "verdicts.json"

        def run():
            path.write_text(json.dumps(verdicts))
            with redirect_stdout(io.StringIO()):
                evals.score(self.folder, self.cases)

        run()
        verdicts["JR-1"][0] = False
        with self.assertRaises(SystemExit):
            run()
        verdicts["JR-1"][0] = True
        triggers = self.folder / "coach-answers.json"
        decisions = evals.read(triggers)
        decisions["T-01"] = not decisions["T-01"]
        triggers.write_text(json.dumps(decisions))
        with self.assertRaises(SystemExit):
            run()
        decisions["T-01"] = not decisions["T-01"]
        triggers.write_text(json.dumps(decisions))
        rewritten = self.folder / "behavior-answers.json"
        original = rewritten.read_text()
        rewritten.write_text(original.replace("sample", "different", 1))
        with self.assertRaisesRegex(ValueError, "changed since"):
            run()
        rewritten.write_text(original)
        verdicts["JR-1"].pop()
        with self.assertRaises(ValueError):
            run()
        del verdicts["JR-1"]
        with self.assertRaises(ValueError):
            run()
        triggers.write_text('{"T-01": true, "T-01": false}')
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            run()
