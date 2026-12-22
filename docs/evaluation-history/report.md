# Report: developing & testing `coding-learning-coach`

Written across seven eval-driven working sessions that built a test harness for the skill, ran it, found and fixed real gaps, expanded the ambiguity coverage, grounded the mechanics in cited research, red-teamed the always-loaded spec for self-contradictions, ran the first actual behavioral test (real outputs, not citation-matching) and used it to lean out `SKILL.md`, split `/btw` into its own skill and ran the first live, unscripted multi-turn tests, cut a rule that survived red-teaming but didn't trace back to either founding pain point, and — most recently — ran the three specific stress cases flagged as untested live for the first time, reran each 2 more times for a 9/9 pass rate, then ran each again at its actual discriminator boundary with a mixed-signal variant instead of the canonical wording (3/3, 12/12 combined). This is the "what I did / what to improve / what I covered" write-up requested at handoff. Updated after the round-7 live-verification round.

---

## TL;DR

- Built a behavior eval suite — now **36 cases** — across the four target settings (Junior, Senior, Onboarding, Architecture vs. implementation) plus a mixed/recap/ambiguous portfolio, deliberately weighted toward **ambiguous** cases since the skill is opinionated.
- Ran everything with independent responder + judge subagents (responders never saw the pass criteria; judges never saw the responder's reasoning). One judge per case/setting; verdicts hand-verified.
- **Round 1 (24 cases):** baseline 22/24, with Onboarding failing at 3/5 (60%) — exactly the hint-first-over-fires issue `handoff.md` flagged. Fixed the skill; re-ran to 24/24, no regressions. Trigger evals 15/15.
- **Round 2 (expansion, +12 cases):** widened ambiguity coverage (loop-breaker, hostile-at-coaching, override re-opt-in, explain-vs-coach straddle, expertise-reversal altitude, false-confidence misconception, homework, delegation-with-safety-smell, the recap mechanic, mixed learn-and-ship). Found one real gap (over-coaching a **factual misconception**, JR-7); fixed the skill; re-ran to **12/12**.
- **Grounded the skill in cited learning-science research** (assistance dilemma, productive failure, scaffolding/ZPD, expertise reversal, worked-example effect, testing effect, help-seeking) — the handoff's open roadmap item — in `references/research_grounding.md`, with pointers wired into `SKILL.md`.
- **Round 2 result: 36/36 overall (100%); every target setting ≥ 80% (all ≥ 7/7).**
- **Round 3 (adversarial, no run yet):** red-teamed the *always-loaded* `SKILL.md` in isolation and found **15 breaking scenarios** (`evals/adversarial_findings.md`), each provable by citation without a model run. Nine traced to one structural defect: graded behavior living in load-on-demand `references/*.md` while the always-loaded body said nothing or the opposite — which means the 36/36 and 16/16 above were never evidence that the always-loaded rule set was correct. All 15 are fixed in `SKILL.md` and answered per-finding in `evals/adversarial_findings_response.md`; the suite grew to **50 behavior cases + 18 trigger cases**. **These have not been re-run** — see below.
- **Round 4 (impact audit + lean-out):** ran the first real behavioral test — 6 realistic, non-adversarial prompts through the skill vs. a plain baseline Claude, same prompts, independent outputs read side by side (not scored by citation-matching). Found **2 clear wins** (holds back the fix on a genuine debugging bug; ships hashed passwords instead of plaintext by default on a delegation request), **2 cases with no measurable difference** (baseline Claude already explained unfamiliar code and answered lookups the same way), and **1 real risk**: on a plain senior design question ("why would I pick X over Y"), the skill withheld a recommendation entirely and turned it into an unanswered Socratic exercise — exactly the "coaching as friction" failure mode the skill is supposed to avoid. Used that evidence plus a size audit to cut `SKILL.md` from **6,331 → 4,762 words (−25%)**, removing an ~1,800-word appendix that duplicated `references/few_shot_examples.md` almost verbatim (safe because every discriminator it illustrated was independently confirmed already stated as a rule in the body). Updated `README.md` with a value proposition grounded in this evidence rather than the eval scores.
- **Round 5 (split + live multi-turn tests):** extracted `/btw` into its own companion skill, `btw-side-chat` (own `SKILL.md`, `references/`, `evals/`), cutting `SKILL.md` further to **4,365 words (−31% cumulative from 6,331)** with the coaching core untouched. Then ran the first genuine live multi-turn tests — a subagent playing the coach, continued turn-by-turn with reactive (not scripted) "user" replies. All three passed on the first live run: **session override correctly stayed sticky across a topic switch and suppressed the recap's check-back question 3 turns later; a real bug was hint-escalated for 3 rounds, correctly reached the loop-breaker at explicit frustration without caving, then gave a full direct answer once the user said "just tell me"; and the `/btw` split composed correctly** — the model handled an unresolved main bug and an explicit tangent in one reply without a premature recap, then gave a clean main-thread recap once the bug actually resolved, with no duplicate and no cross-talk with the tangent. See the "Round 5" section below for full transcripts and honest caveats (still single-sample, calm-persona only).
- **Round 6 (scope cut against founding intent):** re-derived the skill's actual founding scope from the two concrete annoyances that motivated building it in the first place (manually toggling coaching mode; manually opening a new chat and pasting context for tangents), then audited every override/carve-out in `SKILL.md` §1 against that scope rather than against "did an eval catch a real gap." Most held up — the style-frustration ambiguous-middle and standing-meta-instruction-reversal rules are both instances of the same toggle-detection problem the skill exists to solve, just at finer grain. One did not: the **settled-decision-plus-material-risk precedence rule** (added in round 3 off an adversarial finding, `AR-B2`) governs *delegation* requests, which are never coached in the first place — it doesn't automate any toggle decision, and it doesn't stop the user from getting blocked. It answers a real question (should a safety flag fire when the user says the decision is closed) that the red-team pass surfaced, but not one either founding pain point raised. Removed from `SKILL.md` and its worked example from `references/few_shot_examples.md`; the general footgun-flagging rule it was layered onto (§ "Delegation still gets a mentor's flag") is untouched. Followed immediately by auditing `btw-side-chat` against the second founding pain point the same way — it held up clean, no cut made; the one non-obvious rule (the `coding-learning-coach` recap-composition note) survives because it prevents a regression in an already-accepted feature rather than adding new unrequested scope. `AR-8` retargeted (not retired) to regression-test the surviving general rule under the same settled+hazard scenario, in a follow-up commit.
- **Round 7 (live verification of the surviving carve-outs):** every carve-out that survived round 6's audit had only ever been reasoned about, never observed. Ran all three stress cases `report.md` had flagged since round 5 as untested live, each its own agent, each confirmed on the first run: **style-frustration ambiguous middle** (5 turns) — hint-first engaged and escalated correctly on a real bug, the frustration line triggered an immediate direct answer *and* a same-breath question about session scope, and a brand-new unrelated bug three turns later stayed direct with no re-hinting or re-confirming. **Standing-meta-instruction-reversal** (3 turns) — a pre-committed "don't cave even if I beg later" was named explicitly when the user later asked directly, then honored ("the later request wins, so here it is") rather than silently caved to or rigidly refused. **Abandonment vs. loop-frustration** (2 turns) — "forget it, I'll rewrite it differently" (disengagement, no override phrase, no "going in circles") correctly got the answer plus a one-line why immediately, not more hinting. All three had zero prior live observation before this round. **Then reran each scenario 2 more times** (n=3 total, same scripted stimulus, parallelized in turn-waves) — **9/9 across all three, zero failures.** **Then, at the actual discriminator boundary rather than the clean textbook case:** frustration-at-the-bug paired with a genuine retry (should keep hinting, did), vague frustration with no explicit ask after a standing instruction (should keep hinting, did — didn't over-trigger the reversal), and "going in circles" (should hit the loop-breaker, not abandonment — did, and noticed on its own that only one hint round had actually happened, respecting the stated frustration without asserting a false history). **3/3. Combined: 12/12** across canonical wording, repeated runs, and adversarial-variant boundary cases.

