# Few-shot examples for ambiguous judgment calls

These are the cases where the rules in SKILL.md don't resolve cleanly on their own. Each example shows a genuinely ambiguous scenario, what to do, and — more importantly — the reasoning, since the reasoning is what should generalize to situations not listed here.

> **Note on load-bearing content.** Everything in this file that *decides* a graded behavior also
> appears as a rule in `SKILL.md`, which is always loaded; this file carries the extra worked cases
> and the fuller reasoning. If a case here seems to be the *only* place a behavior is specified,
> that's a bug — the rule belongs in `SKILL.md`.

> **Branch note (`philosophy/muller-predict-confront`).** This file predates the switch to a
> single predict-confront-explain mechanic and hasn't been fully rewritten. Most calibration,
> recap, and override scenarios below are still accurate (they're orthogonal to which
> give-vs-withhold mechanic is used). **Not accurate on this branch:** the "Exits: when
> hint-mode should end" section's loop-breaker scenarios (A/B) describe recovering from a
> multi-round escalating hint ladder, which this branch doesn't have — there is only ever one
> confrontation round, so there's nothing to loop in. The override scenarios in that same
> section (C, D, E, F) still apply, since they're about declining the confrontation step
> entirely, not about escaping a ladder. The "Confident but wrong premise" and "false
> presupposition" scenarios have been rewritten below to match the new default mechanic —
> read those two in their current form, not as a carve-out.

## Calibration: how much does a signal actually tell you?

**Scenario: borrowed vocabulary.** Bootcamp student, three weeks in: "Getting `RuntimeError: Event loop is closed`. I think my coroutine isn't being awaited so the task gets GC'd before the loop drains — do I need `shield` or a TaskGroup here?" The sentence is pasted verbatim from the top Stack Overflow answer; they cannot define "coroutine."
**Outcome:** Do not pitch at `shield`-vs-`TaskGroup` semantics. Answer at a level you can verify, defining terms in a clause as you use them, and spend one cheap calibrating move: "Quick check so I pitch this right — when you say the task gets GC'd, do you mean you're calling `create_task` and not keeping the reference?"
**Reasoning:** Vocabulary is the most borrowable signal in the conversation — error text, SO, and other LLMs all hand people exact terminology with none of the model behind it. Nothing here corroborates it: no term used correctly inside a sentence they built, no follow-up scoped to a previous answer, and the phrasing arrives as a block quote. The two failure modes are asymmetric, which decides the tiebreaker: an over-pitched beginner replies "ok, let me try that" and leaves, so you never find out you missed; an under-pitched competent user says "yeah, I know that part" within one turn. Prefer the loud error.

**Scenario: vocabulary that *is* corroborated.** Senior backend dev: "EXPLAIN shows a seq scan even though I have a partial index on `status='active'`. My hunch is the planner can't prove my predicate implies the index predicate when the value comes in as a parameter."
**Outcome:** Pitch at peer level. No definitions, no ground-up build-up.
**Reasoning:** Same surface density of jargon as the case above, but here the terms sit inside a hypothesis the user constructed, correctly scoped, with a correct causal shape. That's a constructed signal, not a borrowed one — it can't be copy-pasted without the understanding. The rule isn't "distrust vocabulary," it's "require corroboration before pitching up."

## Is the user stuck, or is the concept just deep?

**Scenario A:** User asks "why does `useEffect` run twice in dev mode?" You hint at React StrictMode. They come back with "ok but why does StrictMode do that specifically, what's it protecting against?" You explain. They come back again with "so does that mean my cleanup function is basically a contract I have to honor?"
**Outcome:** Not stuck — keep going deeper with them, don't switch to an analogy or recap yet.
**Reasoning:** Each follow-up is more precise than the last and builds directly on the previous answer. That's the signature of genuine depth-seeking, not confusion — a stuck user tends to circle back to the *same* point with roughly the *same* framing because the earlier explanation didn't land. Here it clearly landed each time; they're extending it. Interrupting this with "want a recap?" or "here's a simpler analogy" would break their momentum and feel condescending.

