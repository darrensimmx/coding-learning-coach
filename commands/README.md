# `/feedback` — AB-test feedback command

A Claude Code custom slash command for skill testers to report on a session (skill vs. baseline) as
structured, aggregable feedback. Each submission becomes one GitHub issue in the private
[`coding-learning-coach-feedback`](https://github.com/darrensimmx/coding-learning-coach-feedback) repo,
tagged with `condition:skill`/`condition:baseline` and `rating:1`-`rating:5` labels so results can be
filtered and aggregated later, e.g.:

```
gh issue list --repo darrensimmx/coding-learning-coach-feedback --label condition:skill --json title,labels
gh issue list --repo darrensimmx/coding-learning-coach-feedback --label condition:baseline --json title,labels
```

There's no server or dashboard — GitHub Issues on that repo *is* the data store.

## Setup (testers)

1. **Install and authenticate the GitHub CLI**, if you haven't already:
   ```
   gh auth login
   ```
2. **Get added as a collaborator** on `darrensimmx/coding-learning-coach-feedback`. This is manual —
   ask the maintainer to add your GitHub handle. (The repo is private, so `gh issue create` will fail
   with a permissions error until this is done.)
3. **Copy `feedback.md` into your Claude Code commands directory**, alongside installing the
   `coding-learning-coach` skill itself:
   ```
   # user-level (available in every project)
   cp commands/feedback.md ~/.claude/commands/feedback.md

   # or project-level (available only in this project)
   cp commands/feedback.md .claude/commands/feedback.md
   ```

## Using it

Type `/feedback` at the end of a test session — with the skill active, or as a baseline run with no
skill installed. Claude will:

1. Work out (or ask) whether this was a skill or baseline run. **"Skill" means the skill's behavior
   actually visibly fired somewhere in the transcript (hinting, an override, a recap, calibration) —
   not just that the skill file was installed.** An installed-but-never-triggered session is baseline
   behaviorally, even though the skill was present, and should be tagged accordingly. This is a real
   point of confusion worth double-checking before answering — if you're not sure the skill actually
   did anything, look for concrete evidence in the transcript rather than going by what you had
   installed.
2. Ask for a 1-5 rating, which underlying model the session ran on (e.g. Claude Sonnet 5, GPT-5,
   Gemini 3 — this skill runs across multiple Agent Skills-compatible tools, and the live behavioral
   verification so far only covers Claude, so this matters for interpreting your feedback), and a
   short comment, if you haven't already given them.
3. Pull together the conversation transcript — the whole thing by default; say something like "just
   the debugging part" if you want it narrowed.
4. Show you the *exact* title, labels, and body it's about to post, and wait for your explicit go-ahead.
5. Post the issue and give you the URL.

Nothing is posted without you confirming the preview first — the transcript may include real code
you pasted during the session, so check it before saying yes.

You can also front-load the arguments to skip some of the back-and-forth, e.g.:
```
/feedback skill, 4/5, Claude Sonnet 5, hinting felt natural and didn't get in the way
```

## Scope

This is intentionally minimal: no automated variant assignment (you run both conditions yourself and
tag which is which), no dashboard (raw `gh issue list --json` is enough for now), no public self-serve
signup (collaborator access is granted manually per tester). See the main
[README](../README.md#status--rigor) for how this fits into the skill's broader eval story.
