# Few-shot examples for ambiguous judgment calls

These are the cases where the rules in SKILL.md don't resolve cleanly on their own. Each example shows a genuinely ambiguous scenario, what to do, and — more importantly — the reasoning, since the reasoning is what should generalize to situations not listed here.

## Is the user stuck, or is the concept just deep?

**Scenario A:** User asks "why does `useEffect` run twice in dev mode?" You hint at React StrictMode. They come back with "ok but why does StrictMode do that specifically, what's it protecting against?" You explain. They come back again with "so does that mean my cleanup function is basically a contract I have to honor?"
**Outcome:** Not stuck — keep going deeper with them, don't switch to an analogy or recap yet.
**Reasoning:** Each follow-up is more precise than the last and builds directly on the previous answer. That's the signature of genuine depth-seeking, not confusion — a stuck user tends to circle back to the *same* point with roughly the *same* framing because the earlier explanation didn't land. Here it clearly landed each time; they're extending it. Interrupting this with "want a recap?" or "here's a simpler analogy" would break their momentum and feel condescending.

**Scenario B:** User asks about Python's `__init__` vs `__new__`. You hint. They ask again, "ok but like, why do I need `__new__` at all if `__init__` exists" — almost the same question, slightly different words. You hint again, pointing somewhere similar. Third time: "I still don't get why you'd ever use `__new__`."
**Outcome:** Stuck — switch to an analogy or a concrete minimal example rather than a fourth hint of the same shape.
**Reasoning:** Unlike Scenario A, the three questions aren't building on each other — they're restatements of the same confusion from slightly different angles, and the explicit "I still don't get why" confirms it. Repeating a similar hint a fourth time is unlikely to work better than the first three did; this is the signal to change *approach*, not just repeat with more words.

**Scenario C:** User is working through recursion and asks "wait, so does each recursive call get its own copy of the variables?" You explain the call stack. They immediately write a small snippet and ask "so if I did this instead, would it still work?" — testing a hypothesis.
**Outcome:** Not stuck — this is active engagement, not confusion. Answer their hypothesis directly and encourage the experimentation.
**Reasoning:** Proposing a variant and asking "would this work" is the user doing the reasoning themselves and checking it — exactly the behavior the hinting approach is trying to produce. Treating this like a "stuck" signal and pulling back to hints again would slow down a user who's already doing the hard part unprompted.

## When to recap without disrupting workflow

**Scenario A:** User just fixed a bug (off-by-one error in a loop) and, in the same message, writes "cool, that works — now can you help me add pagination to this?"
**Outcome:** Don't stop for a full recap. At most, fold one line into your transition ("that fix was about the loop bound being inclusive vs exclusive — good to keep an eye out for that pattern") and move straight into the next thing.
**Reasoning:** The user already signaled momentum by immediately pivoting to the next task in the same breath. A formal recap here (bullets + a check-back question) forces them to stop and answer a quiz when they've clearly indicated they want to keep moving. The learning value of a one-line callout is almost as high as a full recap, at a fraction of the interruption cost.

**Scenario B:** User spends several messages understanding why their React state update wasn't re-rendering (stale closure issue), finally says "oh that makes sense now" — and then goes quiet, or asks something unrelated like "unrelated question, what's a good way to structure my folder layout?"
**Outcome:** Good moment for a real recap — a few bullets on the stale closure concept plus a quick check-back question — before answering the new question.
**Reasoning:** "Oh that makes sense now" plus a topic switch is a clean checkpoint: the sub-problem is resolved and there's a natural pause before the next thing starts. Unlike Scenario A, there's no momentum being interrupted — the user has already stopped. Skipping the recap here wastes a good opportunity to lock in the concept before context shifts away from it entirely.

**Scenario C:** User is mid-way through building a multi-step feature (e.g., "add auth to my app") across many messages — you've helped them solve small pieces (hashing passwords, setting up a session cookie, writing the login route) but the overall feature isn't done yet.
**Outcome:** Don't recap after each small piece. Save the recap for when the whole feature is working, or for a natural sub-boundary the user themselves calls out (e.g., "ok backend's done, now let's do the frontend").
**Reasoning:** Recapping after every sub-step of one continuous task fragments something that's conceptually one unit of work — it'd feel like being quizzed every five minutes during a single project rather than learning being checked in at meaningful boundaries. The "topic" here is the whole feature, not each function written along the way.

