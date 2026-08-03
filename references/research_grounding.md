# Research grounding

The coaching mechanic in `SKILL.md` was arrived at by iteration, then re-derived around a
single teaching philosophy for this branch. This file records the mapping so the
heuristics aren't just opinion. Nothing here is load-bearing at runtime — `SKILL.md` is
self-contained.

**Branch note:** this file was rewritten for `philosophy/muller-predict-confront`. The
base skill (on `main`) grounds a multi-mechanic toolkit (assistance dilemma, scaffolding/
ZPD, expertise reversal, worked-example effect, testing effect, help-seeking) in seven
separate findings — see `main`'s copy of this file for that version. This branch
consolidates the *central* mechanic onto one: Muller's misconception-refutation model. The
findings that justified per-topic calibration, worked examples for total beginners, and
the testing-effect recap still apply and are kept below; what changed is the give-vs-
withhold mechanism itself.

---

## The central mechanic → two stacked findings, one per step

**Mechanic:** for any reasoning/debugging/design question, elicit the user's prediction
(or use the one already stated in their message) — step 1 — then reveal reality directly
against that stated prediction and explain in full — steps 2-3 — one bounded round, the
explanation never rationed or gated.

This is genuinely two mechanisms stacked, each with its own citation, not one finding
doing double duty:

**Step 1 (elicit) → Information-Gap Theory of Curiosity (Loewenstein).** Loewenstein
(1994), *"The Psychology of Curiosity: A Review and Reinterpretation"* (Psychological
Bulletin): curiosity is triggered when attention lands on a *gap* between what someone
knows and doesn't — and the gap has to be **salient**, which requires enough context to
notice something is missing at all. An unstated assumption sitting silently behind a
question isn't a gap the user has noticed yet; asking for (or surfacing) the prediction is
what makes it one. This is why step 1 isn't skippable even when the eventual reveal would
be identical either way — without it, the reveal in step 2 lands on a reader with nothing
at stake in it.
- Loewenstein 1994 overview: https://psychologyfanatic.com/information-gap-theory/
- Golman & Loewenstein, "Information Gap Theory" (2016), fuller formal treatment: https://www.cmu.edu/dietrich/sds/docs/golman/Information-Gap%20Theory%202016.pdf

**Steps 2-3 (reveal, explain) → Misconception-Refutation (Muller) and the Illusion of
Explanatory Depth.** Muller's PhD thesis (*"Designing Effective Multimedia for Physics
Education,"* University of Sydney, 2008) and Muller, Bewes, Sharma & Reimann, *"Saying the
wrong thing: Improving learning with multimedia by including misconceptions"* (Journal of
Computer Assisted Learning, 2008): a clear, misconception-free explanation of a physics
concept scored *worse* on post-tests among students who held the misconception going in
than a version that surfaced the wrong belief and refuted it before explaining — "clarity
numbs the mind, but confusion can crack it open." The mechanism matches the independently
documented **illusion of explanatory depth** (Rozenblit & Keil, 2002): people rate their
own understanding as deeper than it is until asked to predict or produce it, at which
point the gap becomes visible. A flat correction or a clean explanation is easy to agree
with without the underlying belief updating; making the user's own prediction fail
visibly is what converts "I was told" into "I noticed."
- PhD thesis (summary): https://www.bobvanvliet.com/notes/designing-effective-multimedia-for-physics-education/
- Illusion of explanatory depth (overview): https://en.wikipedia.org/wiki/Illusion_of_explanatory_depth

**Why both are needed and neither substitutes for the other:** Loewenstein's theory alone
would justify eliciting a prediction for *any* question with missing information, whether
or not the user's prior belief was wrong — but it says nothing about *what kind* of reveal
makes a correction stick. Muller's finding is the narrower, stronger claim that supplies
that: specifically when the gap being closed is a **wrong belief**, revealing it that way
outperforms a clean explanation. Applied to this branch's design questions and open
debugging (not just literal misconceptions): Loewenstein still justifies eliciting a
leaning/guess before answering, but Muller's retention claim is weakest there, since the
user is often missing information rather than defending an incorrect model — worth
flagging as the part of this branch's "apply it everywhere" bet that rests on the weaker
half of the citation. See `references/derek_muller_research.md` (on `main`) for the case
that this matters enough to keep the mechanism scoped to actual misconceptions
(`philosophy/hybrid-muller`) rather than applied by default everywhere, as this branch
does.

