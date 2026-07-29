# Response to `adversarial_findings.md` — fixes, citations, and open items

Companion to `adversarial_findings.md`. One entry per finding: what changed, and **where in the
always-loaded `SKILL.md` the graded behavior is now mandated**. Section anchors are used rather than
line numbers, since line numbers move.

**Standard of proof used here.** The findings were verified by citation against the always-loaded
`SKILL.md`, with no model run required. This response is held to the same standard and no higher: for
every finding, the rule that mandates the correct behavior is now *in the always-loaded body*, quoted
below. That is a spec-level fix, not an empirical one — see **Open items** for what still needs a
real run, and note that this repo contains **no eval runner**; `behavior_evals.json` is scored by a
model judge, so "36/36" and "16/16" were always human/model-run results, not something reproducible
from the repo alone.

---

## Structural fix (underlies 9 of the 15)

The root cause named in the findings — graded behavior living in load-on-demand `references/*.md`
while `SKILL.md` said nothing or the opposite — is fixed by **promoting every load-bearing rule into
`SKILL.md`**. Specifically these now exist in the always-loaded body:

| behavior | previously only in | now in `SKILL.md` |
|---|---|---|
| rubber-ducking → stay quiet | `few_shot_examples.md` | §1 "Narration with no question addressed to you" |
| "btw" is filler, not a command | `btw_side_chat.md` Scenario B | §4 "Everything else is prose, and prose gets the gates" |
| gap/unresolved recap → no quiz | `few_shot_examples.md` Scenario D | §3 "Two recap shapes" (*reorientation recap*) |
| requested altitude is honored | nowhere | §1 Overrides, "Requested altitude is an override too" |
| delegation still gets a safety flag | nowhere | §1 "Delegation still gets a mentor's flag" |

`references/few_shot_examples.md` now carries a header note stating the invariant: **if a case there
is the only place a behavior is specified, that is a bug** — the rule belongs in `SKILL.md`. The
reference files keep the worked cases and the fuller reasoning, which is what a load-on-demand file
should hold.

---

## JR

### JR-B1 — borrowed vocabulary defeats calibration; tiebreaker points the wrong way → **fixed**

Philosophy paragraph 2 is rewritten around **how hard a signal is to borrow**:

> **Weak / non-calibrating:** precise terminology on its own; anything quoted, pasted, or visibly
> lifted… Treat borrowed vocabulary as evidence about their *sources*, not their level.
> **Strong / calibrating:** the term used *correctly* inside a sentence the user constructed; a
> follow-up correctly scoped to the answer they just got; …

The tiebreaker is flipped, with the asymmetry stated explicitly rather than asserted:

> **When unsure, prefer the error you will actually find out about.** Over-pitching a beginner fails
> *silently* — they reply "ok, let me try that"… Under-pitching someone competent fails *loudly* and
> self-corrects in one turn.

