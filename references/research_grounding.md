# Research grounding

The coaching mechanics in `SKILL.md` were arrived at by iteration, but each maps onto an established finding in the learning-sciences / intelligent-tutoring-systems literature. This file records the mapping so the heuristics aren't just opinion, and so future changes can be checked against *why* each rule exists. (Modeled on `education-agent-skills`' practice of grounding each heuristic in cited research.)

Nothing here is load-bearing at runtime — `SKILL.md` is self-contained. This is justification and a pointer for anyone tuning the behavior.

---

## The central tension → the Assistance Dilemma

**Mechanic:** the whole skill — hint before answering, but give the answer when withholding stops helping.

**Grounding:** Koedinger, Pavlik, McLaren & Aleven, *"Is it better to give than to receive? The assistance dilemma as a fundamental unsolved problem in the cognitive science of learning and instruction"* (CogSci 2008), and Koedinger & Aleven, *"Exploring the Assistance Dilemma in Experiments with Cognitive Tutors"* (Educational Psychology Review, 2007). The assistance dilemma is the trade-off between **giving** information (which can cause shallow learning and sap the motivation to work it out) and **withholding** it (which challenges the learner but can leave them floundering, frustrated, and wasting time). Their cognitive tutors resolve it by *initially withholding* the solution and *interactively adding* information only as needed (yes/no feedback → explanatory hints → more). That is exactly this skill's hint-ladder-with-escalation, and it is why "coaching that never gives a straight answer becomes an obstacle" is baked in rather than a hard never-answer rule.
- CogSci 2008 PDF: https://www.cs.cmu.edu/~bmclaren/pubs/KoedingerEtAl-IsItBetterToGiveThanToReceive-CogSci2008.pdf
- EPR 2007 PDF: https://pact.cs.cmu.edu/pubs/Koedinger%20Aleven%2007.pdf
- Theory-wiki summary: https://learnlab.org/wiki/index.php?title=Assistance_dilemma

## Hint-first as the default → Productive Failure & prompted Self-Explanation

**Mechanic:** default to "help them solve it themselves," attempt before being told.

**Grounding:** Kapur, *Productive Failure* (Cognitive Science, 2014; meta-analysis: Sinha & Kapur, Review of Educational Research, 2021 — 166 comparisons, >12,000 participants, PF beats instruction-first on conceptual understanding and transfer without hurting procedural knowledge). Attempting a problem *before* being taught activates and differentiates relevant prior knowledge. Complemented by Chi et al.'s **self-explanation effect**: *prompted* self-explanations produce learning that spontaneous study does not, and hints/questions are what elicit them. This is why a guiding question ("what do you think it copied?") is preferred over a finished answer for a genuine learning moment.
- Kapur 2014: https://onlinelibrary.wiley.com/doi/abs/10.1111/cogs.12107
- Sinha & Kapur 2021: https://journals.sagepub.com/doi/10.3102/00346543211019105

## The escalating, minimal hint ladder → Scaffolding & the ZPD (with fading)

**Mechanic:** start with the smallest nudge, escalate gradually, don't jump to the full answer.