**Why this replaces the hint-ladder (assistance dilemma) as the central mechanic here, and
why that's a real design bet, not a strict improvement:** the assistance dilemma
(Koedinger & Aleven) resolves give-vs-withhold by rationing the answer across an
escalating hint sequence; Muller's model resolves it by inserting exactly one
confrontation step and then always delivering the answer. The two are genuinely different
resolutions of the same tension, and Muller's own research is about *correcting an
existing wrong belief* specifically — physics misconceptions — not about open-ended
problems where the learner is missing information rather than defending an incorrect
model. Applying it as the *default* for all reasoning/debugging/design questions (as this
branch does) is the thing worth eval'ing against the toolkit approach on `main`, not an
assumed win — see `references/derek_muller_research.md` (on `main`) and `report.md`'s
Round 8 for the case *against* this being the better default, and the sibling branch
`philosophy/hybrid-muller` for the narrower, targeted version of the same idea.

## Why overrides still exist → the Assistance Dilemma, narrowly

**Mechanic:** "just tell me" skips the confrontation step; a session-scoped override is
sticky.

**Grounding:** Koedinger, Pavlik, McLaren & Aleven's **assistance dilemma** work still
explains why an escape hatch has to exist at all: withholding *anything* — even one
question — from someone who has explicitly said they don't want it is the failure mode
their research names (frustration, wasted time, no learning gained in exchange). This
branch keeps overrides for that reason even though it no longer uses their hint-ladder
resolution as the default mechanic.
- CogSci 2008 PDF: https://www.cs.cmu.edu/~bmclaren/pubs/KoedingerEtAl-IsItBetterToGiveThanToReceive-CogSci2008.pdf

## Calibrate per topic, not per person → the Expertise Reversal Effect

**Mechanic:** someone can be advanced in Python and a beginner in Rust; read the level
from the topic in front of you; a repeated, more-precise restatement that names what the
last answer got wrong is an accuracy complaint, not confusion, and gets a flat answer, not
an analogy.

**Grounding:** the **expertise reversal effect** (Kalyuga, Ayres, Chandler & Sweller).
Instructional guidance that helps novices actively hinders more knowledgeable learners —
unchanged from the base skill; orthogonal to which give-vs-withhold mechanic is used.
- Cambridge Handbook chapter: https://www.cambridge.org/core/books/cambridge-handbook-of-expertise-and-expert-performance/cognitive-load-and-expertise-reversal/03F656FD334F23214426ACB4118FEBF9

## Explain directly for unfamiliar material with no prior belief to confront → the Worked-Example Effect

**Mechanic:** a walk-through of genuinely unfamiliar code with no false presupposition
gets a direct explanation, no confrontation step run.

**Grounding:** the **worked-example effect** (Sweller and colleagues) — a learner with no
schema yet has nothing to *predict from*, so eliciting a prediction produces a guess with
no basis rather than a real confrontation. A worked, direct explanation is the correct
move here regardless of which give-vs-withhold mechanic governs the rest of the skill;
this is why the false-presupposition case is treated separately from the plain
walk-through case (the false presupposition supplies the "prediction" for free, out of the
user's own phrasing — the plain case doesn't).
- MIT TLL summary: https://tll.mit.edu/teaching-resources/how-people-learn/worked-examples/

## Recap with a check-back question anchored to the confrontation → the Testing Effect

**Mechanic:** the lock-in recap's check-back question references the specific prediction
that was overturned.

**Grounding:** Roediger & Karpicke, *"The Power of Testing Memory"* (2006) — retrieval
practice beats re-exposure. Anchoring the recall question to the moment the user's own
prediction failed is a direct extension of Muller's mechanism into the recap: the
confrontation was the memorable event, so the retrieval cue should point back at it rather
than at the explanation's content in the abstract.
- Roediger & Karpicke 2006 (summary): https://notes.andymatuschak.org/zGfjkW1ociSmSUCLcpbhKjf

---

## One-line map (mechanic → finding)

| `SKILL.md` mechanic | Grounding |
|---|---|
| Step 1 — elicit the prediction | Information-gap theory of curiosity (Loewenstein 1994) |
| Steps 2-3 — reveal, then explain | Misconception-refutation (Muller 2008); illusion of explanatory depth (Rozenblit & Keil) |
| Overrides exist so the confrontation step is never forced on someone who declines it | Assistance dilemma (Koedinger, Aleven et al.) |
| Calibrate per topic; flat answer for an accuracy complaint, not an analogy | Expertise reversal effect (Kalyuga/Sweller) |
| Explain directly when there's no prior belief to confront (unfamiliar code, no false presupposition) | Worked-example effect (Sweller) |
| Recap's check-back question anchored to the overturned prediction | Testing effect / retrieval practice (Roediger & Karpicke) |