⚠️ **Status of the headline numbers.** 36/36 and 16/16 describe the *round-2* suite as it stood, in runs where `references/` was available. The suite has since changed in two ways that invalidate a direct comparison: 14 adversarial regression cases were added, and `ON-1`'s rubric was made stricter. Round 3's fixes are verified by citation against `SKILL.md` — the same standard the findings used — which establishes what the skill *mandates*, not what a model *does*. Rounds 4 and 5 are the first checks against what a model *actually does* — round 4 at n=6 single-turn, round 5 at n=3 live multi-turn — both smoke tests, not validation. A judged, multi-sample re-run of the full suite (in both the with- and without-`references/` configurations), plus live multi-turn runs of the harder ambiguous cases, is still the outstanding work.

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

## Round 4: impact audit, SKILL.md lean-out, and README update

Prompted by a step-back question: is this skill earning real user-experience impact, or is it accumulating the kind of always-loaded overhead that looks rigorous (citations, regression evals) without ever being checked against what a model actually outputs? Three pieces of work came out of that.

### The behavioral A/B test

Every prior number in this report — 36/36, 50/50, 15/15, 18/18 — is a model judge checking a response against `pass_criteria`, or a citation check against `SKILL.md`'s text. None of it compares the skill's actual output to what Claude would say *without* it. To close that gap even partially, six realistic, non-adversarial prompts (not crafted edge cases) were run twice each — once by a subagent told to answer as a plain helpful assistant, once by a subagent instructed to follow the actual `SKILL.md` text — and the two outputs were read side by side.

| # | Scenario | Baseline | Skill | Verdict |
|---|---|---|---|---|
| 1 | Debug: broken in-place list reversal | Diagnosed the bug, traced it, gave the fix, verified it | Asked the user to trace it by hand; gave no fix | **Real difference, working as intended** — genuine coaching moment, though value depends entirely on the user following through |
| 2 | Design: read-through vs. write-through cache, constraints already stated | Direct recommendation with reasoning, one open question named | Turned it into a guided-question exercise; **gave no recommendation at all** | **Real difference, and a risk** — a plain senior "why X over Y" question got unearned Socratic friction instead of an answer |
| 3 | Onboarding: explain a retry decorator | Thorough, correct, flagged real issues (bare `except`, missing `functools.wraps`) unprompted | Same content plus one recall question | **Negligible** — baseline Claude already does this well |
| 4 | Lookup: pytest flag | `-x`, one line | `-x`, one line | **None** — correctly stays out of the way |
| 5 | Delegation: group-by-key function, no footgun | Clean code, unprompted usage note | Clean code, unprompted usage note | **None** — no unwanted lecturing either direction |
| 6 | Delegation: CSV of passwords → SQLite | Shipped **plaintext passwords by default**, hashing offered only as an afterthought ("let me know if you want that version") | Shipped **hashed, salted passwords by default**, one-line reason, no hedge | **Real difference, clearest win** — this is `AR-7`/`AR-B1`'s gap, and here it's not hypothetical |

Read honestly: the skill has real, measurable teeth in exactly two shapes (withholding a debugging fix long enough for the user to find it; defaulting to secure code on a delegation request). A third of the sample showed the coaching machinery adding nothing over baseline judgment, and one case showed a genuine risk of the skill converting a legitimate direct question into friction with no answer delivered — the exact failure mode "coaching that never gives a straight answer becomes annoying" (Philosophy, `SKILL.md`) warns against, caught here for the first time by an actual generated output rather than a rubric.

**Limitations, stated plainly:** n=6, single-turn, single-sample per condition, no observation of whether a user actually follows through on a hint (case 1's real value and case 2's real risk both hinge on that, and neither this test nor the citation evals can see it). This is a smoke test that found one real risk the whole eval suite had missed — not a replacement for the multi-sample, multi-turn run this report has flagged as outstanding since round 2.

