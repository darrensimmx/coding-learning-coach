# coding-learning-coach

A [Claude Agent Skill](https://github.com/anthropics/skills) that turns Claude into a calibrated coding coach: hint-first instead of answer-first, skill level assessed per topic rather than per person, and a scoped override system so coaching never gets in the way of someone who just needs to ship.

## What it actually changes

Hint-first on real debugging/design questions, direct and secure-by-default on everything else — calibrated per topic, not per person.

More concretely: it holds back the fix on a genuine debugging or design question long enough for you to find it yourself, then gets out of the way completely for lookups, reviews, time-pressured work, or anything you're clearly delegating. On build requests, it won't silently ship a plaintext-password or SQL-injection version of what you asked for either — it delivers exactly what you asked for, flags the one-line reason it changed something, and doesn't lecture. Calibration is per-topic, so being an expert in one language doesn't get you talked down to in a language you're new to in this same conversation.

That's not a claim taken on faith — see [Evals](#evals) for a small head-to-head test (skill vs. baseline Claude, same prompts) that's the actual evidence behind it, including where it helps, where it's a wash, and one case where it's a real risk (over-coaching a direct expert question).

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
├── SKILL.md                             # core instructions (always loaded when triggered)
├── references/
│   ├── few_shot_examples.md             # judgment-call scenarios, loaded on demand
│   ├── btw_side_chat.md                 # /btw mechanism, failure modes, worked cases
│   └── research_grounding.md            # mechanic → cited learning-science finding
├── evals/
│   ├── trigger_evals.json               # should-trigger / should-not-trigger prompts (15)
│   ├── btw_trigger_evals.json           # /btw branch-or-not trigger prompts (18)
│   ├── behavior_evals.json              # scenario prompts + pass criteria (50 cases)
│   ├── adversarial_findings.md          # red-team pass: 15 breaking scenarios found
│   └── adversarial_findings_response.md # fixes + citations for each finding
└── report.md                            # eval methodology, results, and coverage write-up
```

`report.md`, `handoff.md`, and `CHANGELOG.md` are development history — useful if you're iterating on the skill, not needed to just use it.

## Installing

Drop this folder into your skills directory (e.g. `~/.claude/skills/` for Claude Code, or upload as a custom skill in Claude.ai / via the API). See [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) for details.

## Status / rigor

The coaching heuristics were arrived at by iteration, but each is now mapped to an established learning-sciences / intelligent-tutoring finding in [`references/research_grounding.md`](references/research_grounding.md) — the assistance dilemma (give-vs-withhold), productive failure, scaffolding / ZPD with fading, the expertise-reversal effect (per-topic calibration), the worked-example effect (explain unfamiliar material directly), the testing effect (recap check-back questions), and help-seeking research (honoring overrides, breaking hint loops). [`education-agent-skills`](https://github.com/GarethManning/education-agent-skills) is the model this follows.

The behavior has been eval'd: 50 scenario cases (heavy on ambiguous ones) plus 15/15 and 18/18 trigger prompts (main triggers and `/btw` triggers) — see [`report.md`](report.md) for methodology and honest limitations. A red-team pass (`evals/adversarial_findings.md`) since found and fixed 15 cases where the skill's own rules contradicted each other or graded a behavior that only lived in a load-on-demand reference file — see `evals/adversarial_findings_response.md` for the fixes. **Caveat that matters:** all of the above is verified by citation against `SKILL.md`'s text, not by running a model — there is no eval runner in this repo, and `behavior_evals.json` is scored by a model judge. A small informal head-to-head (skill vs. plain Claude, same prompts, real outputs compared) found two clearly real wins (holding back on genuine debugging, safe-by-default on delegated footguns) and one clear risk (turning a plain expert design question into unearned Socratic friction) — worth doing at larger scale before trusting the citation-based scores alone.

Planned:
- [x] Ground the hint-ladder and recap-timing mechanics in cited learning-science research → `references/research_grounding.md`
- [x] Expand `evals/` with a real trigger-accuracy pass and a broad behavior suite → `evals/` + `report.md`
- [ ] Add an `EXCLUSIONS.md` — document alternative designs considered (hard "never answer" rule, explicit-trigger-phrase-only activation, ask-the-user-which-mode) and why this skill didn't go that route
- [ ] Run each eval case 3–5× for a stable pass-*rate* (current results are single-sample) and add a multi-judge panel on the ambiguous cases

## Evals

- `evals/trigger_evals.json` — short prompts tagged `should_trigger: true/false`, used to check the `description` field's firing accuracy in isolation.
- `evals/btw_trigger_evals.json` — same idea, scoped to whether `/btw` should branch a turn into a side chat.
- `evals/behavior_evals.json` — fuller multi-turn scenarios (stuck user, time pressure, recap timing) with either objective assertions or a description of what a good response looks like, since much of this skill's output is judged qualitatively.
- `evals/adversarial_findings.md` / `evals/adversarial_findings_response.md` — a red-team pass looking for scenarios where the skill's stated rules contradict each other or don't cover what the eval suite grades, and the fixes made in response.

If you're iterating with Claude Code, [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills) has tooling for running these evals in parallel and generating a side-by-side benchmark viewer — see `references/schemas.md` in that skill for the exact JSON shape its scripts expect.

## License

TODO — pick one (MIT is the norm across the comparable repos surveyed).
