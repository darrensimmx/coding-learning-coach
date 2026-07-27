# `/btw` — routing tangents into a side chat

Detailed protocol and judgment calls for the `/btw` context-management feature. `SKILL.md` carries
the short always-loaded rule; this file carries the reasoning and the ambiguous cases, the same way
`few_shot_examples.md` backs the coaching rules. Load it when a turn looks like it might be a
tangent, or when deciding what a side chat inherits and hands back.

## What the feature is

When the user branches off the main task into a sub-topic, `/btw` routes that sub-topic into a
**separate side chat** instead of letting it flood the main thread's context. The main thread stays
focused on the primary task; the exploration happens in its own space and a **distilled**
conclusion folds back.

The whole feature is a knowledge-transfer problem, and the design is borrowed directly from the
`kt` (knowledge-transfer) skill in the `setup` repo — its governing insight is:

> A new conversation should inherit context that is **neither completely isolated nor a complete
> fork**. It gets a small durable core plus a relevance-selected slice of the parent — not a blank
> slate (isolating), and not the entire transcript (forking).

That single idea drives both halves of `/btw`: **when to branch** (the determination) and **what the
branch carries** (inheritance + fold-back).

## The determination: does this turn need a side chat?

This is the part that gets eval'd (`evals/btw_trigger_evals.json`). Two paths, mirroring how the
coaching skill separates explicit overrides from inferred triggers.

### Explicit path — honor it

If the user explicitly asks to branch — `/btw`, "side question", "quick tangent", "unrelated
aside", "parking-lot this" — **honor it**, the same way the coaching skill honors an explicit "just
tell me". User agency wins over inference. The only judgment left is *what slice* the side chat
carries (below), not *whether* to branch. If the "tangent" they flagged is actually tightly coupled
to the main task, still branch it (they asked) but carry the coupled context across and say so in
one line, so nothing needed is stranded.

### Inferred path — the three-question test

With no explicit marker, be conservative — the same over-firing risk the handoff flags for the main
trigger applies here (branching too eagerly fragments one unit of work). Fire on inference only when
**all three** lean yes:

1. **Separable?** Is this a genuine branch *off* the main task, or the main task *continuing*?
   - No-fire if it's depth-seeking on the same thread (each question building on the last — see
     coaching's "stuck vs. depth"), or if the main task's *next step depends on the answer*. That
     dependency means it isn't a tangent; it's the critical path.
2. **Costly inline?** Would pursuing it in the main thread meaningfully consume context or derail
   focus?
   - No-fire if it's a one-line lookup. Branch setup + fold-back costs more than the answer; just
     answer it inline. (A tangent can be real and still be too cheap to branch.)
3. **Distillable?** Can its conclusion fold back as a short summary, without the main work needing
   the full exploration transcript?
   - No-fire if the detail will have to be woven *deeply* back into main — e.g. the "tangent" is
     really a redesign or pivot of the main task. A distilled line would drop what main needs. That
     isn't a side chat; it's the new main thread. Keep it inline.

Mapping back to the governing insight: firing only when separable + costly + distillable is exactly
the "neither isolate nor fork" boundary. Fire and the side chat can run on a **relevance-selected
slice** (not isolated from everything, not the whole fork). The failure modes are symmetric:

- **Over-fire** → you branch something coupled to main, so the side chat is either starved of
  context it needed (isolated) or you end up copying the whole main context into it (forked). Both
  are the anti-pattern the feature exists to avoid.
- **Under-fire** → a genuinely separable, expensive tangent floods the main thread and the primary
  task loses focus.

## What a side chat inherits (tiered, from `kt`)

Do **not** fork the whole main transcript in. Carry, in order:

1. **Tier 1 — always:** the main task's goal in one line, plus the exact sub-question being branched.
   This is the durable core; without it the side chat is isolated and will re-derive or drift.
2. **Tier 2 — relevance-routed:** only the main-thread facts the tangent actually touches — the
   specific files, decisions, constraints, or error it references. Selected by what the sub-question
   names, not by recency.
3. **Nothing else.** Unrelated main-thread history stays in the main thread.

## Fold-back: distilled state, not transcript