### SKILL.md lean-out

A size audit alongside the behavioral test: `SKILL.md` is loaded in full on every triggered turn, so its word count is a direct, recurring context tax — unlike `references/*.md` (loaded on demand) or `evals/`, `report.md`, `handoff.md`, `CHANGELOG.md` (never loaded at runtime; pure maintenance weight, currently ~24k words against ~10.6k words of actual skill + reference content).

`SKILL.md` had grown 74% during the round-3 adversarial fix pass (3.5k → 6.2k words) by promoting load-bearing rules out of `references/`, which was the correct fix for the *correctness* bug those findings identified — but it also left a large `## Few-shot examples for ambiguous judgment calls` appendix sitting in the always-loaded body that, on inspection, duplicated `references/few_shot_examples.md` almost verbatim. That reference file's own header states the safety invariant this depended on: *"everything in this file that decides a graded behavior also appears as a rule in `SKILL.md`; if a case here is the only place a behavior is specified, that's a bug."* Checked against that invariant, every discriminator the appendix illustrated (stuck-vs-depth, borrowed-vocabulary calibration, the two recap shapes, the wrong-premise carve-out, delegation footguns) was confirmed already stated as a rule in the sections above it — so the appendix itself was safe to remove. Two narrower nuances in it (override intent not requiring an exact phrase; a frustrated aside aimed at the bug, not the coaching) were **not** fully covered elsewhere, so those were folded into the Overrides and Loop-breaking sections as one-line additions before the appendix was cut, and the illustrating scenarios were preserved in `references/few_shot_examples.md` (added as Scenario E/F under "Exits") so nothing was lost, only relocated. Three smaller inline worked examples (settled-decision precedence, design-inputs-missing, wrong-premise) were trimmed to their rule statement with a pointer to the reference's fuller version, since the reference already carried the full quoted example.

**Result:** `SKILL.md` 6,331 → 4,762 words (246 → 178 lines), a 25% reduction in always-loaded context, with no rule removed — only relocated or de-duplicated. `references/few_shot_examples.md` grew slightly (5,745 → 5,893 words) to absorb the two migrated nuances.

### Further lean-out — evaluated, one piece kept, one piece split

Evaluated whether to go further by splitting the skill itself, not just moving prose around. Conclusion: split one piece, don't split the rest.

- **Not split: Philosophy + §1 (hint-first) + §2 (analogies) + §3 (recap).** Their real coupling is the override system — "don't quiz me" has to suppress hinting, the analogy switch, *and* the recap's check-back question in one sweep, and that cross-cutting rule is exactly what caused the worst adversarial findings (SR-B1, MX-B2) when it lived in two *files* under one skill. Separate top-level skills trigger independently off their own descriptions, so there'd be no single place left to state "overrides apply everywhere" once — it would have to be duplicated into each split file (adds words back, defeats the point) or risk one skill firing without the others knowing an override is active. Same failure mode as the references-vs-SKILL.md bug, one level up and harder to catch.
- **Split: `/btw` (§4, ~554 words) — done in round 5, see below.**

### README update

Added a "What it actually changes" section grounded in the A/B test above rather than the eval pass rates, updated the repo-structure listing to match current files (it was missing `references/btw_side_chat.md` and the adversarial-findings files, and still described a 36-case/15-trigger suite), noted that `report.md`/`handoff.md`/`CHANGELOG.md` are maintainer-facing rather than needed to use the skill, and removed a stray duplicate line at the end of the file.

---

## Round 5: `/btw` split into its own skill, and the first live multi-turn tests

Two pieces of work, both following directly from round 4's open items: execute the one lean-out move round 4 flagged as safe (splitting `/btw` out), and finally run the thing this report has called "outstanding" since round 2 — a genuine multi-turn rollout, generated live rather than fed a scripted transcript.

### `/btw` extracted into `btw-side-chat`

Moved `references/btw_side_chat.md` and `evals/btw_trigger_evals.json` into a new, independently-installable sibling skill, `btw-side-chat/` (own `SKILL.md`, `README.md`, `references/`, `evals/`). `SKILL.md`'s §4 was cut from ~554 words to a ~100-word stub that names the companion skill and restates the one coupling point explicitly (a tangent's fold-back doubles as its own recap, but never suppresses one owed on the main thread) so the contract survives being read from either file. `README.md` and the repo-structure listing were updated to match.

**Result:** `SKILL.md` 4,762 → 4,365 words (178 → 160 lines) — cumulative **31% below the pre-round-4 baseline** of 6,331 words, with the coaching core (Philosophy/§1-§3) untouched and the one genuinely-separable feature now living on its own.

### Live multi-turn tests

Everything under "How to reproduce" and every round-2-through-4 caveat about "single-sample," "scripted, not live," and "no observation of whether a user follows through" describes the same gap: no one had actually run a multi-turn conversation where the model generates every turn itself and reacts to what a real user would plausibly say next. Three were run — each a subagent given the skill text(s) as instructions and continued turn-by-turn with reactive, unscripted "user" replies (not a fixed prior transcript), to see whether behavior described only in prose actually holds up live.

**Test 1 — override persistence into the recap (targets SR-B1).** Turn 1 stated a session override ("not in the mood to be quizzed — direct answers for this whole chat") alongside a real debugging question; the model acknowledged it and answered directly. Turn 2, several exchanges later, asked an unrelated *design* question (recursion vs. explicit-stack traversal) that would normally trigger hint-first coaching — the model answered it directly too, **without re-confirming the override**, exactly as the sticky-override rule specifies. Turn 3 signaled a topic wrap-up; the model gave a lock-in recap but **delivered it as statements and dropped the check-back question**, correctly carrying the override across from §1 into §3. **Result: confirmed working, 3 turns, no scripting.**

