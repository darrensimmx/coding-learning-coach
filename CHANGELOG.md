# Changelog

Tracks description/behavior tuning over time.

## [philosophy/muller-predict-confront, update] — split step 1 from steps 2-3 by citation

Follow-up to a direct question about other short-attention-span-targeted learning methods.
Muller's own phrase ("clarity numbs the mind") names an effect, not its mechanism — the
mechanism behind step 1 specifically (why eliciting a prediction works at all) is
Loewenstein's older, separate information-gap theory of curiosity.

### Changed
- `SKILL.md` **Philosophy**: now states explicitly that the mechanic is two stacked
  findings, not one — step 1 (elicit) is Loewenstein; steps 2-3 (reveal, explain) are
  Muller. Step 1's own instruction line updated with a one-clause reason (a gap has to be
  made *salient* to pull attention).
- `references/research_grounding.md`: central-mechanic section split into a per-step
  grounding, with an explicit caveat this branch didn't have before — Loewenstein alone
  would justify eliciting a prediction for any missing-information question, but Muller's
  retention claim (the reason for revealing it as a *wrong belief*, specifically) is
  strongest for actual misconceptions and weaker for open debugging/design questions
  where the user is missing information rather than defending an incorrect model. That's
  the honest version of the bet this branch is making by applying the mechanism
  everywhere, not just where Muller's own research was conducted.

### Why
Same finding as the `philosophy/hybrid-muller` update — Loewenstein's information-gap
theory turned out to be the mechanism underneath Muller's, worth citing separately rather
than folded silently into one attribution.

## [philosophy/muller-predict-confront] — the maximal single-philosophy variant

Branch built from the same research request as `philosophy/hybrid-muller` (see
`references/derek_muller_research.md` and `report.md`'s "Round 8" on `main`), but
answering a different question: what would this skill look like if it consolidated onto
*one* teaching philosophy — Derek Muller's misconception-refutation model — instead of
keeping the multi-mechanic toolkit? Built for a real head-to-head comparison rather than
only arguing against the idea. **This is not the recommended branch** (that's
`philosophy/hybrid-muller`); it exists so "just pick one philosophy" can be measured
against the toolkit, not just reasoned about.

### Changed
- `SKILL.md`: **§1 rewritten wholesale.** The escalating hint-ladder (ask a guiding
  question, wait, escalate over turns, loop-breaker for 4+ rounds) is replaced everywhere
  with a single bounded mechanic: elicit the user's prediction (or use the one already
  stated in their message), reveal reality directly against it, then explain in full in
  the same reply — never rationed across turns, never gated on the prediction being
  right. Applies uniformly to open debugging, design questions, and misconception
  correction alike, rather than treating the last of those as a special carve-out.
  Overrides are simplified accordingly: there's no ladder to escalate or break out of, so
  "just tell me" simply skips the one confrontation step rather than short-circuiting a
  multi-round loop.
- `SKILL.md` **§2**: analogies retriggered around the *reveal* step (making the
  confrontation vivid) and around "the explanation didn't land the first time," rather
  than around a multi-turn stuck-detector — there's less room for a stuck-vs-depth
  ambiguity to accumulate when nothing is rationed across turns to begin with.
- `SKILL.md` **§3**: recap's check-back question anchored explicitly to the specific
  prediction that got overturned, extending the confrontation mechanism into the recall
  check.
- `references/research_grounding.md` **rewritten**: Muller's misconception-refutation
  model + the illusion of explanatory depth promoted to the central grounding; the
  assistance dilemma demoted to "why overrides still exist" rather than the central
  mechanic; expertise reversal, worked-example effect, and the testing effect kept as-is
  (orthogonal to which give-vs-withhold mechanic governs the default case).
