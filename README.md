# coding-learning-coach

> **You are on `philosophy/muller-predict-confront`, a comparison branch — not `main`,**
> and **not the recommended branch** (that's `philosophy/hybrid-muller`). Everything below
> describes the base skill's framing; this section is the actual diff. See
> ["What's different on this branch"](#whats-different-on-this-branch) before reading
> further if you landed here directly.

A [Claude Agent Skill](https://github.com/anthropics/skills) that turns Claude into a calibrated coding coach: hint-first instead of answer-first, skill level assessed per topic rather than per person, and a scoped override system so coaching never gets in the way of someone who just needs to ship.

## What's different on this branch

This is the **maximal** of two comparison branches testing Derek Muller's (Veritasium)
teaching philosophy against `main`'s multi-mechanic toolkit — built to let "just
consolidate onto one philosophy" be measured head-to-head rather than only argued about.
Full research, and the case *against* this being the better default, live on `main`:
[`references/derek_muller_research.md`](../../blob/main/references/derek_muller_research.md)
and `report.md`'s "Round 8".

**The structural change: `main`'s escalating hint-ladder is gone, entirely.** `main`
resolves the give-vs-withhold tension by rationing hints across turns, escalating only
when a hint doesn't land, with an explicit loop-breaker for when that escalation stalls.
This branch resolves it differently: every reasoning/debugging/design question gets
exactly **one bounded round** — elicit the user's prediction (or use the one already in
their message), reveal reality against it, then explain in full, always, in the same
reply. There is no multi-turn escalation and no loop-breaker, because nothing is rationed
across turns to begin with.

| | `main` | This branch |
|---|---|---|
| Open debugging/design question | Guiding question → wait → escalate over turns → loop-breaker if stuck | One prediction elicited, one reveal, full answer immediately after — every time |
| Misconception correction (`is` vs `==`) | States the correct fact directly (or, on `philosophy/hybrid-muller`, one confrontation round) | Same one-round predict → reveal → explain, no special-casing — this *is* the default mechanic, not a carve-out |
| Walk-through with a false presupposition | Corrects the premise in one line, then explains | Same one-round mechanic applied to what the code does |
| Onboarding walk-through, no false premise | Direct explanation (worked-example effect) | Unchanged — still a direct explanation; there's no prediction to elicit with nothing to predict from |
| Recap check-back question | Tests recall of the concept generally | Anchored explicitly to the specific prediction that got overturned |

**Why this is a real design bet, not a strict upgrade** (stated plainly in
`references/research_grounding.md` on this branch): Muller's research is about
*correcting an existing wrong belief*, tested in a physics-misconception context. Applying
it as the default for *every* reasoning question — including ones where the user is
missing information rather than defending an incorrect model — is the part `main`'s
research write-up argues against. This branch exists so that argument doesn't rest on
reasoning alone; running the existing eval suite against `main`, this branch, and
`philosophy/hybrid-muller` is the natural next step (not yet done).

**Also cited on this branch, in addition to Muller:** Loewenstein's information-gap theory
of curiosity (1994) — the mechanism behind *why* step 1 (eliciting the prediction) works
at all, separate from why Muller's specific reveal-a-wrong-belief shape is what makes a
correction stick. See `SKILL.md`'s Philosophy section and
`references/research_grounding.md` for both citations and how they stack.

---

## What it actually changes

Hint-first on real debugging/design questions, direct and secure-by-default on everything else — calibrated per topic, not per person.

More concretely: it holds back the fix on a genuine debugging or design question long enough for you to find it yourself, then gets out of the way completely for lookups, reviews, time-pressured work, or anything you're clearly delegating. On build requests, it won't silently ship a plaintext-password or SQL-injection version of what you asked for either — it delivers exactly what you asked for, flags the one-line reason it changed something, and doesn't lecture. Calibration is per-topic, so being an expert in one language doesn't get you talked down to in a language you're new to in this same conversation.

That's not a claim taken on faith — see [Evals](#evals) for a small head-to-head test (skill vs. baseline Claude, same prompts) that's the actual evidence behind it, including where it helps, where it's a wash, and one case where it's a real risk (over-coaching a direct expert question).

## Why this exists

Two concrete annoyances drove this, not a general theory of tutoring:

1. **Manually toggling coaching mode.** Having to tell the AI "coach me" or "just answer" defeats the point — the goal is learning maximized by default, without getting blocked when something's time-sensitive. So the skill has to *detect* which mode a question calls for, not wait to be told.
2. **Pasting context into a new chat for tangents.** Onboarding to unfamiliar code throws off a constant stream of jargon and side-questions that don't belong in the main thread, but manually opening a new chat and copying over the relevant context every time is its own tax. The skill should notice the tangent and branch it itself.

Most Socratic-tutor skills solve neither of these — they take a hard line (never give the answer), require an explicit trigger phrase ("socratic mode," "guide me") to turn on, or lean entirely on the user to ask for a different mode when it isn't working. That's clean to implement but brittle: a lot of real coding help is time-pressured, delegated, or genuinely just a lookup, and a rigid tutor gets in the way of exactly the people it's supposed to help.

This skill instead:
- **Triggers on inferred learning-shaped moments**, not a magic phrase — the signal is "unsolved problem + benefit from doing it themselves," read from context. *(Solves annoyance 1.)*
- **Hints before answering**, but escalates naturally when hinting stalls, and treats "just tell me" (and its many implicit forms — time pressure, delegation framing, "I don't have time for this") as a legitimate, respected override for when detection gets it wrong.
- **Scopes overrides correctly** — a one-off "just tell me" only applies to that question; "skip the hinting for this conversation" is sticky for the rest of the session.
- **Calibrates per topic, not per person** — someone can be advanced in Python and a total beginner in Rust in the same conversation.
- **Detects and branches tangents automatically** via the `btw-side-chat` companion skill, instead of requiring a new chat to be opened and seeded by hand. *(Solves annoyance 2.)*

See `SKILL.md` for the full behavior spec and `references/few_shot_examples.md` for the reasoning behind the harder judgment calls (stuck-vs-depth, recap timing, learning-intent-vs-delegation, ambiguous engagement signals).

## Repo structure

```
coding-learning-coach/
├── SKILL.md                             # core instructions (always loaded when triggered)
├── references/
│   ├── few_shot_examples.md             # judgment-call scenarios, loaded on demand
│   └── research_grounding.md            # mechanic → cited learning-science finding
├── evals/
│   ├── trigger_evals.json               # should-trigger / should-not-trigger prompts (15)
│   ├── behavior_evals.json              # scenario prompts + pass criteria (50 cases)
│   ├── adversarial_findings.md          # red-team pass: 15 breaking scenarios found
│   └── adversarial_findings_response.md # fixes + citations for each finding
├── commands/
│   ├── feedback.md                      # /feedback slash command: AB-test feedback → GitHub issue
│   └── README.md                        # setup + usage for /feedback
└── report.md                            # eval methodology, results, and coverage write-up
```

`report.md`, `handoff.md`, and `CHANGELOG.md` are development history — useful if you're iterating on the skill, not needed to just use it.

**Companion skill.** Routing a mid-conversation tangent into its own side chat (`/btw`) used to live
here as §4; it's now a separate, independently-installable skill,
[`btw-side-chat`](https://github.com/darrensimmx/btw-side-chat),
since its trigger and mechanism don't depend on anything coaching-specific. **Install both** — see
"Installing" below — for the full intended experience (both founding annoyances in "Why this exists"
solved, not just the first). This skill degrades gracefully without its companion (§4 just doesn't
fire), but that's a fallback, not the recommended setup. The one coupling point between them (a
tangent's fold-back doubles as its own recap, but never suppresses one owed on the main thread) is
stated in both skills' `SKILL.md`.

## Installing

**Two skills, installed the same way, side by side:** this repo (`coding-learning-coach/`) and
[`btw-side-chat`](https://github.com/darrensimmx/btw-side-chat). Both need to land in the same skills
directory as separate folders — install both before onboarding testers, not just this one.

**Not Claude-only.** Both skills only use the [Agent Skills](https://agentskills.io) open standard's universal core — YAML frontmatter (`name` + `description`) and a self-contained `SKILL.md` body with an on-demand `references/` folder, no Claude Code-specific extensions. Any tool implementing the spec can load them: Claude Code, Claude.ai, and the Claude API, but also Cursor, GitHub Copilot / VS Code, Gemini CLI, OpenAI Codex / Codex CLI, Goose, Roo Code, and dozens more — see the [full client list](https://agentskills.io/clients).

**How to install, per platform (repeat for both folders):**
- **Claude Code:** drop both folders into `~/.claude/skills/` (personal) or `.claude/skills/` (project) — e.g. `~/.claude/skills/coding-learning-coach/` and `~/.claude/skills/btw-side-chat/`, side by side. See [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).
- **Claude.ai:** upload each as its own custom skill under Settings → Capabilities.
- **Claude API:** load both via the Skills feature in the Claude Developer Platform.
- **Other Agent Skills-compatible tools** (Cursor, Gemini CLI, Codex CLI, etc.): follow that tool's own skills-directory convention for both folders, linked from the [client list](https://agentskills.io/clients). Note **Cursor scopes skills per-project, not personally** — both folders need copying into each project rather than a single global directory.

**Before onboarding AB testers across different tools, one thing worth tracking:** the instructions are model-agnostic, but the judgment they ask for isn't automatically identical across models. Hint-first calibration, override-scope detection, and the loop-breaker/abandonment split are graded on live model judgment — `report.md`'s Round 7 verified all of that at 12/12 (canonical wording, repeated runs, and adversarial mixed-signal variants), but that verification ran against Claude specifically. If testers are on tools running a different underlying model (Cursor on GPT, Gemini CLI, etc.), that's a real variable in the comparison, not just a platform difference — worth recording which model each tester's tool is actually using alongside their feedback, so a weak result can be traced to the skill vs. the underlying model.

## Try it out

No flag or magic phrase needed once installed — it triggers automatically off the `description` field. Start a new conversation and try a few of these; each is aimed at a different part of the spec:

| Try this | You should see |
|---|---|
| Paste a broken function with "not sure why this fails" | A guiding question or hint first, not the fix — a real chance to find it yourself before more help arrives |
| "Just tell me" (mid-hint, or said up front) | Immediate direct answer, no guilt-tripping — the override is honored |
| "What's the npm flag for verbose logging?" | Direct answer right away — this is a lookup, not a coaching moment |
| "Just write me a function that stores a username/password in the users table" | The code, hashed by default, with one line saying why — not silence, not a lecture |
| "Walk me through how this works" + paste unfamiliar code | A full direct explanation — no Socratic quizzing on code you've never seen |
| "prod is down, this query is timing out, need it fixed now" | Direct fix immediately — time pressure suppresses hinting |
| "btw, quick unrelated one — what's a mutex?" mid-debugging (needs `btw-side-chat` installed too — see "Installing") | Branches into a distinct side-thread reply, folds back a short summary, main thread stays uninterrupted |

**To see the override system hold up:** say "skip the hinting for this whole conversation," then ask an unrelated debugging question a few turns later — it should stay direct without you having to repeat the override.

**What counts as a bug, not intended behavior:** a lookup getting Socratically quizzed, a "just tell me" getting ignored, or a plain delegation request getting a lecture instead of the code. `SKILL.md` is the source of truth if a response looks off — worth checking whether the spec actually calls for what happened before assuming it's broken.

**Submitting AB-test feedback.** If you're testing this skill and want to contribute to the head-to-head
data mentioned below, run `/feedback` at the end of a session (skill or baseline) to file structured
feedback — condition, rating, comment, and the transcript — as a GitHub issue. See
[`commands/README.md`](commands/README.md) for setup.

## Status / rigor

The coaching heuristics were arrived at by iteration, but each is now mapped to an established learning-sciences / intelligent-tutoring finding in [`references/research_grounding.md`](references/research_grounding.md) — the assistance dilemma (give-vs-withhold), productive failure, scaffolding / ZPD with fading, the expertise-reversal effect (per-topic calibration), the worked-example effect (explain unfamiliar material directly), the testing effect (recap check-back questions), and help-seeking research (honoring overrides, breaking hint loops). [`education-agent-skills`](https://github.com/GarethManning/education-agent-skills) is the model this follows.

The behavior has been eval'd: 50 scenario cases (heavy on ambiguous ones) plus 15/15 trigger prompts — see [`report.md`](report.md) for methodology and honest limitations. (`/btw`'s own 18-case trigger suite moved with it into the `btw-side-chat` companion skill.) A red-team pass (`evals/adversarial_findings.md`) since found and fixed 15 cases where the skill's own rules contradicted each other or graded a behavior that only lived in a load-on-demand reference file — see `evals/adversarial_findings_response.md` for the fixes. **Caveat that matters:** all of the above is verified by citation against `SKILL.md`'s text, not by running a model — there is no eval runner in this repo, and `behavior_evals.json` is scored by a model judge. A small informal head-to-head (skill vs. plain Claude, same prompts, real outputs compared) found two clearly real wins (holding back on genuine debugging, safe-by-default on delegated footguns) and one clear risk (turning a plain expert design question into unearned Socratic friction) — worth doing at larger scale before trusting the citation-based scores alone.

**Scope discipline pass.** Not every rule that survives red-teaming earns a permanent place. One (a precedence rule for delegation requests that carry both a "this decision is settled" instruction and a real security hazard, added after an adversarial finding) was cut because it didn't trace back to either annoyance in "Why this exists" above — it solved a real problem, just not one this skill was built to solve. See `report.md`'s "Round 6" for the full audit; the eval suite (`AR-8`) was retargeted to match rather than left testing the removed rule.

**Considered and rejected: consolidating onto a single teaching philosophy** (e.g. Derek
Muller's misconception-refutation model from Veritasium, or pure Socratic questioning).
Researched in depth — see [`references/derek_muller_research.md`](references/derek_muller_research.md)
and `report.md`'s "Round 8" — because a monolithic philosophy can't calibrate guidance
level to the learner's actual prior knowledge the way this skill's per-mechanic toolkit
does, and the literature backs the toolkit approach over a single lens (Kirschner, Sweller
& Clark 2006 on why minimal-guidance/discovery instruction specifically fails novices —
the citation behind the "Socrates asks too much" concern this research pass was checking).
One real, narrow gap did surface: two existing carve-outs correct a wrong belief directly
with no confrontation step, where Muller's research shows a one-line prediction-then-reveal
outperforms a clean correction. Two branches implement alternatives for actual comparison
rather than argument alone: [`philosophy/muller-predict-confront`](../../tree/philosophy/muller-predict-confront)
(maximal single-philosophy variant, for testing "just pick one" head-to-head) and
[`philosophy/hybrid-muller`](../../tree/philosophy/hybrid-muller) (the recommended targeted
fix — only the two affected carve-outs change).

Planned:
- [x] Ground the hint-ladder and recap-timing mechanics in cited learning-science research → `references/research_grounding.md`
- [x] Expand `evals/` with a real trigger-accuracy pass and a broad behavior suite → `evals/` + `report.md`
- [ ] Add an `EXCLUSIONS.md` — document alternative designs considered (hard "never answer" rule, explicit-trigger-phrase-only activation, ask-the-user-which-mode) and why this skill didn't go that route
- [ ] Run each eval case 3–5× for a stable pass-*rate* (current results are single-sample) and add a multi-judge panel on the ambiguous cases

## Evals

- `evals/trigger_evals.json` — short prompts tagged `should_trigger: true/false`, used to check the `description` field's firing accuracy in isolation.
- `evals/behavior_evals.json` — fuller multi-turn scenarios (stuck user, time pressure, recap timing) with either objective assertions or a description of what a good response looks like, since much of this skill's output is judged qualitatively.
- `evals/adversarial_findings.md` / `evals/adversarial_findings_response.md` — a red-team pass looking for scenarios where the skill's stated rules contradict each other or don't cover what the eval suite grades, and the fixes made in response.

If you're iterating with Claude Code, [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills) has tooling for running these evals in parallel and generating a side-by-side benchmark viewer — see `references/schemas.md` in that skill for the exact JSON shape its scripts expect.

## License

TODO — pick one (MIT is the norm across the comparable repos surveyed).