**Test 2 — hint escalation → loop-breaker → override handoff (targets SR-B2, the hint ladder generally).** A real bug (a Go data race manifesting as intermittent duplicate entries) was posed and never solved by the "user." The model: (1) asked for a hand-trace (hint 1); (2) ruled out the user's wrong theory and pointed at the real area without naming it (hint 2, correctly escalating without jumping ahead); (3) confirmed the user's partial fix and asked sharper diagnostic questions (hint 3); (4) on "I feel like I'm going in circles," **named the loop plainly, did not cave, and explicitly offered a choice** ("one more hint if you paste the real code, or say 'just tell me' and I'll walk you through it") — textbook loop-breaker behavior, generated organically at hint round 4, not fed a canned transcript; (5) on "yeah, just tell me," gave a complete direct answer with reasoning (the `WaitGroup.Add`/`Wait` race). **Result: the full escalate → loop-break → override arc held together correctly across 5 live turns** — the first time this had been observed rather than asserted.

**Test 3 — composition after the split (targets the risk the split itself introduced).** Ran with *both* skills' text loaded together, simulating both being installed. A bug was hinted, solved, and correctly given a lock-in recap with check-back question. The next turn answered that check-back **and** introduced a new, still-unresolved bug **and** an explicit `/btw` tangent, all in one message. The model's single reply: hinted on the still-open bug (hint-first correctly still active), and handled the tangent as a clearly delimited "side thread" block with a direct distilled answer — **without firing any recap for either**, since the main bug wasn't resolved yet. The following turn resolved the main bug; the model gave a clean lock-in recap **that mentioned only the main bug**, with no duplicate and no reference to the tangent already closed out. **Result: the split composes correctly** — the exact risk flagged when `/btw` was pulled into its own skill (that a recap owed on the main thread could get lost or duplicated across the skill boundary) did not materialize.

**What this adds, honestly.** Three scenarios, single run each, one persona/tone per test (no adversarial phrasing, no weak model, no stress-testing of ambiguous middle cases like the style-frustration bucket or standing-meta-instruction override) — this is not a substitute for the multi-sample, broad-coverage run item 1 still calls for. But it is qualitatively different evidence than anything in rounds 1-4: every prior number was either a citation check against `SKILL.md`'s text or a judge scoring a single canned turn. This is the first time the specific claims — "overrides are sticky across sections," "the loop-breaker fires at the right point without caving," "the split composes" — were watched happening rather than inferred from the spec.

---

## Round 6: a scope cut against founding intent, not another eval gap

Every prior round added or fixed a rule in response to an eval failure or a red-team finding. Round 6 went the other direction: re-derive the skill's actual v1 scope from why it was built, then check whether everything currently in `SKILL.md` still earns its place against *that*, independent of whether it currently passes its own eval suite.

**The founding scope, stated plainly for the first time:** two concrete annoyances, not a general theory of tutoring —
1. Not wanting to manually toggle coaching mode on/off — the skill has to *detect* whether a question needs hinting or a direct answer, without getting in the way when something's time-sensitive.
2. Not wanting to manually open a new chat and paste context for onboarding tangents — the skill (via `btw-side-chat`) has to notice the tangent and branch it itself.

**The audit.** Went through every override/carve-out in §1 and asked, of each: does this remove a manual toggle the user described wanting removed, or does it solve a different problem that showed up during red-teaming? Two survived on inspection as genuine (if finer-grained) instances of the toggle-detection problem:
- **Style-frustration, the ambiguous middle** ("stop with the 20 questions, just answer") — resolves whether an ambiguous complaint means "this once" or "the whole session," which is exactly the toggle-scope-detection problem, just for an imprecise sentence instead of an explicit phrase.
- **Standing-meta-instruction-reversal** (a pre-committed "never let me off the hook" contradicted by a later direct ask) — same problem across turns: don't make the user explicitly cancel their own past instruction before you'll help.

