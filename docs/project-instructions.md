# Splitting a project's instructions

[Back to ai-sdlc](../README.md#reference)

A project starts with all its rules in one file, `CLAUDE.md` or `AGENTS.md`, loaded into every session.
That is fine until the file gets long.

## When to split

- The file is past about 200 lines.
- A whole section matters only in one part of the code, such as testing rules.
- `/retro` reports lines that do not change what the agent does, or the agent keeps forgetting a rule
  that is written down.

Split one section at a time, the largest first.

## What stays in the root file

What the agent needs before it opens any file: what the project is, the layer map, naming, the commands
to run, and pointers to everything below.

## Where the rest goes

| The content is…                                     | Put it in                                         | It is loaded…                               | Other agents read it |
| --------------------------------------------------- | ------------------------------------------------- | ------------------------------------------- | -------------------- |
| rules needed only in some situations                | a file in `docs/agents/`, with a pointer to it in the root file | when the situation in the pointer comes up | yes |
| rules for one folder                                | `AGENTS.md` or `CLAUDE.md` inside that folder     | when the agent reads a file in the folder   | yes                  |
| rules for files matching a pattern, across folders  | `.claude/rules/<name>.md` with `paths:`           | when the agent reads or edits such a file   | no, Claude Code only |
| rules for a kind of code, the same in every project | a guidance skill                                  | when the agent sees the code fits           | yes                  |
| a procedure of several steps                        | a skill you invoke                                | when you type it                            | yes                  |
| rules only the reviewer needs                       | `CODING_STANDARDS.md`                             | at review                                   | yes                  |
| a fixed pattern a tool can catch                    | a linter rule or a test                           | on every commit, and it cannot be forgotten | yes                  |

The first row is the default: it works in every agent and needs nothing but a file and a line pointing at
it. This is how mattpocock/skills organises its own repository.

## Rules for splitting

- **Write each pointer as a condition.** "When you add or change a test, read `docs/agents/testing.md`"
  gets the file read; "see also `docs/agents/testing.md`" does not. If an important file is not being
  read, sharpen the pointer before moving the text back.
- **One home for each rule.** Everything else links to it.
- **Do not restate what the agent can look up**: commands in a Makefile, settings in a config file, the
  folder layout. Write down what it cannot find by looking: an unwritten convention, the reason behind a
  choice, a trap.
- **List every rule file in `CODING_STANDARDS.md`.** The reviewer gets a diff, so rules behind a pointer,
  a folder or a path may never load for it.
- **An `@import` saves nothing.** The imported file is loaded in full at the start, like the file that
  imports it.
- **A folder file is named for the agents you use.** For Claude Code alone, `CLAUDE.md`. With other agents
  too, put the text in `AGENTS.md` and add a one-line `CLAUDE.md` next to it containing `@AGENTS.md`.
- **With more than one agent, keep the text out of `.claude/rules/`.** Use it only for a short pointer to a
  rule that lives in `AGENTS.md`, a doc or a skill.