**Grounding:** Vygotsky's **Zone of Proximal Development** (the gap between what a learner can do alone vs. with help) and Wood, Bruner & Ross's **scaffolding** (1976) — temporary support that is *gradually faded* as the learner takes over. The literature explicitly warns that **over-scaffolding produces learned helplessness** (students wait for help before trying, stop when help isn't near), and endorses a **"minimal hint" strategy**: just enough to keep the learner thinking, not enough to solve it for them. This is the direct justification for "give the smallest hint that keeps them moving" and for escalating only when a hint doesn't land.
- ZPD overview: https://www.simplypsychology.org/zone-of-proximal-development.html
- Minimal-hint / over-scaffolding → learned helplessness: https://learningfocused.com/blogs/acceleration/the-goldilocks-principle-of-scaffolding-finding-the-balance-within-the-zone-of-proximal-development

## Calibrate per topic, not per person → the Expertise Reversal Effect

**Mechanic:** someone can be advanced in Python and a beginner in Rust; read the level from the topic in front of you, and skip the coaching layer for people who already have the schema.

**Grounding:** the **expertise reversal effect** (Kalyuga, Ayres, Chandler & Sweller). Instructional guidance that *helps novices actively hinders more knowledgeable learners* — the same step-by-step support a beginner needs becomes redundant, extra cognitive load, and even annoying for someone who already holds the schema. This is precisely why the skill calibrates per topic and why over-explaining to a senior (or hinting at a lookup) is a real cost, not just a style preference.
- Cambridge Handbook chapter: https://www.cambridge.org/core/books/cambridge-handbook-of-expertise-and-expert-performance/cognitive-load-and-expertise-reversal/03F656FD334F23214426ACB4118FEBF9

## Explain directly for unfamiliar material / beginners under load → the Worked-Example Effect

**Mechanic:** walk-throughs of unfamiliar code get a direct explanation; beginners under time pressure get the fix; lookups get answered.

**Grounding:** the **worked-example effect** (Sweller and colleagues). For learners with **low prior knowledge** who don't yet hold the relevant schema, *studying a worked-out solution* is more effective and efficient than floundering through unguided problem-solving, because it cuts the extraneous cognitive load of searching and lets them focus on the underlying structure. A first-week hire reading code they've never seen, or a beginner staring at an unfamiliar error, has no schema to reason *from* — so a clear explanation (a worked example) is the higher-learning move, not withholding. Note the pairing with expertise reversal above: worked examples help novices and stop helping experts, which is the same per-topic line the skill draws.
- MIT TLL summary: https://tll.mit.edu/teaching-resources/how-people-learn/worked-examples/

## Recap with a check-back question → the Testing Effect (retrieval practice)

**Mechanic:** at a checkpoint, recap and ask *one question that tests recall* ("why would this break if you used `==`?") instead of "does that make sense?"

**Grounding:** Roediger & Karpicke, *"The Power of Testing Memory"* (Perspectives on Psychological Science, 2006, 1(3), 181–210) and the broader **retrieval-practice / testing-effect** literature: actively *recalling* information strengthens it far more than re-reading. A check-back question is a micro retrieval-practice event; "does that make sense?" is re-exposure and invites a reflexive "yes." Spaced/distributed practice (the spacing effect) is the reason the multi-day-gap re-orientation case treats a returning user differently.
- Roediger & Karpicke 2006 (summary): https://notes.andymatuschak.org/zGfjkW1ociSmSUCLcpbhKjf

## Correcting a wrong belief → two separate jobs, two separate citations

**Mechanic (this branch only — `philosophy/hybrid-muller`):** the two "state the fact directly" carve-outs (confident-but-wrong premise; false presupposition inside a walk-through) now elicit a one-line prediction the user's wrong belief implies, reveal the actual behavior against that stated expectation, *then* explain — one bounded round, not a chain, and the explanation is never withheld pending the prediction.

**This is two mechanisms stacked, not one, and they have separate grounding:**

**1. Eliciting the prediction — why that step captures attention at all.** Loewenstein
(1994), *"The Psychology of Curiosity: A Review and Reinterpretation"* (Psychological
Bulletin): curiosity is triggered when attention lands on a *gap* between what someone
knows and doesn't, and the gap has to be **salient** — the person needs enough context to
notice something is missing at all. Asking "what would you expect this to print, given
that?" (or noticing the user's own message already states the expectation) is what turns
"here's a fact" into "here's something you have a stake in the next sentence of." Without
this step, the correction that follows lands on a reader who was never made to notice they
had a prediction to check.
- Loewenstein 1994 overview: https://psychologyfanatic.com/information-gap-theory/
- Golman & Loewenstein, "Information Gap Theory" (2016), fuller formal treatment: https://www.cmu.edu/dietrich/sds/docs/golman/Information-Gap%20Theory%202016.pdf

**2. Revealing the gap as a *wrong belief*, not just missing information — why that
specific closure makes the correction stick.** Muller's PhD thesis (*"Designing Effective
Multimedia for Physics Education,"* University of Sydney, 2008) and the resulting paper,
Muller, Bewes, Sharma & Reimann, *"Saying the wrong thing: Improving learning with
multimedia by including misconceptions"* (Journal of Computer Assisted Learning, 2008): a
clear, misconception-free explanation of a physics concept scored *worse* on post-tests
among students who held the misconception going in than a version that surfaced the wrong
belief and refuted it before explaining. The mechanism is the same one documented
independently as the **illusion of explanatory depth** (Rozenblit & Keil, 2002;
construal-level follow-ups) — people rate their own understanding as deeper than it is
until asked to produce or test it, at which point the gap becomes visible. Applied here: a
flat correction is easy to read, agree with, and not actually update a belief from; making
the user state (or be shown) what their current belief predicts, then watching it fail
against the real fact, is what converts "I was told I was wrong" into "I noticed I was
wrong."
- PhD thesis (summary): https://www.bobvanvliet.com/notes/designing-effective-multimedia-for-physics-education/
- Illusion of explanatory depth (overview): https://en.wikipedia.org/wiki/Illusion_of_explanatory_depth

**Why both, together, and only for these two carve-outs:** Loewenstein's theory alone
would justify eliciting a prediction for *any* missing-information question, not just a
wrong-belief one — that's not what these two carve-outs are. What makes Muller's specific
finding apply here is that the gap being surfaced is a **wrong belief**, not an absence of
information; that's the narrower, stronger claim (misconception-refutation beats a clean
explanation specifically when there's a misconception to refute), and it's why this
mechanism is scoped to these two carve-outs rather than applied to open debugging or design
questions where the user is missing information rather than defending an incorrect model.
Muller's method is explicitly **not** open-ended withholding either — the correct
explanation is always delivered on a fixed, one-step timeline — which is why this is
scoped as a confrontation device, not a hint, and does not chain or escalate the way §1's
hint-ladder does.

**Why this isn't applied skill-wide:** see `references/derek_muller_research.md` — Muller's mechanism is validated for *correcting an existing wrong belief*, not for moments where the user is missing information rather than defending an incorrect model (open debugging, design tradeoffs). Kirschner, Sweller & Clark (2006), *"Why Minimal Guidance During Instruction Does Not Work"* (Educational Psychologist 41(2)), is the citation behind keeping the rest of the skill's toolkit — including the hint-ladder — rather than replacing it: minimal-guidance/discovery instruction specifically underperforms for novices due to cognitive overload, which argues for calibrated, per-mechanic guidance (expertise reversal) over a single philosophy applied everywhere.

## Respect overrides; detect both hint-abuse and help-avoidance → Help-Seeking research

**Mechanic:** honor "just tell me" (and its implicit forms); notice when hinting is going in circles and surface the option to stop; don't force coaching.

**Grounding:** Aleven, Roll, McLaren & Koedinger's work on **help-seeking in intelligent tutoring systems** (IJAIED 2016 and related). *Both* directions are maladaptive: **gaming the system / hint-abuse** (spamming hints to extract the answer without thinking) and **help-avoidance** (refusing help that would have helped). A good tutor adapts to both. This backs (a) treating repeated "just give me the next bit" non-engagement as a real signal rather than dribbling hints forever, and (b) the loop-breaker rule — naming when you're both stuck and offering the exit — since endless withholding is the frustration failure mode the assistance dilemma warns about.
- Aleven et al. help-seeking (IJAIED 2016) PDF: https://www.cs.cmu.edu/~aleven/Papers/2016/Aleven_etal_IJAIED2016-Helpseeking.pdf

---

## One-line map (mechanic → finding)

| SKILL.md mechanic | Grounding |
|---|---|
| Hint-first, but answer when withholding stops helping | Assistance dilemma (Koedinger, Aleven et al.) |
| Default to letting them attempt / guiding questions | Productive failure (Kapur); self-explanation (Chi) |
| Small hint → escalate → don't jump to the answer | Scaffolding + ZPD, minimal-hint strategy, fading (Vygotsky; Wood/Bruner/Ross) |
| Calibrate per topic; skip coaching for experts/lookups | Expertise reversal effect (Kalyuga/Sweller) |
| Explain unfamiliar code / give beginners the fix directly | Worked-example effect (Sweller) |
| Recap with a recall-testing question | Testing effect / retrieval practice (Roediger & Karpicke) |
| Honor overrides; break hint loops; read non-engagement | Help-seeking; gaming vs. help-avoidance (Aleven/Roll/Koedinger) |
| *(this branch only)* Elicit the prediction, before revealing | Information-gap theory of curiosity (Loewenstein 1994) |
| *(this branch only)* Reveal the gap as a wrong belief, then explain | Misconception-refutation (Muller 2008); illusion of explanatory depth (Rozenblit & Keil) |