- `references/few_shot_examples.md`: flagged as not fully rewritten (branch note at top);
  the two flagship scenarios (confident-wrong-premise, false-presupposition-in-walkthrough)
  rewritten to the new mechanic; the loop-breaker exit scenarios marked inapplicable
  (there's no ladder to break out of); override-scoped exit scenarios kept as-is.

### Why
See `references/derek_muller_research.md` (on `main`) for the full case against
consolidating to one philosophy by default. This branch exists anyway, deliberately, so
that case doesn't rest on argument alone — running the existing 50-case eval suite
against this branch and against `main` is the natural next step (not yet done; see
`report.md`'s "What's there to improve," item 7).

## [Unreleased] — round 3: adversarial hardening of the always-loaded rule set

### Added
- `evals/adversarial_findings.md` — red-team pass producing 15 breaking scenarios (≥2 per setting plus `/btw`), each verified by citation against the always-loaded `SKILL.md` rather than by a model run.
- `evals/adversarial_findings_response.md` — per-finding response: what changed, where the graded behavior is now mandated in `SKILL.md`, and four open items that need a human decision or a real run.
- `evals/behavior_evals.json` — **+14 adversarial regression cases** (50 total): JR-8 borrowed vocabulary, JR-9 deadline-on-graded-work, JR-10 wrong-rationale-on-coachable-bug, SR-8 override-vs-recap-quiz, SR-9 abandonment exit, SR-10 repetition-as-accuracy-complaint, SR-11 standing-meta-instruction, ON-8 false presupposition in a walk-through, ON-9 explain-and-coach-both-fire, AR-8 settled-decision-with-material-risk, AR-9 decision-without-inputs, MX-7 override-scope-middle, MX-8 pure rubber-ducking, RC-3 tangent-foldback-vs-main-recap.
- `evals/btw_trigger_evals.json` — **+2 cases** (18 total): B-17 (`/btw` command on a coupled question → fires, carrying the coupling) and B-18 ("quick tangent" prose marker on the critical path → no fire), pinning the command-vs-filler boundary from both sides.
- `references/few_shot_examples.md` — new worked cases for calibration signal strength, the three exits from hint-mode (loop / abandonment / standing meta-instruction), delegation-with-a-footgun, settled-decision-plus-risk, deadline-on-graded-work, false presupposition in a walk-through, both-branches-fire onboarding, requested altitude, wrong-rationale-on-a-real-bug, decisions without inputs, and rubber-ducking that ends in a direct question.
- `references/btw_side_chat.md` — Scenarios H and I (`/btw` command on a cheap lookup; `/btw` command on something coupled to main).

### Changed
- **`SKILL.md` (the structural fix).** Nine of the fifteen findings traced to one architectural defect: behavior the evals grade lived in load-on-demand `references/*.md` while the always-loaded body said nothing or the opposite. Every load-bearing rule was promoted into `SKILL.md` — rubber-ducking, "btw is a filler word," gap-reorientation recaps, requested altitude, and the delegation safety flag. `references/few_shot_examples.md` now states the invariant: if a case there is the *only* place a behavior is specified, that's a bug.
- `SKILL.md` **Philosophy**: calibration reworked around how hard a signal is to *borrow* (pasted vocabulary calibrates nothing; constructed usage does), and the "when unsure, default higher" tiebreaker flipped to "prefer the error you'll actually find out about" — over-pitching a beginner fails silently, under-pitching fails loudly and self-corrects.
- `SKILL.md` **§1**: override state made **global** across all sections (an override suppresses the recap's quiz, not just hinting); added the style-frustration middle case, requested-altitude override, and precedence for standing meta-instructions vs. later requests; split loop-breaking from abandonment as two exits with different answers; scoped the time-pressure exception away from graded work; narrowed the wrong-premise carve-out to "correct the fact, then coach the bug"; added a presupposition check before explain-mode walk-throughs; added "narration with no question addressed to you"; added "delegation still gets a mentor's flag" with the settled-decision precedence rule; added the default-plus-flip-condition rule for decisions the user lacks inputs for; wrote down the real explain-vs-coach discriminator (does the user hold the concept independently of this codebase?).
- `SKILL.md` **§2**: the stuck-detector now requires a confusion marker the *user* produced; a restatement that gets more precise or names what the last answer got wrong is an accuracy complaint, answered flatly.
- `SKILL.md` **§3**: recap split into two shapes — *lock-in* (concept landed → recall question) and *reorientation* (thread cut mid-way or resumed after a gap → no quiz).
- `SKILL.md` **§4**: `/btw` restructured around **command vs. prose**. The typed `/btw` command is honored unconditionally; "btw", "quick tangent", "side question", "off-topic but" are filler words that raise the separability prior but still get all three gates. Fold-back suppression scoped to the tangent's own recap, so a main-thread checkpoint survives.
- `evals/behavior_evals.json`: **`ON-1`'s pass criteria made stricter** — a walk-through of `AuthMiddleware` must state that it does not reject unauthenticated requests. Flagged as an open item, since this changes what the historical 36/36 measured.
- `evals/btw_trigger_evals.json`: `decisive_gate` labels corrected on B-01/B-05/B-08 (`explicit` → `all three`, since the gates are what actually decide them) and B-14 (`explicit` → `command`).

### Why
The 36/36 and 16/16 results were produced in runs where `references/` was available, so they never demonstrated that the always-loaded rule set was correct on its own. Red-teaming `SKILL.md` in isolation found 15 breaking scenarios — including one (`ON-B2`) where the skill mandated a fluent walk-through that leaves a first-week engineer believing an `AuthMiddleware` protects routes it never checks, one (`AR-B1`/`AR-B2`) where the safety behavior `AR-7` grades appeared nowhere in the skill and contradicted `AR-3` when both applied, one (`SR-B1`/`MX-B2`) where two always-active rules could not both be honored and the body mandated a documented eval failure, and one (`BTW-B1`) where the explicit path over-fired on 3 of its own 16 trigger cases by construction. **Not yet re-run: this repo has no eval runner**, so every fix is verified by citation (the same standard the findings used), not empirically. The suite needs a judged run in two configurations — with and without `references/` — and the second is now a direct test of whether the promotion worked.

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
