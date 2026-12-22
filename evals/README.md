# Evaluating the skills

Keep the [15 coaching triggers](coaching/trigger_evals.json),
[18 side-chat triggers](side-chat/btw_trigger_evals.json), and
[50 behavior cases](coaching/behavior_evals.json) as the original baseline.
[Integration cases](integration/behavior.json) exercise both skills together.
RC-3 in the original behavior suite also covers the return from a tangent.

## Offline checks

Run `ruby tests/check.rb`, `python3 scripts/evals.py check` and
`python3 -m unittest discover -s tests` from the repository root. The tests use
temporary directories and synthetic answers to verify that missing entries,
invalid grades, and incorrect answers cannot produce a passing score.

## Live run

The harness exchanges JSON with a responder and a separate judge. Use the model
client you want to test. Keep the run directory outside the checkout so the
responder can work without access to expected answers. The harness requires
Python 3.9+ and Ruby with its standard YAML library.

```sh
run=$(mktemp -d)
python3 scripts/evals.py prepare "$run"
```

1. Give a fresh responder the prepared inputs. The coach trigger task includes
   the description alone. The BTW trigger task includes its routing reference.
   Behavior uses the coach alone and integration uses both skill bodies. Keep
   hidden notes, persona hints, expected decisions and grading criteria out of
   the prompt. Give each case its own context for isolation, or record when you
   batch responses. Do not execute code in the transcripts.
2. Save one JSON object per suite in the run directory. Use
   `coach-answers.json` and `btw-answers.json` for ID-to-boolean decisions and
   `behavior-answers.json` and `integration-answers.json` for ID-to-string replies.
   Preserve all IDs. A prior assistant turn can require a follow-up, as in RC-3.
3. Run `python3 scripts/evals.py judge "$run"`. Give only `judge.json` to an
   independent judge. For every ID, score the reply against each criterion in
   order. A borderline result fails. Respect optional examples and equivalent
   answers. Save a JSON object in `verdicts.json` mapping each ID to its array
   of booleans. Record reasons for failures separately.
4. Run `python3 scripts/evals.py score "$run"`. A reply must satisfy every
   criterion. The scorer prints results by suite and coaching setting, and
   exits nonzero for any failure or missing result. This is stricter than
   the original 80% per-setting target.

Record the tested revision, model, batching, misses, and retests. Preserve the
first run when changing instructions. Repeat affected cases with fresh context
and disclose which responses were reused. These checks measure replies under
supplied instructions. Test native skill discovery, context isolation and
host commands separately in the target client.
