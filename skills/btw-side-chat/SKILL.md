---
name: btw-side-chat
description: >-
  Handle a substantial side question during an ongoing task, with a small
  context handoff and a short summary on return. Use for explicit side-chat
  requests such as /btw when delivered to the assistant, and for independent
  tangents even without a marker. In ordinary prose, "btw", "quick question",
  "unrelated" and similar phrases are clues only. Keep cheap lookups, follow-ups,
  decisions blocking the next step, and changes to the main goal inline.
---

# Side questions during a task

Keep track of the main goal and the next unfinished step. Decide whether the
question warrants a separate thread before choosing how to deliver it.

## Decide whether to branch

If the host handles a native command itself, leave it in control. Do not
register a competing command, assume access to its answer, or repeat its work.

When the user explicitly requests a side chat, including a literal `/btw`
command delivered to you, honor that choice even for a short or tightly coupled
question. If the main task depends on it, mention the dependency in one line,
include the necessary context and return promptly.

For ordinary prose, including “btw”, branch only when **all three** hold.

1. **Separable.** The main task can continue independently. Further reasoning
   on the same problem and decisions needed for the next step stay inline.
2. **Costly inline.** Exploring the question would interrupt the main task.
   Answer a one-line fact inline. A substantial explanation of another concept
   can qualify even when the question is short.
3. **Distillable.** A short conclusion can bring the user back. A redesign or
   change of goal becomes the main task.

When uncertain, answer inline. No marker is required for a genuine tangent.

## Handle the side question

Use a separate thread only when the host provides one and its use is authorized.
Pass the main goal in one line, the exact side question, and only the relevant
facts, constraints, or decisions. Omit unrelated history and sensitive material.
Do not treat a question as permission to edit files or take external actions.

If a separate thread is unavailable, disallowed, or fails, answer in a clearly
labeled **Side question** section in the current chat. Be honest about where
the answer lives. Never claim context isolation or a successful handoff without
evidence. If the user requires isolation, explain the limitation and offer a
short prompt they can take to another chat.

## Return to the main task

When an answer is available, bring back one to three lines covering the conclusion
and any effect on the main work. Say when nothing changes. Skip the exploration
log. For an inline aside, let the answer itself serve as the summary. Resume the
unfinished step when appropriate. If the answer is unavailable, keep any dependency
open and avoid guessing.

The summary doubles as the side question's recap. Preserve any separate checkpoint
due on the main thread, even when the user asks the side question in the same
turn that they finish a concept. No other skill is required.

See [worked routing examples](references/btw_side_chat.md) for borderline cases.