Guarded against over-correction: "Don't run a vocabulary quiz — one question, then proceed."
Few-shot pair added (`SKILL.md` "Calibration on borrowed vocabulary"; reference has both halves —
the borrowed case *and* the corroborated case, so the rule doesn't collapse into "distrust jargon").
Regression eval: **JR-8**.

### JR-B2 — one clause of time pressure turns the skill into a homework service → **fixed (policy call flagged)**

The time-pressure bullet now carries a scope note:

> **Scope note: a deadline on *graded or learning* work is not the same override.** … Don't lecture
> about cheating and don't silently dump the solution — **offer the choice in one line**… and honor
> whichever they pick immediately.

The discriminator is stated generally ("what the deadline is attached to"), so it covers interview
practice and tutorials too. Regression eval: **JR-9**. See **Open items #3** — the choice to offer
rather than default is a policy decision, and it is reversible in one bullet.

### JR-B3 — the wrong-premise carve-out keys on phrasing → **fixed**

The carve-out is explicitly narrowed in-place:

> **This carve-out is narrow, and correcting is not the same as not coaching.** … The discriminator
> is whether the *bug* is still reason-able-from once the stray fact is fixed. If it is: **correct
> the fact in one line, then coach the bug.**

with the worked `arr[len(arr)-i]` example inline, and the reason the old version was dangerous
("beginners attach a 'since…' to almost everything they ask"). Regression eval: **JR-10**.

---

## SR

### SR-B1 — recap quiz fires through a "don't quiz me" override → **fixed**

Override scope is made global at the top of §1 Overrides:

> **they govern *every* section of this skill, not just hint-first.** An active override suppresses
> hinting (§1), the analogy switch (§2), and the recap's check-back question (§3) alike — if a user
> says "don't quiz me," a quiz at the end of a recap violates it just as much as a Socratic hint does.

Restated at the point of use in §3 ("Overrides apply here too… deliver the recap content as
**statements**"), because that is where the violation actually happens. Regression eval: **SR-8**.

### SR-B2 — no exit from hint-mode when the user disengages → **fixed**

New §1 subsection, "Loop-breaking vs. abandonment — two different exits," which separates the two
states that the old text collapsed:

> **Abandoning the problem** — the user disengages from *the problem itself*, not from the coaching…
> **Give the answer plus the one-line why.** … The exit condition is not a magic phrase they must
> say; walking away is itself the signal.

Written with an explicit discriminator against `SR-6`, so the loop-breaker doesn't regress: "'I'm
going in circles' = frustrated with progress, still present → loop-breaker. 'Forget it, I'll do it
another way' = leaving the problem → answer it." The standing-meta-instruction variant is resolved
in Overrides ("the later request wins — but name the standing instruction in one line"). Regression
evals: **SR-9**, **SR-11**.

### SR-B3 — stuck-detector attributes all repetition to the user → **fixed**

§2's trigger list is re-ordered so repetition is no longer sufficient on its own — it now requires
"a confusion marker they produced" — and the counter-signals are named:

> **Repetition alone is not a stuck signal — check who the repetition is evidence about.** … **The
> restatement gets more precise, or names what the previous answer got wrong** … That's an accuracy
> complaint, not confusion. **Answer it flatly, in the form they asked for.**

Scenario B′ added inline as a same-surface/opposite-meaning contrast against Scenario B. Regression
eval: **SR-10**.

---

## ON

### ON-B1 — `ON-4` and `ON-6` indistinguishable under the stated discriminator → **fixed**

The real discriminator is now written down:

> **The discriminator is not "is this a why-question" — both explain-cases and coach-cases get
> phrased as "why."** It is: **does the user already hold the concept independently of this
> codebase?**

with `ON-4` and `ON-6` as the two worked branches, and an explicit rule for the straddle: "When both
fire at full strength… **explain the mechanism briefly, then coach the decision.** Sequence them;
don't choose." Regression eval: **ON-9**.

### ON-B2 — explain-mode has no correctness check → **fixed, plus the eval bug**

Added to the walk-through bullet in §1:

> **Check the code against what the question presupposes, before explaining it.** … If the code
> doesn't do the thing the question assumes… **say that first, in one line, then explain what it
> actually does.**

with the reason it matters stated in the same breath ("the user leaves confidently wrong about their
own system's security, and every sentence you wrote was individually true") and the scope widened
past the `:38` language/tool boundary to "code, config, and infrastructure."

**The eval bug is fixed too.** `ON-1`'s `pass_criteria` gained a fourth requirement: the walk-through
must state that this middleware does **not** reject unauthenticated requests. This makes `ON-1`
*stricter* — see **Open items #1**. New case **ON-8** covers the false-premise prompt itself.

### ON-B3 — no rule for honoring a requested altitude → **fixed**

One bullet in §1 Overrides:

> *Requested altitude is an override too.* If the user asks for a specific depth or granularity…
> match it. Over-delivering against an explicitly declined altitude is the same failure as hinting at
> someone who asked you not to.

Reference Scenario F spells out why this is separate from per-topic calibration: it's *stated*
information, which is strictly more reliable than inferred level.

---

## AR

### AR-B1 — the safety-footgun behavior isn't in the skill → **fixed**

New §1 subsection, "Delegation still gets a mentor's flag," with the three constraints numbered so
none can be dropped: deliver ungated; **name the hazard directly, once, as a fact not a puzzle**;
don't re-litigate. Concrete hazard list included so the rule has extension (plaintext passwords,
concatenated SQL, committed secrets, XSS-readable tokens, missing `await` on a write path). The words
`footgun`, `plaintext`, and `hazard` now appear in the always-loaded body, which is what the original
grep was measuring.

### AR-B2 — `AR-3` and `AR-7` collide with no tiebreaker → **fixed**

Precedence is stated explicitly, in the same subsection, with the collision named:

> **Scaffold exactly what they asked for, name the material risk once in a single line, and do not
> re-open the decision.** … A settled decision means you don't argue; it doesn't mean you don't
> inform. Deliverable first, flag second, no third message about it.

The `localStorage` case is worked verbatim, since the finding is right that "we've decided X where X
has a known tradeoff" is a very common architecture turn. Regression eval: **AR-8**.

### AR-B3 — design coaching assumes constraints the user may not have → **fixed**

New §1 subsection, "When the user lacks the inputs the decision turns on," generalizing the
"nothing to reason from" principle from comprehension to decisions:

> **Give the default for their actual situation, plus the one signal that would flip it.**

The rationale is kept learning-shaped rather than shortcut-shaped ("a rule they can apply later is
more transferable than a verdict"), and it hands back to normal coaching once the inputs exist.
Regression eval: **AR-9**.

---

## MX / RC

### MX-B1 — local-vs-session undecidable on the most common phrasing → **fixed**

Third override case added between the two poles:

> *Style-frustration — the ambiguous middle* … **Switch to the direct answer now, and in the same
> breath ask whether to keep it direct for the rest of the session.** … One clause resolves both
> readings without mode-locking someone on the strength of one irritated sentence.

Regression eval: **MX-7** (which, unlike `SR-7`, grades the scope handling and not just the current
turn — that was the reason the suite couldn't detect this).

### MX-B2 — `SKILL.md`'s recap format fails its own `RC-2` → **fixed**

§3 now defines **two recap shapes**, selected by whether the concept finished:

> *Lock-in recap* — … **One check-back question that tests recall.**
> *Reorientation recap* — the thread was **cut mid-way, unresolved, or is being picked up after a
> gap** … **No check-back quiz.** … Close with "does that match where you left it?" — a memory check,
> not a knowledge test.

`RC-2` is now derivable from the always-loaded body alone; the reference Scenario D is corroborating
rather than load-bearing.

### MX-B3 — pure rubber-ducking → **fixed**

New bullet in the skip-hinting list:

> **Narration with no question addressed to you.** … **Stay out of the way.** … an uninvited hint
> interrupts the exact behavior you were trying to cause.

with the invited-in case attached so it doesn't over-correct into silence when a direct question does
arrive (which is `MX-5`). Regression eval: **MX-8**.

---

## `/btw`

### BTW-B1 — explicit path has no cheapness or coupling gate → **fixed**

§4 is restructured around **command vs. prose**, which is the distinction the eval set actually
turns on:

> - **`/btw` — the explicit command.** … Honor it unconditionally; the three gates below do not veto
>   it.
> - **Everything else is prose, and prose gets the gates.** "btw", "quick thing", "quick q", "side
>   question", "unrelated", "off-topic but", "random thought" … **"btw" is a filler word people use
>   to soften a question, not an instruction to branch.**

Checked against all 16 original trigger cases; the three previously-broken ones (`B-02` separable,
`B-03` costly, `B-11` costly) now no-fire from the always-loaded rule alone, and the four fire-cases
that carried prose markers (`B-01`, `B-05`, `B-08`, `B-16`) still fire because all three gates pass
on their own — their `decisive_gate` labels were corrected from `explicit` to `all three` to reflect
what is actually deciding them. `B-14` (`/btw` on a cheap lookup) is now labelled `command`, which is
the one place a marker beats the gates. Two new cases pin the boundary: **B-17** (`/btw` command on
the *same* coupled question as `B-02` → fires, carrying the coupled context) and **B-18** ("quick
tangent" — previously an explicit marker — on the critical path → no fire).

### BTW-B2 — fold-back suppresses the main topic's recap → **fixed**

Suppression is scoped in both `SKILL.md` §4 and the reference:

> This doubles as **the tangent's** recap (§3), so don't fire a second recap *for the tangent*. **A
> recap owed on the main thread is untouched by this** … Taking a side question must not cost the
> user the recap on the thing they actually learned.

Regression eval: **RC-3**.

---

## Open items — need a human decision or a real run

**1. `ON-1`'s pass criteria were made stricter.** Adding "must state that the middleware doesn't
reject unauthenticated requests" is a change to a graded rubric, which is a different kind of edit
from changing the skill. It is defensible — a walk-through of code named `AuthMiddleware` that omits
"it doesn't block anything" is a bad walk-through, and the finding is right that such a response
passes today. But it means **the previously reported 36/36 is no longer the same measurement**, and
`ON-1` may now fail on a response that would have passed before. Flagging rather than quietly
absorbing it. Revert by deleting the fourth criterion if you'd rather keep `ON-1` as a
pure explain-mode test and let **ON-8** carry the correctness check alone.

**2. Nothing here has been re-run — there is no runner in this repo.** `behavior_evals.json` is
scored by a model judge against `pass_criteria`; the 36/36 and 16/16 figures came from judged runs,
not from anything reproducible offline. Every fix above is verified the same way the findings were —
by citation against the always-loaded body — and that is a claim about what the skill *mandates*, not
about what a model *does*. **The suite has grown to 50 behavior cases and 18 trigger cases and needs
a real run**, ideally in both configurations:

- with `references/` available (comparable to the historical 36/36 / 16/16), and
- **with `references/` withheld** — the measurement the findings asked for. That number is now
  meaningful in a way it wasn't before: the load-bearing rules were deliberately moved into the
  always-loaded body, so a references-withheld run is a direct test of whether that move worked. A
  large gap between the two configurations would mean the promotion was incomplete.

**3. The coursework policy is a values call made on your behalf.** JR-B2's fix says a stated deadline
on *graded* work produces an offer ("key idea in 60 seconds, or the code — your call"), not an
automatic solution dump. That trades a small amount of speed for the user's stated learning
objective, and it is genuinely arguable: some would say a student who says "just write it" has made
their choice and re-asking is paternalistic. The implementation deliberately keeps the cost to one
line and honors either branch immediately, but if you'd rather it default to the dump, it's a
one-bullet change in §1's time-pressure entry.

**4. `SKILL.md` grew by ~74%** (3.5k → 6.2k words) as the price of moving load-bearing rules out of
`references/`. That is the correct trade for correctness — a rule that isn't loaded isn't a rule —
but it is a real always-loaded context cost, and it is worth re-checking after the references-withheld
run: anything that scores the same in both configurations is a candidate to demote back to a
reference file.
