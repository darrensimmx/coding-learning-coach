# Coding Learning Coach

Two [Agent Skills](https://agentskills.io/specification) for learning while you work. Install either one or use them together.

| Skill | What it does | Try it |
| --- | --- | --- |
| [Coding Learning Coach](skills/coding-learning-coach/SKILL.md) | Guides you through open problems, explains unfamiliar code directly, and respects requests to skip hints. | “My binary search misses the last element. Can you give me a nudge?” |
| [BTW Side Chat](skills/btw-side-chat/SKILL.md) | Recognizes substantial tangents, keeps quick questions inline, and brings the conclusion back to your task. | While working on pagination, ask “Side question, how does Git store files across commits?” |

With both skills active, a side answer counts as its own recap. If you just worked through a bug, you still get a short recap of what fixed it.

## Install

From a terminal with Git and a POSIX shell, clone the repository outside your skills directory.

```sh
git clone https://github.com/darrensimmx/coding-learning-coach.git
cd coding-learning-coach
```

Pick one command. The default destination is `~/.claude/skills`.

```sh
./scripts/install.sh coding-learning-coach  # coaching only
./scripts/install.sh btw-side-chat          # side questions only
./scripts/install.sh                        # both
```

Use `--dest` before any skill names to choose another skills directory.

```sh
./scripts/install.sh --dest "$HOME/.agents/skills" btw-side-chat
```

For a manual install, copy the desired folder from [skills/](skills/) intact, including its `references/` directory. Each folder is self-contained. Start a new session in your client and try the prompts above.

### Upgrading from the original repositories

The install names are unchanged. If you previously cloned either repository directly into a skills directory, move that checkout to a backup location outside the directory **before** updating it. Pulling the new layout into the old coach folder would put the skills one level too deep. Keep local edits and reinstall the folders you use from this repository. The installer skips identical copies and stops on conflicting files or symlinks without replacing them.

## What to expect

- **Coaching.** Ask for “just the answer” to skip hints once or “direct answers for this chat” to stay direct. Reviews, urgent fixes, and quick lookups get direct responses. The coach calibrates separately for each topic.
- **Side questions.** “btw” in prose is a clue. A lookup or the decision blocking your next step stays inline. A substantial, independent question can branch if the client supports it and permits it. Otherwise the skill labels the aside in the current conversation.
- **Native commands.** [Claude Code handles `/btw` itself](https://code.claude.com/docs/en/interactive-mode#side-questions-with-btw). The skill cannot see or summarize a native result unless the client or user shares it. Use ordinary prose to try automatic routing. On hosts that pass a literal `/btw` request through, the skill honors it explicitly.

## Development and evaluation

Run the offline checks from the repository root with Ruby 2.6+ and Python 3.9+.

```sh
ruby tests/check.rb
python3 scripts/evals.py check
python3 -m unittest discover -s tests
```

The [eval guide](evals/README.md) covers 33 trigger decisions, 50 coaching scenarios, and two integration scenarios. Offline checks validate the packages, fixtures, and scorer. Live evaluation requires model replies and independent grading.

The optional [tester feedback command](commands/README.md) is installed separately. The [research](docs/research/), [earlier evaluations](docs/evaluation-history/) and [changelog](CHANGELOG.md) document the design history. Earlier reports use the file paths and section numbers that existed at the time.
