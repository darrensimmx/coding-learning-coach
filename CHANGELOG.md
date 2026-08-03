# Changelog

Tracks description/behavior tuning over time.

## [philosophy/hybrid-muller, update] — split the confrontation mechanic into its two citations

Follow-up to a direct question about other attention-targeted learning methods: Muller's
"clarity numbs the mind" names an effect without naming what makes attention land on the
gap in the first place. That's Loewenstein (1994), information-gap theory of curiosity —
a distinct, earlier finding from Muller's own misconception-refutation research.

### Changed
- `SKILL.md` **Philosophy** and **§1's premise/presupposition carve-outs**: now name both
  jobs the confrontation step does — eliciting the prediction makes the gap *salient*
  (Loewenstein), revealing it as a wrong belief rather than just new information is what
  makes the correction *stick* (Muller). Behavior is unchanged; this only makes explicit
  why the step has two parts rather than being a single "ask, then answer" mechanic.
- `references/research_grounding.md`: the misconception-refutation section split into two
  labeled sub-grounding entries (elicitation → Loewenstein; reveal → Muller), with a note
  on why both apply together here and not separately (the gap being surfaced is a *wrong
  belief*, which is Muller's narrower and stronger claim — Loewenstein alone would justify
  eliciting a prediction for any missing-information question, which isn't what these two
  carve-outs are).

### Why
Asked directly whether other famous short-attention-span-targeted learning methods
existed beyond Muller and Socrates; information-gap theory turned out to be the mechanism
underneath Muller's own finding, not just an adjacent idea, so it belongs cited alongside
it rather than as a separate technique.

## [philosophy/hybrid-muller] — targeted addition of Derek Muller's misconception-confrontation model

Branch built from a direct research request (see `references/derek_muller_research.md` and
`report.md`'s "Round 8"): study Veritasium's teaching philosophy, decide whether to
consolidate this skill onto one philosophy, and fix the one real gap the research
surfaced without touching anything else. This is the **recommended** of the two
comparison branches (the other, `philosophy/muller-predict-confront`, is the maximal
single-philosophy variant, kept separate for a head-to-head rather than merged).

### Changed
- `SKILL.md` **§1, "confident but factually wrong premise"**: previously corrected the
  misconception directly with no engagement device. Now elicits a one-line prediction the
  user's stated belief implies, reveals the actual behavior against that stated
  expectation, *then* explains — one bounded round, never escalating, and the answer is
  never gated on the user's response. Grounded in Muller's finding that a clean correction
  is easy to nod along to without the belief actually updating.
- `SKILL.md` **"the false presupposition inside a walk-through request"**: same mechanism
  applied to onboarding — instead of correcting the premise in one line and moving to the
  explanation, ask the one prediction the false premise implies, reveal the actual code
  behavior against it, then explain in full.
- `references/few_shot_examples.md`: worked examples for both carve-outs updated to show
  the predict-reveal-explain shape instead of a direct correction.
- `references/research_grounding.md`: added the misconception-refutation / illusion-of-
  explanatory-depth grounding (Muller 2008; construal-level IOED literature) for these two
  carve-outs specifically — not applied skill-wide.

### Why
Everything else in the skill already maps to a validated technique for its specific
moment (hint-ladder for open reasoning, worked examples for novices, testing effect for
recap, expertise reversal for calibration) — see `references/derek_muller_research.md`
§4 for why a monolithic single-philosophy replacement was rejected. But these two
carve-outs were the one place the skill corrected a wrong belief with no confrontation
step at all, which is structurally the same shape as the *clear, misconception-free*
video in Muller's own study — the one that measured worse on retention among students who
held the misconception going in.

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
