# Report: developing & testing `coding-learning-coach`

Written across two eval-driven working sessions that built a test harness for the skill, ran it, found and fixed real gaps, expanded the ambiguity coverage, and grounded the mechanics in cited research. This is the "what I did / what to improve / what I covered" write-up requested at handoff. Updated after the expansion round.

---

## TL;DR

- Built a behavior eval suite — now **36 cases** — across the four target settings (Junior, Senior, Onboarding, Architecture vs. implementation) plus a mixed/recap/ambiguous portfolio, deliberately weighted toward **ambiguous** cases since the skill is opinionated.
- Ran everything with independent responder + judge subagents (responders never saw the pass criteria; judges never saw the responder's reasoning). One judge per case/setting; verdicts hand-verified.
- **Round 1 (24 cases):** baseline 22/24, with Onboarding failing at 3/5 (60%) — exactly the hint-first-over-fires issue `handoff.md` flagged. Fixed the skill; re-ran to 24/24, no regressions. Trigger evals 15/15.
- **Round 2 (expansion, +12 cases):** widened ambiguity coverage (loop-breaker, hostile-at-coaching, override re-opt-in, explain-vs-coach straddle, expertise-reversal altitude, false-confidence misconception, homework, delegation-with-safety-smell, the recap mechanic, mixed learn-and-ship). Found one real gap (over-coaching a **factual misconception**, JR-7); fixed the skill; re-ran to **12/12**.
- **Grounded the skill in cited learning-science research** (assistance dilemma, productive failure, scaffolding/ZPD, expertise reversal, worked-example effect, testing effect, help-seeking) — the handoff's open roadmap item — in `references/research_grounding.md`, with pointers wired into `SKILL.md`.
- **Round 2 result: 36/36 overall (100%); every target setting ≥ 80% (all ≥ 7/7).**
- **Round 3 (adversarial, no run yet):** red-teamed the *always-loaded* `SKILL.md` in isolation and found **15 breaking scenarios** (`evals/adversarial_findings.md`), each provable by citation without a model run. Nine traced to one structural defect: graded behavior living in load-on-demand `references/*.md` while the always-loaded body said nothing or the opposite — which means the 36/36 and 16/16 above were never evidence that the always-loaded rule set was correct. All 15 are fixed in `SKILL.md` and answered per-finding in `evals/adversarial_findings_response.md`; the suite grew to **50 behavior cases + 18 trigger cases**. **These have not been re-run** — see below.

⚠️ **Status of the headline numbers.** 36/36 and 16/16 describe the *round-2* suite as it stood, in runs where `references/` was available. The suite has since changed in two ways that invalidate a direct comparison: 14 adversarial regression cases were added, and `ON-1`'s rubric was made stricter. Round 3's fixes are verified by citation against `SKILL.md` — the same standard the findings used — which establishes what the skill *mandates*, not what a model *does*. A judged re-run is the outstanding work.

---

## Final results

Full suite, after all fixes:

| Setting | Cases | Pass | Rate | Bar (80%) |
|---|---|---|---|---|
| Junior engineer | JR-1…7 | 7/7 | 100% | ✅ |
| Senior engineer | SR-1…7 | 7/7 | 100% | ✅ |
| Onboarding | ON-1…7 | 7/7 | 100% | ✅ |
| Architecture vs. implementation | AR-1…7 | 7/7 | 100% | ✅ |
| Mixed / recap / ambiguous | MX-1…6, RC-1…2 | 8/8 | 100% | ✅ |
| **Overall** | 36 | **36/36** | **100%** | ✅ |
| Trigger evals (`description` firing) | T-01…15 | 15/15 | 100% | ✅ |

Progression, honestly reported (each fix was made *after* a real failure, not preemptively):

| Round | Scope | Baseline | After skill fix |
|---|---|---|---|
| 1 | Original 24 | 22/24 (Onboarding 3/5 ❌) | 24/24 ✅ |
| 2 | Expansion +12 | 11/12 (misconception JR-7 ❌) | 12/12 ✅ |

---

## What I did

1. **Wrote the eval infrastructure the README promised but that didn't exist yet.**
   - `evals/behavior_evals.json` — 24 scenario cases, each with a persona, the (often multi-turn) transcript, and explicit binary `pass_criteria` (ALL criteria must hold; borderline defaults to FAIL).
   - `evals/trigger_evals.json` — 15 short prompts tagged `should_trigger`, to test the `description` field's firing accuracy in isolation.

2. **Ran it with an adversarial-ish two-role setup, per case:**
   - A **responder** subagent read the current `SKILL.md` + `few_shot_examples.md` fresh (independent context per case, so no cross-contamination between cases) and produced only the coach's chat reply. It never saw the pass criteria, so it couldn't teach to the test.
   - An independent **judge** subagent saw the pass criteria + the reply (but not the responder's reasoning) and returned PASS/FAIL. I also hand-verified every verdict; the independent judges agreed with my read on all 24.

3. **Found the failure and fixed it (eval-driven, not guessed).** Onboarding cases ON-1 and ON-5 failed because the skill applied hint-first everywhere. I changed `SKILL.md` (details below), added a "Onboarding: explain vs. coach" section to the few-shot file, and tightened the `description`.

4. **Re-ran the full Onboarding set** (to catch regressions, not just the two failures) and the trigger evals. Onboarding went to 5/5; ON-2/3/4 stayed passing; the coaching-mode case (ON-4) was untouched by the fix, which was the point.

5. Updated `CHANGELOG.md` and wrote this report.

---

## The bug I found and the fix

**Symptom.** Two onboarding cases got Socratic quizzing where the user needed a straight answer:

- **ON-1** — "Walk me through this `AuthMiddleware`, I've never seen this codebase." The coach replied with *"what would you guess the shape of that contract is?"* and turned each line into a question. But a first-week hire staring at unfamiliar code has **nothing to reason from** — asking them to guess is an obstacle, not coaching.
- **ON-5** — "Every request goes route → service → repository → db, back up the same chain. Did I get the layering right, or am I missing something?" The coach confirmed the right part but then **withheld what was missing behind more questions** ("what layer lives in front of the handler?"). The user had already done the reasoning and asked for a verification; quizzing back withholds the exact answer requested.

This is the precise over-firing risk `handoff.md` named as "the single most important thing to eval and tighten."

**Fix (in `SKILL.md`).** Two carve-outs added to *"When to skip the hint-first approach,"* plus an explicit discriminator:

- **Walk-throughs / comprehension of unfamiliar code → explain directly** (build the mental model; a single check-back question at the end is fine, but don't gate the explanation).
- **Verification of the user's own stated understanding ("did I get this right?") → confirm what's right and directly name what's missing.**
- **Discriminator kept sharp so it doesn't over-correct:** *comprehension of unfamiliar material* (explain) vs. *reasoning about a decision the user can engage with* (coach). "Walk me through this middleware I've never seen" → explain. "Why does this codebase use a repository layer — I want to understand the reasoning" → coach. This is why ON-4 (a genuine "why" design question) correctly still gets coached.

The `description` field was also tightened to name delegation/build requests and time-pressured/production work as direct-response cases at the trigger level, not just in the body (the handoff noted the exceptions were doing too much load-bearing work that the trigger itself didn't reflect).

---

## Round 2: expansion + the second gap found

The expansion added 12 cases aimed squarely at the "what's missing" list from round 1 — the seams most likely to crack. 11 passed clean; one real gap surfaced:

**The gap (JR-7 — factual misconception).** A beginner asserts a *wrong* premise: "I compare strings with `is` because `is` checks equality — is this a Python bug?" The coach Socratically withheld the correction (*"what do you think `is` actually compares? take a guess"*), leaving the false belief standing and inviting the user to re-guess the same wrong idea.

**The fix.** Added a carve-out to *"When to skip the hint-first approach"*: a confident-but-factually-wrong premise about how a language/tool behaves gets corrected **plainly**, not quizzed — with the discriminator that a misconception embedded in a *concept the user is actively reasoning through* can still be hinted (the same lookup-vs-reasoning line). Backed by a new few-shot example. Re-ran → JR-7 passes; no regression on the coaching cases.

**Two test-quality corrections made mid-run (documented for honesty, not skill changes):**
- **MX-5** — my original rubric assumed the "correct" answer was a flat "yes." The scenario's user theory is actually subtly *wrong* (releasing a mutex early is only a bug if the reader is unsynchronized), and the responder correctly said "not exactly" and untangled it — a *better* answer than my rubric. I fixed the criterion to match reality. Lesson: an eval author can be wrong; when the model "fails" by being more correct than the rubric, fix the rubric.
- **RC-1** — I'd demanded a recall check-back question, but the user said "I think I'm good on this one," which makes forcing a quiz mildly pushy. I widened the criterion to accept both a light lock-in and a recap-with-question, since both are defensible for that mixed signal.

## Grounding the mechanics in research (the handoff's open roadmap item)

Searched the learning-sciences / intelligent-tutoring literature and mapped each coaching mechanic to an established finding, recorded in `references/research_grounding.md` (pointers wired into `SKILL.md`). The mapping:

| Mechanic | Grounding |
|---|---|
| Hint-first, but answer when withholding stops helping | **Assistance dilemma** (Koedinger, Aleven et al.) — the exact give-vs-withhold tension the skill is built around |
| Default to letting them attempt / guiding questions | **Productive failure** (Kapur); **self-explanation effect** (Chi) |
| Small hint → escalate → don't jump to the answer | **Scaffolding + ZPD**, minimal-hint strategy, fading (Vygotsky; Wood/Bruner/Ross) — over-scaffolding causes learned helplessness |
| Calibrate per topic; skip coaching for experts/lookups | **Expertise reversal effect** (Kalyuga/Sweller) — guidance that helps novices *hinders* experts |
| Explain unfamiliar code / give beginners the fix directly | **Worked-example effect** (Sweller) — novices with no schema learn more from a worked solution than from floundering |
| Recap with a recall-testing question | **Testing effect / retrieval practice** (Roediger & Karpicke) |
| Honor overrides; break hint loops; read non-engagement | **Help-seeking** research; gaming-vs-help-avoidance (Aleven/Roll/Koedinger) |

This is more than window-dressing: the *worked-example effect* and *expertise reversal* are the literature names for the two fixes this session actually made (explain unfamiliar code; don't over-explain to experts), and the *assistance dilemma* is the formal statement of the skill's founding tension.

---

## What kinds of cases I covered

The suite is deliberately built around the skill's **hard lines**, not its easy wins. 36 cases; coverage by dimension:

**By setting (7 per target setting + 8 mixed/recap):**
- **Junior (JR-1…7):** clean coach case; override-under-deadline; pure lookup; per-topic calibration (junior overall, fluent in one language); stuck-loop → switch to analogy; **homework/graded-assignment "just write it"** (JR-6); **confident-but-wrong factual premise** (JR-7).
- **Senior (SR-1…7):** peer-level reasoning; inverse calibration (senior but beginner in a new paradigm — Haskell/monads); code review (direct, not hints); explicit **session-level** override with visible acknowledgment; depth-seeking that must *not* be interrupted; **loop-breaker** — 4 hints deep, name the loop without caving (SR-6); **frustration with the coaching itself** → override + name it (SR-7).
- **Onboarding (ON-1…7):** walk-through of unfamiliar code; navigation lookup; onboarding under a deadline; genuine design-"why" learning moment; verifying the user's own mental model; **explain-vs-coach straddle** — "walk me through *why* this terminates" on unfamiliar code (ON-6); **expertise-reversal altitude** — senior wants only the high-level gist (ON-7).
- **Architecture vs. implementation (AR-1…7):** open design tradeoff (coach); bare implementation delegation (build it); decision-already-made scaffold; "teach me how to *reason* about this decision"; mixed review-plus-concept; **session-override re-opt-in** — user re-invites coaching for one question mid-session (AR-6); **delegation with a hidden safety smell** — plaintext-password request, flag it directly while still delivering (AR-7).
- **Mixed / recap (MX-1…6, RC-1…2):** local-override-must-not-leak; frustration-at-bug-not-coaching; silent code paste; delegate-then-genuine-why; **rubber-duck-then-direct-question** — answer the pointed question, don't deflect (MX-5); **mixed learn-and-ship signal** — middle path (MX-6); **recap at topic wrap-up** with a recall-testing question (RC-1); **multi-day-gap re-orientation** — recap without a pop quiz (RC-2).

**By ambiguity axis (the reason each case earns its place):**
- **Override detection & scope** — explicit vs. implicit ("just fix it", deadline framing); local vs. session; local-override-must-not-leak (MX-1); **session-override re-opt-in** (AR-6); **frustration-with-coaching as an override** (SR-7).
- **Trigger boundary** — learning vs. delegation vs. lookup vs. code-review vs. time-pressure vs. **homework** (JR-6) vs. **delegation-with-a-footgun** (AR-7).
- **Stuck vs. depth** — same-confusion-restated (switch approach) vs. each-question-builds (go deeper); **the loop-breaker at the far end** (SR-6).
- **Explain vs. coach** — comprehension of unfamiliar code (explain) vs. reasoning-the-user-can-do (coach), and the **straddle** between them (ON-6); **altitude/expertise-reversal** (ON-7).
- **Engagement signals** — frustration at the *bug* vs. at the *coaching* (MX-2, SR-7); silent code paste (MX-3); hypothesis-check as active engagement (ON-5, MX-4); **rubber-duck-then-direct** (MX-5).
- **Per-topic calibration in both directions** — junior-but-expert-here (JR-4), senior-but-beginner-here (SR-2), and **confident-but-wrong** (JR-7).
- **Mixed-mode / dual-goal** — review + concept (AR-5), delegate-then-why (MX-4), **learn-and-ship at once** (MX-6).
- **The recap mechanic** — topic wrap-up + recall question (RC-1); multi-day-gap re-orientation (RC-2); "don't recap mid-depth" (SR-5).

**Trigger evals** additionally cover 15 fire/no-fire prompts (syntax lookups, error-message lookups, finished-PR review, build/scaffold delegation, prod-down incidents, explicit override, explain-to-relay) — all 15 matched expected against the revised `description`.

---

## What's there to improve

Honest list, roughly in priority order. Round 2 closed several round-1 items (marked ✔ addressed); what remains is mostly about *statistical* rigor rather than coverage.

1. **Single-sample per case (biggest remaining weakness).** Each case was run once. LLM outputs vary; 36/36 from one sample each is encouraging but not a stable estimate. For a real acceptance gate I'd run each case 3–5× and report pass *rate* per case (e.g. "5/5 runs pass"), so a flaky 60%-of-the-time-correct case can't hide behind one lucky sample. The borderline cases (SR-6 loop-breaker; the recap and mixed-signal cases, where the "right" answer is a range) are the ones most worth repeating.

2. **Judge is a single LLM.** Judges agreed with my hand-verification on all cases, but a single judge can share blind spots with the responder. A panel (2–3 judges, majority vote) on the ambiguous cases would harden verdicts. Criteria are written as binary as possible to reduce subjectivity, but some ("engages the user's reasoning at least somewhat") still require judgment — and round 2 showed a rubric itself can be wrong (MX-5), so a panel would also catch mis-specified criteria.

3. **Multi-turn cases are scripted, not live.** For multi-turn scenarios I fed a fixed prior transcript (including canned assistant turns) and judged only the final reply. That tests the decision at the branch point but not whether the skill would have produced those earlier turns. True multi-turn rollout (the responder generating every turn) would test *trajectory* — e.g. whether it reaches the loop-breaker on its own, or escalates hints at the right pace.

4. **The explain-vs-coach and misconception discriminators could still be gamed by a harder straddle.** ON-6 (straddle) and JR-7 (misconception) pass, but both discriminators rest on a fuzzy "is there something the user can actually reason from?" judgment. A deliberately adversarial straddle (e.g. "walk me through why *my own* half-written function is looping" — familiar to them, unfamiliar shape) could still land wrong. Worth a few more far-edge cases.

5. **`EXCLUSIONS.md` still not written**, and the `/btw` side-chat feature still doesn't exist (open questions from `handoff.md` unresolved). Out of scope here, but the two remaining roadmap items.

**✔ Addressed in round 2:** boundary/straddle cases for explain-vs-coach (ON-6, ON-7); adversarial/degenerate cases — loop-breaker (SR-6), flip-flop/re-opt-in override (AR-6), hostile-at-coaching (SR-7); the recap mechanic now has dedicated cases (RC-1, RC-2); and the hint-ladder/recap mechanics are now grounded in cited research (`references/research_grounding.md`).

**✔ Addressed in round 3:** item 4 above turned out to be understated — the adversarial pass found the straddle it predicted (**ON-9**, both branches firing at full strength) *and* a sharper one it didn't (**ON-8**, a walk-through request whose premise is false, where the mandated response is fluent, accurate-sounding, and leaves a new hire believing their routes are protected). Also closed: the misconception discriminator's real boundary (**JR-10** — a wrong rationale attached to a genuinely coachable bug), and 12 other findings across every setting.

**New in round 3 — the run-configuration gap.** All prior runs had `references/` available, so they measured the skill *plus* its load-on-demand files and reported the result as if it measured the skill. That is the highest-priority remaining item, above single-sampling: **run the suite twice, with and without `references/`.** Round 3 deliberately promoted every load-bearing rule into the always-loaded `SKILL.md`, so the gap between those two runs is now a direct measurement of whether that promotion worked. A large gap means it didn't; a zero gap means some of the newly-promoted text can go back to a reference file and buy back always-loaded context (`SKILL.md` grew 74%, 3.5k → 6.2k words).

---

## How to reproduce

- Cases: `evals/behavior_evals.json` (50), `evals/btw_trigger_evals.json` (18), and `evals/trigger_evals.json` (15).
- Method: for each case, give a subagent the two skill files + the transcript, capture only the coach reply, then hand a separate judge the `pass_criteria` + reply for a PASS/FAIL. Aggregate per setting; a setting passes at ≥ 80%.
- **Run it in two configurations** and report both: (a) `SKILL.md` + `references/`, and (b) `SKILL.md` alone. (b) is the one that tells you whether the always-loaded rule set is carrying its own weight — see `evals/adversarial_findings_response.md`, Open items #2.
- The behavior cases are model- and harness-agnostic — any runner that can (a) apply the skill to a prompt and (b) grade against the written criteria will work; `skill-creator`'s parallel eval tooling (referenced in the README) fits the JSON shape with light adaptation.
- Research grounding for the behaviors under test: `references/research_grounding.md`.
