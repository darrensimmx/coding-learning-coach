# Worked routing examples

Use these examples when it is unclear whether a message belongs in the main
thread. The command examples assume the assistant actually receives the command.
If a host handles it natively, the host controls context and whether the answer
can return to the conversation.

## What to carry

For a separate thread, start with the main goal and the exact question. Include
only the decisions, files, or constraints needed for an accurate answer. For an
unrelated question, a generic goal is enough. Do not send a full transcript.

For example, while implementing pagination, a user asks why a Python default list
keeps accumulating items. The side thread needs the question and any relevant
function signature. It has no need for endpoint credentials, request logs, or
the database schema.

## How to return

“Python evaluates the default once, so calls share that list. Use `None` and
create a fresh list inside the function. No pagination changes needed.”

If no separate thread is available, use that short answer as a labeled inline
aside. If the main topic just reached a learning checkpoint, give its own recap
separately. If the answer changes a pending decision, name the effect before
continuing.

## Ambiguous judgment calls

Each shows the scenario, the call, and the reasoning that should generalize.

**Scenario A — prose marker on a real tangent.** Mid-way through building a pagination endpoint,
user: "btw, totally separate — why does Python even let you use a mutable default arg? bit me once."
**Call:** Branch (fire). **Reasoning:** The marker is prose, so it gets the gates — and passes all
three: genuinely separable concept question, costly enough to derail the endpoint work, distillable
(the gotcha folds back in a line). Note what's actually deciding it: the gates, not the "btw". The
marker only raised the prior.

**Scenario B — "btw" but actually the critical path.** Building auth, user: "btw quick thing — which
password hash should we use here, bcrypt or argon2?"
**Call:** Do **not** branch; answer inline. **Reasoning:** Despite the "btw", the main task's next
step (writing the hashing code) *depends* on this answer — it fails the Separable test. Branching it
would either isolate the side chat from the auth context or force a fork of it back. **"btw" is a
filler word, not a command**, and it routinely opens the most critical-path question in the
conversation, exactly as here. Contrast Scenario I, where the *typed* `/btw` command on this same
question does branch — that's the whole command-vs-prose distinction in one pair.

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
contained, distillable. The side chat needs almost none of the main context (main goal is nearly
empty here), which is the clearest possible branch signal.

**Scenario F — looks like a tangent, is actually depth.** Working through an async bug, user: "wait,
so does that mean the executor holds the state machine across the await?" then "and is that why a
lock guard across await deadlocks?"
**Call:** Do **not** branch. **Reasoning:** Fails Separable — each question builds on the last and on
the main bug; this is depth-seeking on the *same* thread, not a tangent. Branching would sever the
reasoning chain the user is actively climbing.

**Scenario G — no explicit marker, real tangent, moderate cost.** Mid feature work, user: "this is
making me curious how git actually stores blobs internally — is it really the whole file each time?"
**Call:** Branch (fire), inferred. **Reasoning:** Separable (nothing in the feature depends on it),
costly enough (a real explanation would eat the thread), distillable (folds back as "git dedupes via
content-addressed objects — didn't affect our work"). No explicit marker, but all three lean yes.
Note the honest edge: this is the case most likely to be contested, so the fold-back must make clear
it didn't change the main task.

**Scenario H — `/btw` command on a cheap lookup.** Setting up CI, user: "/btw remind me — how does
semver decide major vs minor again?"
**Call:** Branch (fire). **Reasoning:** By the Costly gate alone this would stay inline — it's a
two-line answer. But the user typed the **command**, and the command path isn't gated. This is the
one place a marker overrides the gates, and the distinction is exactly the one Scenario C turns on:
`/btw` is an instruction, "btw" is a filler word. Contrast C's "btw what's the npm flag…", which is
the same cheapness on the prose path and therefore stays inline.

**Scenario I — `/btw` command on something coupled to main.** Building auth, user: "/btw which
password hash should we use here, bcrypt or argon2?"
**Call:** Branch (fire), but carry the coupling. **Reasoning:** The Separable gate would veto this on
the prose path — it's Scenario B's exact question — but the command path is honored regardless. What
changes is *what the side chat inherits*: since the main task's next step depends on the answer,
carry the coupled context (the auth work in progress, the language/framework, any existing hashing
choices) into the side chat, and say so in one line, so the branch isn't starved of what it needs.
Then fold back promptly, because main is blocked on it. Never silently decline a typed command;
branch it and manage the coupling.
