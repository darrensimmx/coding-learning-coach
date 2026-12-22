# Handoff Summary: coding-learning-coach

Context for whoever (or whatever) picks this up next — written after a working session that reviewed the skill's trigger conditions, restructured its files, and researched comparable skills already published. Read this before making changes.

## Objective of the skill

Turn Claude into a coding coach whose stated goal is **maximizing the user's learning**, not maximizing task-completion speed. Concretely:

- **Hint before answering** on reasoning/debugging/design questions, escalating gradually rather than jumping straight to the full answer.
- **Calibrate per topic, not per person** — someone can be advanced in Python and a beginner in Rust in the same conversation; skill level is read from the actual signal in front of Claude, not assumed from history.
- **Trigger without a magic phrase** — the signal is "unsolved problem + benefit from doing it themselves," inferred from context, not from the user saying "coach me" or "teach me."
- **Respect overrides, scoped correctly** — a one-off "just tell me" applies to that question only; a session-level override ("skip the hinting today") is sticky for the rest of the conversation.
- **Recap at natural checkpoints** (topic done, or on request) — short, testable, not a running commentary after every message.
- **Know when to get out of the way** — pure lookups, time-pressured debugging, code review of finished work, and clean delegation requests should not get hint-first treatment.
- **Keep the main conversation's context clean (`/btw`)** — when the user branches into a tangential sub-topic, route it into a separate side chat instead of letting it flood the main thread's context, so the primary task stays focused. (Not yet built — see "Feature ideas under consideration" for status and open questions.)

The core tension the skill is designed around: coaching that never gives a straight answer becomes an obstacle rather than help. Almost every rule in `SKILL.md` exists to draw that line somewhere defensible.

## What makes this skill's design choices distinctive

Two design bets, made deliberately, that differ from most comparable skills found in research (see below):

1. **Phrase-independent triggering.** Most comparable skills require an explicit activation phrase ("socratic mode," "guide me," "I want to learn this"). This skill infers the learning-shaped moment from context instead. Upside: doesn't require the user to know to ask for it. Downside (flagged, unresolved): without a phrase requirement, the trigger risks over-firing on ordinary delegation/production coding work that was never meant to be a learning exercise.
2. **Scoped, honored overrides instead of an absolute rule.** Most comparable skills take a hard line — "never give the answer, even if asked." This skill treats "just tell me" (and its many implicit forms: time pressure, "due in 10 minutes," "can you just fix it") as legitimate and respects it immediately. Trade-off: more pleasant to use, but requires good judgment about what counts as an implicit override, which is inherently fuzzier than a hard rule.

## Known open issue (unresolved, worth Claude Code's attention)

The `description` field triggers on *any* unsolved coding/debugging question. In practice this is most coding requests, including production work and pure delegation ("build me a REST API") that was never a learning moment. The body text has escape hatches (time pressure, pure code review), but there's no trigger-level boundary between "this is a learning context" and "this is get-it-done work" — the exceptions are doing more load-bearing work than the initial broad trigger. This is the single most important thing to eval and tighten. `references/few_shot_examples.md` has a "Learning intent vs. delegation" section with worked examples of the boundary, but the `description` field itself hasn't been rewritten to reflect it yet.

## Feature ideas under consideration (not yet built)

### `/btw` — auto-spawn a side chat for tangential sub-topics

**Idea:** when the user asks about a sub-topic that branches off the main conversation, spawn/route it into a *separate* chat so the tangent doesn't flood the main conversation's context window. The main thread stays focused on the primary task; the side exploration happens in its own space and can be summarized back if useful.

**Status: BUILT** (branch `adopt-kt`). Implemented as `SKILL.md` section 4 (always-loaded determination rule) + `references/btw_side_chat.md` (mechanism, failure modes, worked cases), with trigger evals in `evals/btw_trigger_evals.json`. The open questions below were resolved as follows:
- **Trigger:** both — the typed `/btw` **command** is honored unconditionally on user agency; everything else goes through a conservative three-gate test (Separable / Costly-inline / Distillable). *Revised in round 3:* prose markers ("btw", "quick tangent", "side question", "off-topic but") were originally on the honored-unconditionally path, which over-fired on 3 of the suite's own 16 trigger cases — "btw" is a filler word people use to soften a question, not a branch command, so it raises the separability prior and still gets the gates. See `evals/adversarial_findings.md` BTW-B1.
- **Mechanism:** documented as host-dependent (sub-agent/sub-task if available, else a delimited-and-summarized side thread); determination + inherit/fold-back protocol are identical either way.
- **Return-to-main handoff:** fold back 1–3 distilled lines (kt "transfer distilled state, not transcripts"), not the exploration log.
- **Recap interaction:** the fold-back line doubles as **the tangent's** recap (§3); don't fire a second recap *for the tangent*. *Revised in round 3:* the suppression was written unconditionally, so a main-thread wrap-up recap owed under §3 got swallowed by a tangent's fold-back — taking a side question cost the user the recap on what they actually learned (`BTW-B2`). Main-thread checkpoints are now explicitly unaffected.

Design borrowed from Raphael's `setup`/`kt` skill: the "neither isolate nor fork" principle drives both the branch decision and what context the side chat carries (durable core + relevance-routed slice). Validated: 16/16 ambiguous trigger cases, unanimous across 3 independent blind raters.

_Original status when first written: DID NOT EXIST — no context-management mechanic of any kind._