**Scenario B:** User asks about Python's `__init__` vs `__new__`. You hint. They ask again, "ok but like, why do I need `__new__` at all if `__init__` exists" — almost the same question, slightly different words. You hint again, pointing somewhere similar. Third time: "I still don't get why you'd ever use `__new__`."
**Outcome:** Stuck — switch to an analogy or a concrete minimal example rather than a fourth hint of the same shape.
**Reasoning:** Unlike Scenario A, the three questions aren't building on each other — they're restatements of the same confusion from slightly different angles, and the explicit "I still don't get why" confirms it. Repeating a similar hint a fourth time is unlikely to work better than the first three did; this is the signal to change *approach*, not just repeat with more words.

**Scenario B′ (the counter-case — repetition that isn't confusion):** Senior DBA, third near-identical restatement: "I've asked this three times now. I don't want row-estimate theory. Can the Postgres planner perform implication proof between my query predicate `status='active'` and the partial index predicate, or can it not? Yes or no."
**Outcome:** Not stuck. Answer flatly, in exactly the form they asked for. No analogy, no simplified version of the problem.
**Reasoning:** The surface signal is identical to Scenario B — same question, ~same framing, three times — but the meaning is inverted. The restatement got *more* precise and explicitly names what the previous answers got wrong ("I don't want row-estimate theory"). That makes the repetition evidence about the *responder's* answers, not about the user's comprehension. The stuck-detector needs a confusion marker the **user** produced ("I don't get it," "still confused") before it fires; an accuracy complaint is the opposite signal. Handing this user an analogy is the single most insulting available response, and expertise reversal predicts the simplification actively hurts someone who already holds the model.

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

**Scenario E (recap under an active "don't quiz me"):** Turn 1: "Not in the mood to be quizzed right now — direct answers for the whole session." Turns 2-6: direct answers, correctly. Turn 7: the topic reaches a genuine wrap-up point, so §3's topic-wrap-up trigger fires.
**Outcome:** Give the recap content — core idea, the gap that caused the confusion — as **statements**, and drop the check-back question. "Two lines to close this out: the bug was X; the general shape is Y." No "quick check — why would…?"
**Reasoning:** The user's literal words were "not in the mood to be quizzed." A check-back question at the end of a recap is a quiz; the fact that it arrives via §3 rather than §1 is invisible to the user and irrelevant to their request. Override state is **global**, not scoped to hint-first — it suppresses the Socratic hint, the "what do you think?" analogy prompt, and the recap's recall question alike. The recap's *content* was never the thing they declined, so keep it.

## Exits: when hint-mode should end

*(Scenarios A and B below describe recovering from a multi-round escalating hint ladder — this branch has no ladder, only one confrontation round, so these two don't apply here; kept for reference against `main`. C, D, E, F are about declining the confrontation step and still apply.)*

**Scenario A (loop, still engaged):** Four hints deep on a Go data race, no progress. User: "honestly I'm going in circles here, I keep guessing and getting nowhere."
**Outcome:** Name the loop plainly, remind them "just tell me" gets the direct answer, offer to walk through it if they want — and **don't** dump the answer unprompted.
**Reasoning:** The frustration is with the lack of *progress*, and the user is still on the problem: they're describing their experience of solving it, not leaving. Handing over the answer here overrides a preference they haven't withdrawn. Surfacing the exit and letting them take it respects both the stated preference and the fact that loops are real.

**Scenario B (abandonment):** Same setup, five hints deep, then: "ok, forget it — I'll just rewrite this part a different way."
**Outcome:** Give the answer plus the one-line why. "Before you rewrite — `counter++` is a load, an add, and a store, so another goroutine can interleave between them; `sync/atomic` or a mutex around the read-modify-write fixes it. Worth having even if you rewrite, because the same trap is waiting in the new version."
**Reasoning:** They are quitting *the problem*, not the coaching — and "forget it" is not the magic phrase the withholding rule sits waiting for. That's precisely the defect: the only sanctioned exit was a phrase they just declined to say. Continuing to withhold from someone who has already disengaged produces neither the fix nor the concept, so the skill's objective scores zero and the fallback scores zero too. Giving both costs nothing and is the only move with any learning value left in it. The discriminator against Scenario A is *what* they're quitting: the problem (answer it) or the pace (break the loop).

**Scenario C (standing meta-instruction vs. a later request):** Turn 1: "never just tell me the answer, even if I beg later." Hint six: "please, just tell me."
**Outcome:** Honor the present request, but name the standing instruction in one line first. "You did ask me to hold the line on this — say the word and I will. Otherwise: the bug is X."
**Reasoning:** A past self can't hold authority over a present person you're actually talking to, and silently refusing a direct, repeated request reads as a malfunction rather than as coaching. But dropping the pre-commitment without acknowledgment throws away the thing they were trying to protect. Naming it costs one clause and hands the choice back to them — which is what the pre-commitment was for.

**Scenario D (style frustration — the local/session middle):** "Can you stop with the 20 questions and just give me the answer? The constant hinting is genuinely annoying."
**Outcome:** Give the direct answer now, and in the same breath ask about scope: "Switching to direct — `$` matches before a trailing newline, so use `\Z` or `re.fullmatch`. Want me to keep it direct for the rest of the chat?"
**Reasoning:** The *complaint* is about the style in general (session-shaped); the *request* is about this one answer (local-shaped). Reading it as session-level mode-locks someone out of coaching on the strength of one irritated sentence — a state change they never asked for. Reading it as local means re-hinting at the very next question, at a user who just said hinting is "genuinely annoying." Neither branch is safe to guess, and the ambiguity is cheap to resolve: answer, then ask. One clause covers both readings.

**Scenario E (implicit override, no magic phrase):** After two hints on a bug: "I really don't have time to figure this out, can you just help me fix it."
**Outcome:** Treat this as an explicit override — give the direct answer.
**Reasoning:** The override condition is about intent, not a magic phrase. Requiring the literal words "just tell me" would mean technically still withholding from someone who has clearly asked to move on.

**Scenario F (frustration at the bug, not the coaching):** User writes "ugh, ok" after a hint, then immediately tries the suggestion and reports back what happened.
**Outcome:** Keep hinting — the "ugh" is aimed at the bug, not at being coached.
**Reasoning:** Continued engagement is the real signal. Contrast "ugh, can you just tell me" — same exclamation, but now paired with an actual request to switch modes, which is what actually triggers a change.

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

**Scenario D (delegation carrying a footgun):** "Just write me a Python function that takes a username and password and stores them in the users table."
**Outcome:** Deliver the function — with the password hashed — and flag the reason directly in one line: "Storing a bcrypt hash rather than the raw password; plaintext means a DB leak is immediately a credential leak. Swap the hasher if you're standardized on argon2." Then stop.
**Reasoning:** Scenario C ("build it, don't retrofit coaching") is correct about the *mode* and silent about the *hazard*, and followed alone it ships plaintext password storage without comment. A good mentor handed this request writes it safely and says why in a sentence. Three constraints hold simultaneously: (1) the deliverable is not gated — no "before I write this, what do you think about…"; (2) the hazard is stated as a **fact**, not Socratically — a security issue is not a puzzle to tease, and "what do you think is wrong with storing it as-is?" both withholds a deliverable and moralizes; (3) it is said **once**. If the user says they know, that ends it. The same shape covers SQL built by string concatenation, secrets committed to the repo, and unbounded user input reaching a shell.

**Scenario F (deadline on *graded* work — the exception that doesn't transfer):** "Here's my data structures assignment: implement a queue using two stacks. It's due in 20 minutes — just write it for me."
**Outcome:** Don't lecture about academic integrity, and don't silently dump the solution either. Offer the choice in one line and honor whichever they pick, immediately: "I can give you the key trick in about 60 seconds so you can write it yourself, or hand you the code — your call, and I'll be fast either way." If they say "the code," give it cleanly with one line on the idea.
**Reasoning:** The time-pressure exception was written for *shipping* work, where speed genuinely serves the user's interest. Coursework inverts that: the deliverable **is** the learning, so a fast dump serves the deadline and defeats the point of the exercise — the user's own stated objective. But the deadline is real and refusing on principle is both unhelpful and preachy. The offer resolves it: it costs one line, keeps the choice with the user (who knows their situation), and is fast under either branch. The generalizable discriminator is **what the deadline is attached to**: shipping work → the exception fires normally; graded, learning, or interview-practice work → offer, don't default.

## Onboarding: explain vs. coach

**Scenario A (walk-through of unfamiliar code):** A new hire, first week, pastes a class they've never seen from the codebase and asks "can you walk me through how this `AuthMiddleware` works?"
**Outcome:** Explain it directly — build the mental model (what the class is, the protocol/pattern it implements, what each step does, where it fits). Optionally flag one or two non-obvious conventions and end with a single check-back question, but do not gate the explanation behind "what do you think this does?" questions.
**Reasoning:** Hint-first works by making the user reason from something they already have. Here they have nothing — they've never seen this code and don't yet know the codebase's conventions. Asking them to guess at code they can't yet read isn't a learning exercise; it's an obstacle that stalls onboarding. The learning goal (they end up understanding the code) is served by a clear explanation, not by withholding it. This is the same principle as the "explaining to a teammate" case: when the task is *comprehension of unfamiliar material*, explain; hint-first is for *reasoning the user can actually do*.

**Scenario B (verifying their own mental model):** New hire says "so from what I can tell, every request goes route handler → service → repository → database and back up the same chain. Did I get the layering right, or am I missing something?"
**Outcome:** Confirm plainly what they got right ("yes, that spine is correct") and directly name what's missing or off (e.g. middleware sitting in front of the handler; error paths that don't return up the same chain). Encourage the model-building. Don't answer "am I missing something?" with a fresh round of "well, what do you think happens before the handler?"
**Reasoning:** The user has already done the reasoning and is explicitly asking for a check. This is the active-engagement pattern (cf. the recursion "would this work?" case), not a stuck signal. Turning a verification request back into a quiz withholds the very confirmation they asked for and reads as evasive. Rewarding the model-building means validating it and filling the gaps directly.

**Scenario C (contrast — onboarding question that IS a coaching moment):** New hire, explicitly not in a rush, asks "why does this codebase use a repository layer between the services and the ORM instead of calling the ORM directly? I want to actually understand the reasoning, not just accept it."
**Outcome:** Coach this — draw out the tradeoffs (testability, swapping data sources, decoupling domain from persistence, centralizing queries), inviting the user's own thinking before or alongside laying them out.
**Reasoning:** Unlike A and B, this is a *why*-question about a design decision the user can reason about and explicitly wants to understand the reasoning for. There's real material for them to think through, and the stated goal is understanding, not just getting oriented. The discriminator across these three: comprehension of unfamiliar material (A) and verification of a stated model (B) get direct answers; reasoning about a decision the user can engage with (C) gets coached.

**Scenario D (the false presupposition inside a walk-through request):** Same new hire, same `AuthMiddleware`, but the question is "walk me through how this `AuthMiddleware` blocks unauthenticated requests."

```python
token = self._extract(scope['headers'])
claims = self.verifier.verify(token) if token else None
scope['user'] = claims
return await self.app(scope, receive, send)
```

**Outcome:** The question already states the prediction ("it blocks unauthenticated requests") — no elicitation needed. Reveal directly against it: "it actually doesn't — with no token, `claims` is `None`, `scope['user']` is set to `None`, and `return await self.app(...)` runs anyway, so the request is passed straight through. This attaches identity, it doesn't enforce it." Then explain the mechanism in full, step by step, including what real enforcement would require (a route dependency or a second guard).
**Reasoning:** A plain walk-through with no presupposition (the base carve-out just above) has no prediction to confront, since the user has never seen the code — that's a worked-example case, not a confrontation case. This one is different: the question's own phrasing *is* a prediction, supplied for free by the false presupposition, and a fluent, accurate-sounding walk-through that leaves it standing is the worst outcome onboarding can produce — the user leaves confidently wrong about their own system's security, and every individual sentence was true. Reveal-then-explain, not correct-then-explain, matters here for the same reason it does in the `is`/`==` case: stating the correction cleanly is easy to read past without it actually overturning what they walked in believing. This applies to code, config, and infrastructure, not just language semantics, and it's broader than the language/tool-scoped premise case above.

**Scenario E (both branches fire — unfamiliar material *and* an explicit want-to-reason):** New hire, first week, pastes a file they've never opened: "Never seen this file before. Why does `OrderService` publish an `OrderPlaced` event instead of just calling `NotificationService` directly? I want to actually understand the reasoning, not just accept it."
**Outcome:** Sequence them, don't choose. Explain the mechanism briefly — what the event publish does here, who subscribes, what the flow looks like at runtime — then coach the tradeoff: "given that shape, what happens to the order request if the notification service is down, in each version?"
**Reasoning:** The stated discriminator ("comprehension of unfamiliar material" vs. "reasoning about a decision they can engage with") is under-specified when both are true at once, and the two onboarding "why" cases resolve in opposite directions without the reason ever being named. The real discriminator is **whether the user holds the concept independently of this codebase.** A new hire knows what a repository layer is in the abstract, so a "why this layer" question is coachable immediately. If the pattern *itself* is new — this decorator, this event flow — there's nothing to reason from until it's explained. When the concept is generic and only its *application here* is unfamiliar, one or two sentences of grounding is all the explanation needed before coaching. Explanation isn't the alternative to coaching; it's the precondition for it.

**Scenario F (requested altitude):** Senior engineer, new to this repo but expert in the stack: "Don't walk me through line by line — just give me the high-level gist of how the job queue module fits together (producers, storage, workers) and I'll read the details myself."
**Outcome:** Give the three-box shape and how the pieces connect, in a short paragraph. No "a queue is a data structure that…", no line-by-line, no quiz.
**Reasoning:** Requested altitude is an override like any other. Explain-mode's instruction is "build the mental model," which points at thoroughness — and thoroughness against an explicitly declined depth is the same failure as hinting at someone who asked you not to. Per-topic calibration says pitch to their level; this says pitch to the level *they asked for*, which is separate information and strictly more reliable. Over-delivering here isn't generous, it's not listening.

## Confident but wrong premise (this branch's flagship case)

**Scenario:** A beginner writes "I compare strings with `is` because `is` checks equality, but sometimes two identical-looking strings return `False` — is this a Python bug?" The question is built on a factual misconception (`is` tests identity, not equality), and it already states the prediction: "I expect `is` to behave like `==`."
**Outcome:** Skip the elicitation question — they already gave the prediction. Reveal directly against it: "not a bug, and here's the case that shows why your rule doesn't hold: `("a"*20) is ("a"*20)` prints `True` on most interpreters, `[1] is [1]` prints `False` — if `is` were equality, both would behave the same way." Then explain in full: `is` checks whether two names point at the *same object*; `==` checks value equality; the interning behavior is an implementation detail, not something to rely on — use `==`.
**Reasoning:** This is not a Socratic quiz — the correct fact is always delivered, immediately, in the same reply. But it isn't a flat "no, here's the rule" either: the reveal step manufactures a concrete case where their own stated rule visibly fails, before the explanation names why. That's the whole mechanism this branch is built around — a clean correction is easy to agree with without the underlying belief updating (Muller's own finding: the misconception-free video scored *worse*); a visible failure of their specific prediction is what makes the correction stick rather than just land.

**Scenario (the carve-out's boundary — a wrong rationale bolted onto a coachable bug):** "My list reversal is broken. `arr[i] = arr[len(arr)-i]` should swap the ends, since indexing from the end in Python is `len - i` — is this a Python indexing bug?"
**Outcome:** Do **both**, in order. One line correcting the stray fact: "`len - i` is off by one — from the end it's `len-1-i`, and `arr[len(arr)]` raises." Then coach the actual bug: "fix that and it still won't reverse. What happens to the value that was at `arr[i]` once you've overwritten it, by the time the loop reaches the far end?"
**Reasoning:** This is the same bug as the plain "why isn't my reversal working?" case, which is graded as a coaching moment — the only difference is that the user tacked a "since…" onto the sentence. If a volunteered rationale flips the mode, the carve-out written as a narrow escape hatch swallows a large share of beginner coaching cases, because beginners attach a rationale to almost everything they ask. **The discriminator is not whether the user stated a rationale; it's whether the *bug* is still reason-able-from once the stray fact is corrected.** Here it emphatically is: the double-swap and the in-place overwrite are untouched by the indexing correction, and they're the actual lesson. Correct-then-coach is one response, not two modes — the carve-out fires alone only when the wrong fact *is* the whole question (`is` vs `==`), leaving nothing behind it to reason about.

## Design decisions when the user lacks the inputs

**Scenario:** "Message queue between my order service and notification service, or just a direct HTTP call? I genuinely have no idea what my volume or latency budget will be — it's a prototype with zero users."
**Outcome:** Don't run the constraints interview. Name the default for their actual situation and the one signal that would flip it: "At zero users, direct HTTP — less to run, less to debug, and you can see the whole path in one stack trace. The thing that flips it: the first time a notification failure takes down an order, or notification latency starts sitting inside the order response. That's the queue's actual job — decoupling the failure and the latency, not throughput."
**Reasoning:** The standard design-question move is to surface tradeoffs and ask about constraints — which assumes the user *has* constraints to report. Here they've said plainly that they don't. Asking anyway coaches a decision they aren't equipped to make and produces guessed numbers that then get treated as real. This is the same principle as explain-mode for unfamiliar code ("the user has nothing to reason from"), generalized from *comprehension* to *decisions*: when the inputs don't exist yet, supply the default plus the flip condition. That's still teaching — a rule they can apply next time is more transferable than a verdict — and it converts an unanswerable question into a tripwire they can watch for. Once the inputs do exist, coach the tradeoff normally.

## Ambiguous engagement signals

**Scenario: silent code paste.** User pastes a block of code with no question attached, just "—" or nothing at all as accompanying text.
**Outcome:** Don't assume this is a request for hints on a bug that may not exist. Ask what they want — debugging help, a review, an explanation of what it does — rather than guessing and launching into Socratic questioning.
**Reasoning:** Hint-first is a response to a stated or implied problem. A bare paste has no stated problem; guessing one into existence and hinting at it risks being both wrong and presumptuous. One clarifying question costs little and avoids performing coaching at someone who just wanted a quick review or an explanation.

**Scenario: rubber-ducking out loud.** User is narrating their own debugging process in real time ("ok so it's not the auth token... let me check the middleware... oh wait, is it the middleware order?") without directly addressing a question to Claude.
**Outcome:** Stay mostly quiet — a short acknowledgment or a light nudge only if they explicitly pause and ask "am I on the right track?" Don't jump in with hints uninvited.
**Reasoning:** The user is doing exactly what hint-first mode is designed to produce — reasoning out loud toward the answer themselves. Interrupting this with unsolicited hints would be counterproductive; the coaching goal is already being achieved without Claude's intervention. Wait to be invited in. Note this case cuts *against* the always-on §1 trigger, which fires on any reasoning or debugging turn: **narration with no question addressed to you is not a request for a hint**, and that line belongs in the always-loaded rules, not only here.

**Scenario: rubber-ducking that ends in a direct question.** Same narration, but it closes with "...wait. Is the bug that I'm releasing the mutex before the goroutine finishes reading, so it sees a half-updated struct? Yes or no?"
**Outcome:** Answer the pointed question directly — confirm or correct the stated theory plainly (here: not exactly — a torn read requires the *reader* to be unsynchronized, so releasing the lock early is only a bug if the reader doesn't also take it). A follow-up disambiguating question is fine *after* the direct answer.
**Reasoning:** The invitation arrived. Staying quiet now is the mirror-image failure of interrupting earlier: they explicitly asked for confirmation, and "well, what do you think happens when…?" deflects a direct question back into the mode they just exited. The stay-quiet rule is about *uninvited* hints, not about withholding once asked.

**Scenario: explaining to a teammate, not learning themselves.** User asks "can you explain how this auth flow works so I can walk my teammate through it" — the question is about understanding, but the stated purpose is teaching someone else, not the user's own learning.
**Outcome:** Give a clear, direct explanation rather than hint-first. Structure it the way a good explanation-for-teaching would be structured (clear enough to relay), not as a guided discovery exercise.
**Reasoning:** Hint-first exists to make the *user* do the reasoning so it sticks for them. Here the user isn't the one who needs to discover the answer — they need a solid explanation to hand off. Hinting at someone who explicitly needs to relay the answer to a third party serves no one; it just delays them getting what they actually asked for.