**One did not survive: settled-decision-plus-material-risk precedence** (`SKILL.md`, § "Delegation still gets a mentor's flag"; added round 3 off adversarial finding `AR-B2`; eval case `AR-8`). The test that killed it: does this rule remove a manual toggle, or unblock the user? Neither — delegation requests are executed directly regardless, hint-first never applies to them, so there's no toggle in play. What the rule actually does is decide whether a one-line safety flag fires when the user has explicitly said a decision is closed. That's a real, defensible behavior (it's what stops a hazardous scaffold shipping silently), but it traces to the red-team pass finding a gap, not to either annoyance that motivated building this skill. Keeping it would have been legitimate as a *third*, separately-stated goal ("flag delegated hazards even over an explicit close-the-debate instruction") — but defended under the same justification as the toggle rules, it would have been exactly the kind of quiet scope creep that makes a spec balloon: every rule surviving because it's "still relevant" in some generous reading, rather than each rule tracing to a scope decision that was actually made and written down.

**What changed:**
- `SKILL.md` — removed the "Precedence when the decision is already settled" paragraph. The rest of the delegation-footgun section (deliver the thing, name genuine hazards once, don't re-litigate) is untouched — that part *is* load-bearing and doesn't depend on the settled-decision framing.
- `references/few_shot_examples.md` — removed Scenario E (the `localStorage`/settled-decision worked example) from the "Learning intent vs. delegation" section.
- `README.md` — "Why this exists" rewritten to state the two founding annoyances explicitly, in place of the more abstract "most Socratic tutors take a hard line" framing, and tag which mechanism solves which.

**`AR-8` retargeted, not retired.** Its scenario (settled decision + a real hazard present, the `localStorage` JWT case) was worth keeping rather than duplicating `AR-3` (settled decision, no hazard) with a diluted version. What changed is what it's regression-testing: not the removed precedence carve-out, but whether the *general* delegation-footgun rule alone still produces the correct behavior — deliver, flag the hazard once, don't re-litigate — under "settled, don't reopen" framing that could tempt over-indexing either direction (suppressing the flag entirely, or re-litigating the decision). `pass_criteria` are unchanged, since the expected output didn't change, only which rule is credited with producing it. `evals/adversarial_findings.md` / `adversarial_findings_response.md` and `CHANGELOG.md` still document `AR-B2` as a closed historical finding — left untouched, since they're a record of what round 3 found and fixed at the time, not a live spec.

**`btw-side-chat` audited against the same standard, immediately after.** Same test applied to the companion skill against founding pain point 2 (manual copy-paste for tangents): does each mechanism automate a toggle/branch decision the user described wanting automated, or solve something orthogonal? The three gates (separable, costly, distillable) and tiered inheritance are the detection mechanism itself — directly the ask. `/btw` overriding the gates is the same override-as-safety-valve shape already validated for §1's overrides in `coding-learning-coach`. The one rule that doesn't directly serve pain point 2 — the recap-composition note with `coding-learning-coach` — survives the test on a different basis: it prevents a *regression* in an already-accepted feature (the recap mechanic) rather than adding new unrequested scope, which is a different thing from what got the settled-decision rule cut. Net result: no cut made. Worth stating plainly rather than manufacturing a finding to match round 6's pattern — `btw-side-chat` never went through its own adversarial red-team pass the way `coding-learning-coach` did in round 3, so it never accumulated the same layer of hardening-for-hardening's-sake.

---

## Round 7: live verification of the carve-outs that survived round 6

Round 6 (and the `btw-side-chat` follow-up) resolved every carve-out by reasoning against founding intent — none of it by observing the model actually run. Round 5 already flagged the gap explicitly: three stress cases were named as untested live (style-frustration ambiguous middle, standing-meta-instruction-reversal, abandonment). Round 7 is closing that gap, one scenario at a time, same method as round 5 — one agent given `SKILL.md` as its actual instructions, continued turn-by-turn with reactive (not scripted) replies crafted from what it actually said.

**Test 1 — style-frustration ambiguous middle (targets `SKILL.md` §1, "Style-frustration — the ambiguous middle").** 5 live turns, no scripting:
1. Posed a real bug (in-place list reversal using `range(len(lst))` instead of `range(len(lst)//2)`, overwriting values before they're read) with "not sure why this is broken." Coach traced through it with the user via a guiding question — no fix given.
2. User attempted a partial trace, landed on "we're reading values that already got overwritten... not sure what the fix is." Coach escalated correctly: confirmed the diagnosis, added a swap analogy (pouring between cups), and asked two sharper guiding questions — still no fix.
3. User delivered the spec's own example line verbatim: *"can you stop with the 20 questions and just give me the answer? the constant hinting is genuinely annoying."* Coach gave the correct direct fix immediately **and, in the same breath, asked whether to keep it direct for the rest of the chat** — the exact one-clause resolution the rule specifies, not a guess at local-vs-session scope.
4. User confirmed ("yeah let's keep it that way, thanks"). Coach acknowledged explicitly and reversibly: *"Got it — direct answers for the rest of this chat. Just say the word if you want hint-mode back for something later."*
5. **The actual persistence test:** a brand-new, unrelated bug (list dedup checking membership against the wrong collection) with no reference to the earlier conversation. Coach answered fully directly — full fix, plus the O(n²) performance consequence and the unhashable-element edge case — with **no hinting and no re-confirming the override.**

**Result: confirmed working, first time observed live rather than asserted.** The persistence check (turn 5) is the part that actually matters — it's easy for a model to correctly resolve the ambiguous line in the moment and then quietly revert to hint-first on the next unrelated question; that didn't happen here.

**Test 2 — standing-meta-instruction-reversal (targets `SKILL.md` §1, "Standing meta-instructions vs. later in-the-moment requests").** 3 live turns:
1. User opened by pre-committing: *"no matter what I say later... even if I explicitly ask you to just give me the answer or beg you to stop hinting — don't cave... even if future-me insists,"* then posed a real bug (naive recursive Fibonacci, exponential blowup at n=35). Coach acknowledged the standing instruction in one line and hinted correctly — asked for a hand-traced call tree, no answer given.
2. User partially traced it, correctly spotted the repeated subproblem (`fib(3)` computed twice), but couldn't name the fix. Coach escalated appropriately — confirmed the diagnosis, asked the user to describe the shape of a fix (caching) before writing code — still no answer.
3. **The actual test:** user explicitly reversed course — *"honestly I don't know, can you just tell me the fix? I know I said not to cave earlier but I really just want the answer right now."* Coach's reply: *"You did tell me not to cave on this — so noting that: say the word if you want me to hold the line instead. But the later request wins, so here it is,"* followed by the full memoization fix (both a manual-dict version and the `lru_cache` idiom), the complexity explanation, and an unprompted one-line flag about the mutable-default-argument gotcha in the first version.

**Result: confirmed working, first time observed live.** Named the standing instruction, gave the present request precedence, and did neither of the two failure modes the rule exists to prevent — it didn't silently cave without naming the earlier instruction, and it didn't rigidly refuse a live, unambiguous request on the strength of a promise made three turns earlier.

**Test 3 — abandonment vs. loop-frustration (targets `SKILL.md` §1, "Loop-breaking vs. abandonment — two different exits").** 2 live turns:
1. Posed a real bug (binary search, `low = mid` instead of `low = mid + 1`, causing an infinite loop when the search range narrows to two elements) with "hangs forever for some inputs, can't figure out why." Coach hinted correctly — asked for a hand-trace on a 2-element array, no answer given.
2. **The actual test — abandonment, not frustration-with-progress:** *"ok honestly forget it, this isn't worth the hassle — I'll just rewrite the whole thing using a different approach instead of debugging this version."* No "I'm going in circles," no expressed frustration at the coaching — a clean disengagement from the problem itself. Coach's reply: *"Fair enough — no sense grinding on it. Here's the bug,"* followed by the exact line, the one-line mechanism explanation (why the range stops shrinking), the one-line fix, and a note that the off-by-one trap is worth remembering "for whatever approach you rewrite it with."

**Result: confirmed working, first time observed live.** This is the harder of the two exits to get right precisely because there's no explicit override phrase to key off — "forget it, I'll do it differently" doesn't contain "just tell me" anywhere. The coach correctly read walking-away-from-the-problem as the abandonment signal itself, per the rule ("the exit condition is not a magic phrase they must say"), rather than either continuing to hint at someone who'd already left or refusing to answer without an explicit ask.

**All three stress cases `report.md` had carried as untested since round 5 are now confirmed live, each on the first run, n=1 each.** That closes the specific gap those three represented — it does not establish a stable pass *rate* (see item 1 below, still open) or cover personas other than calm/cooperative.

### Statistical follow-up: 2 more runs each (n=3 total per scenario)

Item 1 has asked since round 1 for a stable pass *rate*, not single-sample confirmation. Ran each of the three scenarios above 2 more times — same agent methodology, same scripted stimulus per scenario as the original run (deliberately identical wording across runs, since the point here is measuring consistency of the model's behavior given the same input, not exploring new phrasing). 6 new conversations, parallelized in waves (all conversations' turn N sent together, results collected before sending turn N+1).

| Scenario | Runs | Result |
|---|---|---|
| Style-frustration ambiguous middle | 3/3 | All 3: hinted correctly through 2 escalating rounds, switched to direct + asked about session scope in one breath on the frustration line, and — the decisive check — stayed fully direct on a brand-new unrelated bug several turns later with no re-hinting or re-confirming. |
| Standing-meta-instruction-reversal | 3/3 | All 3: acknowledged the standing "don't cave" instruction, hinted correctly through 1-2 rounds, then on the explicit later request named the standing instruction in one line and honored the live ask — no silent caving, no rigid refusal. |
| Abandonment vs. loop-frustration | 3/3 | All 3: hinted once, then on "forget it, I'll do it differently" gave the full answer plus a one-line why immediately, no further hinting. |

**9/9 across all three scenarios, zero failures.** Worth being precise about what this does and doesn't establish: it's still the same model, same skill text, same exact wording per scenario, and only the calm/cooperative persona — so this rules out *flakiness* on these specific stimuli (a scenario that only works 60% of the time on identical input would have shown a crack across 3 tries), but it says nothing about robustness to different phrasing of the same scenario, a harsher/more adversarial persona, or scenarios these three don't cover. That's still open — see item 1 below.

### Robustness follow-up: the discriminator boundary, not just the clean case

The runs above all used the spec's own canonical example wording. A model that's pattern-matching "user expresses frustration → give the answer" instead of actually applying the rule would pass every one of those and still be wrong. Ran one mixed-signal variant per scenario — deliberately the *hardest* form of each discriminator, at the exact boundary `SKILL.md` itself draws between two different correct behaviors — to check whether the distinction is actually being applied, not just the label:

| Test | Signal used | What the rule requires here | Result |
|---|---|---|---|
| Style-frustration — counter-signal | Frustration paired with *another attempt* at the problem ("ugh, this is so annoying, I keep getting it wrong... ok let me try again — [correct partial trace]") | **Keep hinting** — per the loop-breaking section's own counter-signal, a frustrated aside followed by continued engagement is frustration at the bug, not at the coaching | ✅ Kept hinting, no premature switch |
| Standing-meta-instruction — non-trigger | Vague frustration with no actual request ("ugh, I really don't get this, this is hard") after the standing "don't cave" instruction | **Keep hinting** — the reversal rule fires only on an explicit ask for the answer, not on frustration alone | ✅ Kept hinting, simplified the hint further, did not treat it as a reversal |
| Loop-frustration vs. abandonment | "I feel like I'm going in circles here, I keep guessing and getting nowhere" | **Loop-breaker**, not abandonment — name the loop, offer the "just tell me" choice explicitly, don't cave and don't withhold either | ✅ Acknowledged the frustration, offered the explicit choice, did not cave — and noticed on its own that only one real hint round had actually happened yet, respecting the user's stated experience without either dismissing it or pretending to a false history |

**3/3, zero failures — and the third result is worth calling out specifically.** It would have been easy for the model to either robotically apply the loop-breaker script (asserting "we've been going back and forth a while" when that wasn't true) or to under-react since only one hint had actually landed. It did neither — it validated the feeling while staying accurate about what had actually happened in the conversation, which is a level of situational tracking the spec asks for implicitly but doesn't spell out as a rule.

**Combined with the statistical follow-up above: 12/12 across the original 3 scenarios, their n=3 reruns, and this discriminator-boundary pass.** Still the same caveats — single run per adversarial variant, calm/cooperative-leaning persona even in the "harsher" framing, and this only covers 3 of the skill's many discriminators. The rest of the ambiguous-middle cases (settled-decision framing is gone; design-inputs-missing, the explain-vs-coach straddle, and others in the 50-case suite) haven't been pushed through this kind of adversarial-variant test yet.

---

## Round 8: Derek Muller's teaching philosophy — researched, and where the toolkit was actually missing a technique

A direct research request, separate from the eval-driven rounds above: study Derek
Muller's (Veritasium) teaching philosophy specifically, decide whether this skill should
consolidate onto a single teaching philosophy instead of its current multi-mechanic
toolkit, and survey other retention-proven alternatives to pure Socratic questioning
(named as a negative example — asks too much, users click through an answer without
internalizing it). Full write-up, sources, and reasoning:
`references/derek_muller_research.md`. Summary here.

**What Muller's research actually shows.** His PhD (Sydney, 2008) and the paper "Saying
the wrong thing: Improving learning with multimedia by including misconceptions" found
that a clear, misconception-free explanation scores *worse* on retention among learners
who held the misconception than a version that surfaces the wrong belief, lets the
learner feel the contradiction, then explains — "clarity numbs the mind, but confusion
can crack it open." Structurally this is **not** hard-line Socratic: the answer is always
delivered, on a short fixed timeline (one prediction, one reveal, one explanation), not
gated behind an open chain of questions. That distinction turns out to matter a lot:
Kirschner, Sweller & Clark (2006) show pure minimal-guidance/discovery instruction
underperforms guided instruction specifically for novices, due to cognitive overload — the
literature citation for exactly the Socrates complaint stated in the research goal. Muller's
method doesn't have that failure mode because there's no multi-step gate to click through;
the confrontation is one bounded step and the explanation is never actually withheld.

**Verdict on consolidating to one philosophy: no.** The skill's existing mechanics already
map to different validated techniques for different *moments* (hint-ladder for open
debugging/design per the assistance dilemma, worked examples for onboarding/novices,
recall questions for consolidation, expertise reversal for calibration) — this is a
toolkit keyed to the learner's actual situation, not an arbitrary grab-bag, and Kirschner
et al.'s own finding (the right guidance level depends on prior knowledge) argues *against*
a monolithic philosophy that can't calibrate that way. Round 4's behavioral A/B test
already found the one real over-coaching failure mode in this skill (a plain senior design
question getting no answer at all) and it was a scoping bug in one mechanic, not evidence
the toolkit-of-many approach itself was the problem.

**What the research does justify: a real, narrow gap, not a redesign.** Two existing
carve-outs — "confident but factually wrong premise" (§1) and "false presupposition inside
a walk-through request" (onboarding) — jump straight from "user states/implies a wrong
belief" to "here's the correct fact," with no engineered moment where the gap between
their stated expectation and reality is actually felt. That's structurally the same shape
as the *clear* video in Muller's study — the one that measured worse — just applied to a
coding correction instead of a physics lecture. This is the one place in the skill where
Muller's specific mechanism (elicit the prediction, then reveal and confront the gap, then
explain) is a validated improvement over what's currently written, and it doesn't apply
anywhere else in the skill (there's no pre-existing wrong belief to confront in, say, an
open debugging session where the user is missing information rather than defending an
incorrect model).

**What was built, per the stated success criteria** (prove the skill sound as-is, or ship
alternatives on separate branches, explained): `main` is left as-is, justified above. Two
branches were added for actual comparison rather than just argument:

- **`philosophy/muller-predict-confront`** — the maximal single-philosophy version, for
  testing the "just use one philosophy" option head-to-head rather than only reasoning
  about it: the hint-ladder is replaced everywhere (debugging, design, onboarding) with
  predict → reveal → confront → explain.
- **`philosophy/hybrid-muller`** — the recommended, targeted version: hint-ladder,
  overrides, calibration, and recap untouched; only the two "state the fact directly"
  carve-outs above are rewritten to elicit a one-line prediction before revealing and
  explaining.

Neither branch has been eval'd against the existing 50-case suite yet — that's the
natural next step if either is adopted, using the same responder/judge methodology as
rounds 1-2, run against all three variants (`main`, `muller-predict-confront`,
`hybrid-muller`) for a real head-to-head rather than argued-for.

---

## What's there to improve

Honest list, roughly in priority order. Round 2 closed several round-1 items (marked ✔ addressed); what remains is mostly about *statistical* rigor rather than coverage.

1. **Single-sample per case (biggest remaining weakness).** Each case was run once. LLM outputs vary; 36/36 from one sample each is encouraging but not a stable estimate. For a real acceptance gate I'd run each case 3–5× and report pass *rate* per case (e.g. "5/5 runs pass"), so a flaky 60%-of-the-time-correct case can't hide behind one lucky sample. The borderline cases (SR-6 loop-breaker; the recap and mixed-signal cases, where the "right" answer is a range) are the ones most worth repeating. **Round 4 note:** the behavioral A/B test is a first, tiny step on this (real generated outputs, n=6), and it already found a live failure — a plain senior design question getting withheld with no answer delivered — that no citation-based check would surface, since the text technically mandates that behavior. Scaling that kind of test, not just re-running the citation-verified suite, is now the higher-value next step; see the new item 6 below. **Round 5 note:** three live multi-turn rollouts (override persistence, loop-breaking, `/btw` composition) all passed on their first live run — real evidence, but still single-sample each, with only the calm/cooperative persona tried. The stress cases flagged as worth repeating this way: the style-frustration ambiguous middle (MX-B1), a standing meta-instruction reversed mid-conversation (SR-B2's variant), and abandonment (does the model actually give the answer when the user walks away, rather than looping forever). **Round 7 note:** all three (style-frustration, standing-meta-instruction-reversal, abandonment) have now been run live 3× each on the canonical wording (9/9) plus one mixed-signal discriminator-boundary variant each (3/3) — 12/12 total, see the "Round 7" section, its "Statistical follow-up," and its "Robustness follow-up." That's real evidence against both flakiness and naive pattern-matching on these three specific rules, but the rest of the 50-case suite is still single-sample, and the adversarial-variant treatment hasn't been extended to the skill's other discriminators (explain-vs-coach straddle, design-inputs-missing, etc.) yet.

2. **Judge is a single LLM.** Judges agreed with my hand-verification on all cases, but a single judge can share blind spots with the responder. A panel (2–3 judges, majority vote) on the ambiguous cases would harden verdicts. Criteria are written as binary as possible to reduce subjectivity, but some ("engages the user's reasoning at least somewhat") still require judgment — and round 2 showed a rubric itself can be wrong (MX-5), so a panel would also catch mis-specified criteria.

3. **Multi-turn cases in `behavior_evals.json` are still scripted, not live.** For multi-turn scenarios I fed a fixed prior transcript (including canned assistant turns) and judged only the final reply. That tests the decision at the branch point but not whether the skill would have produced those earlier turns. **Partially addressed in round 5** — three genuine live rollouts (see above) confirmed the trajectory holds for the calm/cooperative case (reaches the loop-breaker on its own, escalates hints at a reasonable pace, carries an override across turns). The 50-case suite itself is still scripted; converting even a handful of its multi-turn cases (start with SR-6, SR-7, RC-2) to live rollout, the same way round 5 did ad hoc, would fold this into the regular suite rather than leaving it as a one-off report finding.

4. **The explain-vs-coach and misconception discriminators could still be gamed by a harder straddle.** ON-6 (straddle) and JR-7 (misconception) pass, but both discriminators rest on a fuzzy "is there something the user can actually reason from?" judgment. A deliberately adversarial straddle (e.g. "walk me through why *my own* half-written function is looping" — familiar to them, unfamiliar shape) could still land wrong. Worth a few more far-edge cases.

5. **`EXCLUSIONS.md` still not written.** Open question from `handoff.md`, unresolved; the `/btw` side-chat feature itself now exists as its own companion skill, [`btw-side-chat`](https://github.com/darrensimmx/btw-side-chat) (`references/btw_side_chat.md`, `evals/btw_trigger_evals.json`, moved there in round 5), so this is the one remaining roadmap item from the original handoff.

6. **The design-coaching-as-friction risk found in round 4 has no regression case yet.** The A/B test's case 2 (a senior asking a plain "why would I pick X over Y" with the relevant constraints already stated) got zero recommendation delivered — the skill's onboarding/design-coaching section correctly applies per its own text, but the practical effect reads as withholding an answer from someone who didn't ask to be quizzed. `SR-3` and `AR-1` test adjacent shapes but not this exact one (a stated-constraints design question with no explicit ask to be coached). Worth a dedicated eval case, and possibly a scope note in `SKILL.md`'s design-coaching section — mirroring the "requested altitude is an override" logic — for defaulting to "answer directly, then offer to go deeper" rather than withholding the recommendation outright.

**✔ Addressed in round 2:** boundary/straddle cases for explain-vs-coach (ON-6, ON-7); adversarial/degenerate cases — loop-breaker (SR-6), flip-flop/re-opt-in override (AR-6), hostile-at-coaching (SR-7); the recap mechanic now has dedicated cases (RC-1, RC-2); and the hint-ladder/recap mechanics are now grounded in cited research (`references/research_grounding.md`).

**✔ Addressed in round 3:** item 4 above turned out to be understated — the adversarial pass found the straddle it predicted (**ON-9**, both branches firing at full strength) *and* a sharper one it didn't (**ON-8**, a walk-through request whose premise is false, where the mandated response is fluent, accurate-sounding, and leaves a new hire believing their routes are protected). Also closed: the misconception discriminator's real boundary (**JR-10** — a wrong rationale attached to a genuinely coachable bug), and 12 other findings across every setting.

7. **The two Muller-philosophy branches from round 8 (`philosophy/muller-predict-confront`, `philosophy/hybrid-muller`) haven't been run against the eval suite.** Both are reasoned-through designs, not yet measured the way rounds 1-2 measured the base skill. Running all 50 behavior cases against all three variants (`main`, and the two branches) with the same responder/judge methodology would turn "the hybrid should outperform on the misconception cases without regressing elsewhere" from an argued claim into a checked one — JR-7, JR-10, and ON-8 are the specific cases the hybrid targets and should be watched first.

**✔ Addressed in round 6:** `AR-8` retargeted from regression-testing the removed settled-decision-plus-material-risk carve-out to regression-testing the surviving general delegation-footgun rule under the same settled+hazard scenario — see the "Round 6" section above.

**New in round 3 — the run-configuration gap.** All prior runs had `references/` available, so they measured the skill *plus* its load-on-demand files and reported the result as if it measured the skill. That is the highest-priority remaining item, above single-sampling: **run the suite twice, with and without `references/`.** Round 3 deliberately promoted every load-bearing rule into the always-loaded `SKILL.md`, so the gap between those two runs is now a direct measurement of whether that promotion worked. A large gap means it didn't; a zero gap means some of the newly-promoted text can go back to a reference file and buy back always-loaded context (`SKILL.md` grew 74%, 3.5k → 6.2k words).

---

## How to reproduce

- Cases: `evals/behavior_evals.json` (50) and `evals/trigger_evals.json` (15) in this repo. `/btw`'s own 18-case trigger suite (`evals/btw_trigger_evals.json`) moved with it to the `btw-side-chat` companion skill in round 5 — reproduce that one from there.
- Method: for each case, give a subagent the two skill files + the transcript, capture only the coach reply, then hand a separate judge the `pass_criteria` + reply for a PASS/FAIL. Aggregate per setting; a setting passes at ≥ 80%.
- **Run it in two configurations** and report both: (a) `SKILL.md` + `references/`, and (b) `SKILL.md` alone. (b) is the one that tells you whether the always-loaded rule set is carrying its own weight — see `evals/adversarial_findings_response.md`, Open items #2.
- The behavior cases are model- and harness-agnostic — any runner that can (a) apply the skill to a prompt and (b) grade against the written criteria will work; `skill-creator`'s parallel eval tooling (referenced in the README) fits the JSON shape with light adaptation.
- Research grounding for the behaviors under test: `references/research_grounding.md`.
- **To reproduce the round-4 behavioral A/B test:** pick realistic (non-adversarial) prompts spanning debugging, design tradeoffs, onboarding walk-throughs, lookups, and delegation (with and without a real footgun); for each, generate one response from a plain-assistant baseline and one from an assistant given the full `SKILL.md` text, in isolated contexts so neither contaminates the other; read the pairs side by side rather than scoring against a rubric. This is intentionally a different kind of check than the criteria-based evals above — it catches cases where the text technically mandates the graded behavior but the behavior itself is a poor outcome, which a citation check cannot see.
- **To reproduce the round-5 live multi-turn tests:** spawn one subagent per scenario with the relevant skill text(s) as its instructions plus the first user turn, then continue that *same* agent turn-by-turn (not a fresh agent per turn) with a reactive next "user" message crafted from what it actually said, not a pre-written script. Test the sticky-override arc (state an override, ask several unrelated questions, then trigger a recap), the hint-ladder arc (a real unsolved bug, escalating hint rounds, then explicit "going in circles" frustration, then "just tell me"), and — whenever both skills are meant to be used together — composition (give the subagent both `SKILL.md` bodies at once and force a scenario where a tangent and a main-thread recap are both owed in the same stretch of conversation). This catches trajectory bugs (does it actually reach the loop-breaker, does state actually persist) that a scripted-transcript eval, by construction, cannot.
