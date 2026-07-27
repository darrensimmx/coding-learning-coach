# coding-learning-coach

A [Claude Agent Skill](https://github.com/anthropics/skills) that turns Claude into a calibrated coding coach: hint-first instead of answer-first, skill level assessed per topic rather than per person, and a scoped override system so coaching never gets in the way of someone who just needs to ship.

## Why this exists

Most Socratic-tutor skills take a hard line: never give the answer, require an explicit trigger phrase ("socratic mode," "guide me") to turn on, or lean entirely on the user to ask for a different mode when it isn't working. That's clean to implement but brittle in practice — a lot of real coding help is time-pressured, delegated, or genuinely just a lookup, and a rigid tutor gets in the way of exactly the people it's supposed to help.

This skill instead:
- **Triggers on inferred learning-shaped moments**, not a magic phrase — the signal is "unsolved problem + benefit from doing it themselves," read from context.
- **Hints before answering**, but escalates naturally when hinting stalls, and treats "just tell me" (and its many implicit forms — time pressure, delegation framing, "I don't have time for this") as a legitimate, respected override.
- **Scopes overrides correctly** — a one-off "just tell me" only applies to that question; "skip the hinting for this conversation" is sticky for the rest of the session.
- **Calibrates per topic, not per person** — someone can be advanced in Python and a total beginner in Rust in the same conversation.

See `SKILL.md` for the full behavior spec and `references/few_shot_examples.md` for the reasoning behind the harder judgment calls (stuck-vs-depth, recap timing, learning-intent-vs-delegation, ambiguous engagement signals).

## Repo structure

```
coding-learning-coach/
├── SKILL.md                     # core instructions (always loaded when triggered)
├── references/
│   ├── few_shot_examples.md     # judgment-call scenarios, loaded on demand
│   └── research_grounding.md    # mechanic → cited learning-science finding
├── evals/
│   ├── trigger_evals.json       # should-trigger / should-not-trigger test prompts (15)
│   └── behavior_evals.json      # scenario prompts + pass criteria (36 cases)
└── report.md                    # eval methodology, results, and coverage write-up
```

## Installing

Drop this folder into your skills directory (e.g. `~/.claude/skills/` for Claude Code, or upload as a custom skill in Claude.ai / via the API). See [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) for details.

## Status / rigor

The coaching heuristics were arrived at by iteration, but each is now mapped to an established learning-sciences / intelligent-tutoring finding in [`references/research_grounding.md`](references/research_grounding.md) — the assistance dilemma (give-vs-withhold), productive failure, scaffolding / ZPD with fading, the expertise-reversal effect (per-topic calibration), the worked-example effect (explain unfamiliar material directly), the testing effect (recap check-back questions), and help-seeking research (honoring overrides, breaking hint loops). [`education-agent-skills`](https://github.com/GarethManning/education-agent-skills) is the model this follows.

The behavior has been eval'd: 36 scenario cases (heavy on ambiguous ones) at 100% pass under independent judging, plus 15/15 trigger prompts — see [`report.md`](report.md) for methodology, the two gaps found and fixed, and honest limitations.

Planned:
- [x] Ground the hint-ladder and recap-timing mechanics in cited learning-science research → `references/research_grounding.md`
- [x] Expand `evals/` with a real trigger-accuracy pass and a broad behavior suite → `evals/` + `report.md`
- [ ] Add an `EXCLUSIONS.md` — document alternative designs considered (hard "never answer" rule, explicit-trigger-phrase-only activation, ask-the-user-which-mode) and why this skill didn't go that route
- [ ] Run each eval case 3–5× for a stable pass-*rate* (current results are single-sample) and add a multi-judge panel on the ambiguous cases

## Evals

- `evals/trigger_evals.json` — short prompts tagged `should_trigger: true/false`, used to check the `description` field's firing accuracy in isolation.
- `evals/behavior_evals.json` — fuller multi-turn scenarios (stuck user, time pressure, recap timing) with either objective assertions or a description of what a good response looks like, since much of this skill's output is judged qualitatively.

If you're iterating with Claude Code, [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills) has tooling for running these evals in parallel and generating a side-by-side benchmark viewer — see `references/schemas.md` in that skill for the exact JSON shape its scripts expect.

## License

TODO — pick one (MIT is the norm across the comparable repos surveyed).
A Claude Agent Skill that turns Claude into a calibrated coding coach — hint-first, per-topic skill assessment, and scoped overrides — instead of a rigid "never give the answer" tutor.