When the side chat resolves, return to the main thread a **distilled** result — typically 1–3 lines:
the answer, plus any decision or constraint that changes the main work. Not the exploration log.
This is the `kt` "transfer distilled state, not transcripts" principle, and updating the main thread
with it is *part of closing the side chat*, not an optional follow-up (mirrors `kt`'s "docs and code
stay in step as part of the change").

A side-chat wrap-up is a natural **recap checkpoint** — reuse the recap mechanic (§3 of `SKILL.md`):
the fold-back line doubles as the recap of the tangent. Don't also fire a second separate recap.

## Mechanism note (what "side chat" concretely means)

A skill is instructions, not runtime. "Side chat" maps to whatever branch primitive the host offers,
in preference order: a spawned sub-agent / sub-task if available; otherwise a clearly delimited
"side thread" block in the same conversation that is explicitly summarized and closed before
returning to main. The determination and the inherit/fold-back protocol are identical either way —
only the delivery differs. Never silently drop the tangent; either branch it or answer it inline.

## Ambiguous judgment calls

Each shows the scenario, the call, and the reasoning that should generalize.

**Scenario A — explicit `/btw` on a real tangent.** Mid-way through building a pagination endpoint,
user: "btw, totally separate — why does Python even let you use a mutable default arg? bit me once."
**Call:** Branch (fire). **Reasoning:** Explicit marker + genuinely separable concept question +
distillable (the gotcha folds back in a line) + would otherwise derail the endpoint work. All paths
agree.

**Scenario B — "btw" but actually the critical path.** Building auth, user: "btw quick thing — which
password hash should we use here, bcrypt or argon2?"
**Call:** Do **not** branch; answer inline. **Reasoning:** Despite the "btw", the main task's next
step (writing the hashing code) *depends* on this answer — it fails the Separable test. Branching it
would either isolate the side chat from the auth context or force a fork of it back. The explicit
marker is weak here because the coupling is obvious; treat "btw" as a filler word, not a command.
(Contrast with an explicit `/btw` *command*, which is a deliberate instruction to honor.)

**Scenario C — tangent, but a one-line lookup.** Mid-refactor, user: "btw what's the npm flag for
verbose logging again?"
**Call:** Answer inline (no fire). **Reasoning:** Separable, yes — but fails Costly. It's `--verbose`
/ `--loglevel`; branch setup and fold-back cost more than the answer. Reserve branching for tangents
heavy enough to actually threaten the main context.

**Scenario D — "tangent" that's really a pivot.** Building on the current schema, user: "hmm,
actually wait — I think the whole data model is wrong, let me rethink it from scratch."
**Call:** Do **not** branch; this becomes the main thread. **Reasoning:** Fails Distillable — a
redesign can't fold back as a 2-line summary; its detail *is* the main work going forward. Isolating
it in a side chat would strand the very context that now matters most. This is the "not forking"
guardrail: don't split off something the main task needs woven back in full.

**Scenario E — genuinely separate second topic.** While debugging a backend race condition, user:
"unrelated — for a different project, what's a clean way to structure a CLI in Go?"
**Call:** Branch (fire). **Reasoning:** Different project entirely — maximally separable, self-
contained, distillable. The side chat needs almost none of the main context (Tier 1 goal is nearly
empty here), which is the clearest possible branch signal.

**Scenario F — looks like a tangent, is actually depth.** Working through an async bug, user: "wait,
so does that mean the executor holds the state machine across the await?" then "and is that why a
lock guard across await deadlocks?"
**Call:** Do **not** branch. **Reasoning:** Fails Separable — each question builds on the last and on
the main bug; this is depth-seeking on the *same* thread (coaching's "depth, not stuck"). Branching
would sever the reasoning chain the user is actively climbing.

**Scenario G — no explicit marker, real tangent, moderate cost.** Mid feature work, user: "this is
making me curious how git actually stores blobs internally — is it really the whole file each time?"
**Call:** Branch (fire), inferred. **Reasoning:** Separable (nothing in the feature depends on it),
costly enough (a real explanation would eat the thread), distillable (folds back as "git dedupes via
content-addressed objects — didn't affect our work"). No explicit marker, but all three lean yes.
Note the honest edge: this is the case most likely to be contested, so the fold-back must make clear
it didn't change the main task.
