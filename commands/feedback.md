---
description: Submit AB-test feedback on this coding-learning-coach session (skill vs. baseline) as a GitHub issue
argument-hint: '[optional: condition, rating, model, comment, or a scoping note like "just the debugging part"]'
allowed-tools: Bash(gh issue create:*), Bash(gh auth status:*), Bash(gh api user:*)
---

You are filing one piece of AB-test feedback for the `coding-learning-coach` skill. The destination is
the private repo `darrensimmx/coding-learning-coach-feedback` — every submission becomes one GitHub
issue there. Follow these steps in order. Do not skip the preview/confirmation step under any
circumstances — an issue must never be posted without the tester explicitly approving what will be sent.

Arguments (if any) are here: $ARGUMENTS. They may contain any combination of: the condition, a 1-5
rating, the underlying model, a free-text comment, and/or a scoping instruction for the transcript
(e.g. "just the last part," "skip the setup"). Use whatever is present; ask for whatever is missing.
Don't re-ask for something already supplied.

## 1 — Determine condition

**"Skill" means the skill's behavior actually showed up in this transcript — hint-first showed up,
an override was honored, a recap fired, calibration was visible, etc. It does *not* mean the skill
file was installed.** A session where the skill was installed but never once visibly influenced a
response is, behaviorally, indistinguishable from baseline — no coaching behavior occurred either
way — and must be tagged `baseline`, not `skill`. This distinction is easy to blur in the moment
(even the skill's own developer has gotten confused by it while testing), so don't let "it's
installed, so this must be a skill run" substitute for actually checking the transcript.

Decide by reading the transcript, not by asking whether the skill was present: did its behavior
*visibly fire* anywhere — a guiding question before an answer, an override being honored, a recap
with a check-back question, per-topic calibration — or is this plainly a plain-Claude session with
no coaching behavior, regardless of what was installed? If it's genuinely ambiguous after checking,
ask the tester directly: "Looking at the transcript — did the skill's behavior actually show up
anywhere (hinting, overrides, recaps, calibration), or did this play out like a normal Claude
session despite being installed?" Do not guess silently on a real ambiguity, and do not accept "it
was installed" alone as an answer — if the tester says that, ask them to point to where in the
transcript the behavior actually appeared.

## 2 — Collect rating, model, and comment

If not already given in the arguments, ask for:
- A 1-5 rating (how well this session went for its condition).
- **The underlying model this session ran on** (e.g. "Claude Sonnet 5," "GPT-5," "Gemini 3"). This
  skill runs across multiple Agent Skills-compatible tools (see the README's "Installing" section) —
  which model actually produced the behavior being rated is necessary to interpret the feedback, since
  the skill's live verification so far only covers Claude. If you can tell confidently from your own
  context (e.g. you know your own model identity), state it and let the tester correct it rather than
  asking blind; otherwise ask directly. Don't leave it blank on ambiguity.
- A short free-text comment: what worked, what didn't, anything specific about hinting/calibration/
  overrides/recap behavior worth noting.

Keep this to one question if more than one is missing — don't interrogate the tester turn by turn.

## 3 — Assemble the transcript

Default to the full current conversation, formatted as a readable transcript (role-labeled turns).
If the arguments or the tester's answer include a scoping instruction (e.g. "just the debugging
part," "skip the setup," "last 3 turns"), narrow the transcript to that range instead of including
everything. When in doubt about where a narrowed range starts or ends, err toward including a little
more context rather than less.

## 4 — Build the issue

- **Title:** `[<condition>] rating <n>/5 — <first ~6 words of the comment>`
  where `<condition>` is `skill` or `baseline`.
- **Body:** a short metadata block, then the comment, then the transcript in a fenced code block:

  ```
  **Condition:** skill|baseline
  **Rating:** n/5
  **Model:** <underlying model, as stated or confirmed by the tester>
  **Date:** <today, ISO format>
  **Tester:** <gh-authenticated handle, via `gh api user --jq .login`>

  ### Comment
  <free-text comment>

  ### Transcript
  ```
  <role-labeled transcript>
  ```
  ```
- **Labels:** `condition:skill` or `condition:baseline`, plus `rating:<n>`.

## 5 — Preview and confirm

Show the tester the exact title, labels, and body you are about to post (the full body, not a
summary — they need to see the actual transcript text that would become public within the repo's
collaborators). Ask for explicit confirmation ("post this?"). If they decline or ask for changes,
revise and preview again, or stop entirely with nothing posted — do not post on an ambiguous or
implied yes.

## 6 — Submit

Once confirmed, run:

```
gh issue create --repo darrensimmx/coding-learning-coach-feedback \
  --title "<title>" \
  --body "<body>" \
  --label "condition:<skill|baseline>" \
  --label "rating:<n>"
```

Report the resulting issue URL back to the tester as confirmation. If `gh issue create` fails (e.g.
the tester isn't a collaborator on the private repo yet), show the actual error and point them at
`commands/README.md` for setup steps rather than retrying blindly.