**Open questions if this gets built:**
- Trigger: explicit `/btw` command, inferred tangent detection, or both? (Inferred detection has the same over-firing risk as the main trigger.)
- Mechanism: Claude Code can spawn subagents / separate sessions, but a *skill* is just instructions — clarify what "spawn a separate chat" concretely maps to in the runtime (subagent? new session? a documented convention the user follows?).
- Return-to-main handoff: how (and whether) the side chat's conclusion gets folded back into the main thread.
- Interaction with the recap mechanic — a side-chat wrap-up is a natural recap checkpoint.

## Research: comparable skills already published

Searched public skill repos/marketplaces (`anthropics/skills`, various GitHub marketplaces, LobeHub, Skills Marketplace) for coding-tutor / Socratic-coach skills. Findings:

| Skill | Approach | Relevant takeaway |
|---|---|---|
| [socratic-dev-mentor-skill](https://github.com/alejoevilches/socratic-dev-mentor-skill) | Coding-specific Socratic mentor | Requires explicit trigger phrases ("socratic mode," "guide me") — the opposite of this skill's inferred-trigger design. Confirms phrase-based triggering is the common/"safe" default; going without one is the riskier, less-tested choice. |
| [socrates-skill](https://github.com/bevibing/socrates-skill) | General Socratic tutor, progressive question depth (clarifying → probing → connecting → counter → hypothetical) | Hard rule: never gives a direct answer, even if asked. No override mechanism. Useful contrast — shows the alternative design this skill explicitly rejected. |
| [AI-learning-skill](https://github.com/zaoshuidy/AI-learning-skill) | Active recall + spaced repetition + Socratic + scaffolding, cites the "2 Sigma Problem" research | Broader scope than coding; leans on named learning-science research as justification for its mechanics — a rigor pattern this skill currently lacks (see below). |
| [claude-tutor](https://github.com/JEFF7712/claude-tutor) | 10 distinct pedagogical "modes" (Socratic Drillmaster, Analogy Bridge, Meta-Learning Coach, etc.) | More elaborate mode taxonomy than this skill uses; this skill achieves similar behavior with fewer, more composable rules — worth confirming that's actually sufficient once eval'd, rather than assuming fewer rules = better. |
| [education-agent-skills](https://github.com/GarethManning/education-agent-skills) | 165 skills incl. "progressive hint ladder," "stuck & error diagnosis coach," each grounded in cited research, plus an `EXCLUSIONS.md` documenting rejected frameworks (learning styles, VAK, etc.) and why | Closest philosophical cousin to this skill's hint-ladder mechanic. **This is the rigor model to borrow from** — see Roadmap below. |
| [socratic-tutor (LobeHub)](https://lobehub.com/skills/pyroxin-opinionated-claude-skills-socratic-tutor) | Hint ladder adapted per problem type (debugging vs. concept-learning vs. design); resolves learning-vs-delegation ambiguity by directly asking the user which mode they want | Simpler, less presumptuous way to handle the exact open issue flagged above — worth considering as a fallback if inferring intent proves unreliable in evals. |

**Overall takeaway from the research:** this skill's two distinguishing design choices (phrase-independent trigger, scoped overrides) are genuinely uncommon among comparable published skills — most either require an explicit trigger or take a zero-override hard line. That's not necessarily wrong, but it means there's little prior art to lean on for validating these specific choices; they need to earn their keep through eval results, not analogy to what other skills do. The learning-vs-delegation ambiguity in particular has at least one existing alternative solution (LobeHub's "just ask the user") worth considering if inference proves unreliable.

## Roadmap / next steps

- [ ] **Priority: tighten the `description` field** to scope the trigger away from pure delegation/production work, per the open issue above. Eval-driven — see `evals/trigger_evals.json`.
- [ ] Build out `evals/trigger_evals.json` (should-trigger / should-not-trigger prompts) and `evals/behavior_evals.json` (scenario prompts + what good output looks like), and actually run them — not yet done as of this handoff.
- [ ] Ground the hint-ladder and recap-timing mechanics in cited learning-science research, following `education-agent-skills`' model (candidates to check: scaffolding / zone of proximal development, worked-example effect, retrieval practice / testing effect) — currently these are judgment calls from iteration, not cited research.
- [ ] Add an `EXCLUSIONS.md` documenting alternatives considered and rejected (hard "never answer" rule, explicit-trigger-phrase-only activation, ask-the-user-which-mode) and why — mirrors `education-agent-skills`' practice of being explicit about what was left out and why, not just what's in.
- [x] **Build the `/btw` side-chat-spawning feature** — DONE on branch `adopt-kt` (SKILL.md §4 + `references/btw_side_chat.md` + `evals/btw_trigger_evals.json`; open questions resolved, see "Feature ideas" above). Follow-ups: add `/btw` *behavior* evals (not just trigger) covering the inherit/fold-back protocol; pressure-test the inferred path on borderline cost/separability cases (B-12 is the contested one).

## File map

Current reality on disk (differs from the aspirational layout in earlier drafts — `evals/` and `summary.md` do **not** exist yet; the few-shot examples live in `references/`):

```
coding-learning-coach/
├── SKILL.md                     # core instructions, always loaded when triggered
├── README.md                    # public-facing description, install, status
├── CHANGELOG.md                 # change log
├── handoff.md                   # this file — continuation context from the claude.ai session
└── references/
    └── few_shot_examples.md     # judgment-call scenarios with reasoning, loaded on demand
```

Still to be created (per Roadmap): `evals/trigger_evals.json`, `evals/behavior_evals.json`, `EXCLUSIONS.md`.