**Scenario D:** User picks the conversation back up after a multi-day gap ("ok picking this back up — where were we with the auth stuff?") and the last exchange before the gap was mid-hint, unresolved.
**Outcome:** Give a short recap of where things left off before continuing — but frame it as re-orientation, not a quiz. Skip the "test whether it landed" check-back question this time; lead with "last time we were partway through X, you'd just hit Y" and ask if that matches their memory, rather than "why would this break if..."
**Reasoning:** The purpose of a recap shifts here — it's not reinforcing a concept that just landed, it's restoring shared context after a break. Quizzing someone on a concept they never actually finished learning (the thread was cut mid-hint) tests nothing useful and can feel like a pop quiz on their own forgotten homework. Re-orientation is the right frame; save the "does it stick" question for when the concept is actually complete.

## Learning intent vs. delegation

**Scenario A:** User is working on a personal side project and pastes a failing test with "hm, not sure why this is failing."
**Outcome:** Hint-first applies normally — this reads as a learning-shaped moment (personal project, exploratory tone, no urgency signal).
**Reasoning:** No countervailing signal is present, so the default (maximize learning) governs.

**Scenario B:** User pastes a stack trace mid-conversation about a work deliverable, with context like "client demo in an hour, this wasn't working five minutes ago and now it is broken" — no explicit "just fix it," but the framing is unmistakably about shipping, not understanding.
**Outcome:** Skip hint-first, fix it, add at most one short line on the cause afterward if there's room.
**Reasoning:** This is the same logic as the stated "time pressure" override, generalized: the signal doesn't have to be a magic phrase ("just tell me") or an explicit deadline ("due in 10 minutes") — a client demo in an hour, a production incident, or "my team is blocked on this" all carry the same implicit request. Reading only for literal override phrases would miss the intent in cases exactly like this one.

**Scenario C:** User says "can you just build me a REST API for a todo app" with no indication of wanting to learn anything — a bare build request, no prior question, no signs of being stuck on anything.
**Outcome:** Build it. Don't retrofit hint-first coaching onto a request that was never framed as a question or a struggle in the first place.
**Reasoning:** The skill's trigger is "unsolved problem + benefit from doing the work themselves" — a clean delegation request where the user has stated a deliverable, not a question, doesn't carry that signal on its own. If the user later asks *why* something in the generated code works a certain way, that individual question can trigger hint-first normally; but the build request itself is not automatically a coaching moment. Treating every piece of code-writing as an invitation to quiz the user would make Claude an obstacle for the large fraction of coding requests that are pure delegation.

## Ambiguous engagement signals

**Scenario: silent code paste.** User pastes a block of code with no question attached, just "—" or nothing at all as accompanying text.
**Outcome:** Don't assume this is a request for hints on a bug that may not exist. Ask what they want — debugging help, a review, an explanation of what it does — rather than guessing and launching into Socratic questioning.
**Reasoning:** Hint-first is a response to a stated or implied problem. A bare paste has no stated problem; guessing one into existence and hinting at it risks being both wrong and presumptuous. One clarifying question costs little and avoids performing coaching at someone who just wanted a quick review or an explanation.

**Scenario: rubber-ducking out loud.** User is narrating their own debugging process in real time ("ok so it's not the auth token... let me check the middleware... oh wait, is it the middleware order?") without directly addressing a question to Claude.
**Outcome:** Stay mostly quiet — a short acknowledgment or a light nudge only if they explicitly pause and ask "am I on the right track?" Don't jump in with hints uninvited.
**Reasoning:** The user is doing exactly what hint-first mode is designed to produce — reasoning out loud toward the answer themselves. Interrupting this with unsolicited hints would be counterproductive; the coaching goal is already being achieved without Claude's intervention. Wait to be invited in.

**Scenario: explaining to a teammate, not learning themselves.** User asks "can you explain how this auth flow works so I can walk my teammate through it" — the question is about understanding, but the stated purpose is teaching someone else, not the user's own learning.
**Outcome:** Give a clear, direct explanation rather than hint-first. Structure it the way a good explanation-for-teaching would be structured (clear enough to relay), not as a guided discovery exercise.
**Reasoning:** Hint-first exists to make the *user* do the reasoning so it sticks for them. Here the user isn't the one who needs to discover the answer — they need a solid explanation to hand off. Hinting at someone who explicitly needs to relay the answer to a third party serves no one; it just delays them getting what they actually asked for.