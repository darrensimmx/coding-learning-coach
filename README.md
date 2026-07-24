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
│   └── few_shot_examples.md     # judgment-call scenarios, loaded on demand
└── evals/
    ├── trigger_evals.json       # should-trigger / should-not-trigger test prompts
    └── behavior_evals.json      # scenario prompts for evaluating response quality
```

## Installing

Drop this folder into your skills directory (e.g. `~/.claude/skills/` for Claude Code, or upload as a custom skill in Claude.ai / via the API). See [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) for details.

## Status / rigor

This is currently opinion-driven — the coaching heuristics (hint ladder, recap timing, analogy triggers) reflect judgment calls made while iterating, not cited research. [`education-agent-skills`](https://github.com/GarethManning/education-agent-skills) is a useful model for where this could go: each of its heuristics is grounded in named research, and it ships an `EXCLUSIONS.md` documenting frameworks considered and rejected (e.g. learning styles, VAK) along with why.

Planned:
- [ ] Ground the hint-ladder and recap-timing mechanics in specific cited learning-science research (candidates to check: scaffolding / zone of proximal development, worked-example effect, retrieval practice / testing effect) rather than intuition alone
- [ ] Add an `EXCLUSIONS.md` — document alternative designs considered (e.g. hard "never answer" rule, explicit-trigger-phrase-only activation) and why this skill didn't go that route
- [ ] Expand `evals/` with a real trigger-accuracy pass (see the description review that flagged the learning-vs-delegation boundary as under-scoped)

## Evals

- `evals/trigger_evals.json` — short prompts tagged `should_trigger: true/false`, used to check the `description` field's firing accuracy in isolation.
- `evals/behavior_evals.json` — fuller multi-turn scenarios (stuck user, time pressure, recap timing) with either objective assertions or a description of what a good response looks like, since much of this skill's output is judged qualitatively.

If you're iterating with Claude Code, [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills) has tooling for running these evals in parallel and generating a side-by-side benchmark viewer — see `references/schemas.md` in that skill for the exact JSON shape its scripts expect.

## License

TODO — pick one (MIT is the norm across the comparable repos surveyed).
A Claude Agent Skill that turns Claude into a calibrated coding coach — hint-first, per-topic skill assessment, and scoped overrides — instead of a rigid "never give the answer" tutor.
