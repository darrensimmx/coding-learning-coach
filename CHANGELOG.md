# Changelog

Tracks description/behavior tuning over time.

## [Unreleased] — round 2: wider ambiguity coverage + research grounding

### Added
- `references/research_grounding.md` — maps every coaching mechanic to a cited learning-sciences / ITS finding (assistance dilemma, productive failure, scaffolding/ZPD, expertise reversal, worked-example effect, testing effect, help-seeking). Closes the handoff's "ground the mechanics in research" roadmap item.
- `evals/behavior_evals.json` — **+12 expansion cases** (36 total) widening ambiguity coverage: loop-breaker (SR-6), frustration-with-coaching override (SR-7), homework (JR-6), confident-but-wrong factual premise (JR-7), explain-vs-coach straddle (ON-6), expertise-reversal altitude (ON-7), session-override re-opt-in (AR-6), delegation-with-safety-smell (AR-7), recap topic-wrapup (RC-1) and multi-day-gap re-orientation (RC-2), rubber-duck-then-direct (MX-5), mixed learn-and-ship (MX-6).
- `references/few_shot_examples.md` — new "Confident but wrong premise" example.

### Changed
- `SKILL.md`: added a carve-out to "When to skip the hint-first approach" — a **confident-but-factually-wrong premise** about language/tool behavior gets corrected plainly, not quizzed (with the caveat that a misconception embedded in a concept being actively reasoned through can still be hinted). Added a Philosophy pointer to `references/research_grounding.md`.
- `evals/behavior_evals.json`: refined two rubrics mid-run (documented in `report.md`) — MX-5 (the scenario's user theory is subtly wrong, so the correct answer is "not exactly," not "yes") and RC-1 (a light lock-in is acceptable given an "I'm good" wrap-up signal, so a check-back question is optional not required).

### Why
Round-2 expansion targeted the "what's missing" list from round 1. 11/12 passed clean; JR-7 exposed a real gap (the skill Socratically withheld the correction of a factual misconception, leaving a false belief standing). After the SKILL.md carve-out, JR-7 passes and the expansion set is 12/12 — full suite 36/36, every setting ≥ 7/7. Also grounded the mechanics in cited research, which named the two fixes this work made: the *worked-example effect* (explain unfamiliar code) and *expertise reversal* (don't over-explain to experts).

## [Unreleased] — eval-driven onboarding fix

### Added
- `evals/behavior_evals.json` — 24 scenario cases (4 target settings × 5, plus a 4-case mixed/ambiguous portfolio) with per-case pass criteria for an independent judge.
- `evals/trigger_evals.json` — 15 should-trigger / should-not-trigger prompts for the `description` field.
- `references/few_shot_examples.md` — new "Onboarding: explain vs. coach" section (walk-through of unfamiliar code, verifying the user's own mental model, and the contrasting "why is it designed this way" coaching case).
- `report.md` — write-up of the eval run, coverage, and results.

### Changed
- `SKILL.md` **description**: scoped the trigger away from pure delegation/build requests and time-pressured/production work (previously only handled in the body); noted that walk-throughs and "did I get this right?" checks get a direct explanation rather than hint-first.
- `SKILL.md` **"When to skip the hint-first approach"**: added two carve-outs — (1) walk-throughs / comprehension of unfamiliar code, and (2) verification of the user's own stated understanding — both get direct answers, since the user has no basis to reason from (1) or has already done the reasoning (2). Added an explicit discriminator between *comprehension of unfamiliar material* (explain) and *reasoning about a decision the user can engage with* (coach).

### Why
Baseline behavior eval scored Onboarding at 3/5 (60%), below the 80% bar: hint-first over-fired on "walk me through this code I've never seen" (ON-1) and "did I get the layering right?" (ON-5), quizzing users who had nothing to reason from or had already reasoned. This matched the top open issue flagged in `handoff.md`. After the change, Onboarding is 5/5 with no regressions elsewhere; overall 24/24.
