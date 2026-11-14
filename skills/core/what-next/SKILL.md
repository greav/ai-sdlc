---
name: what-next
description: >-
  Tell the user which step of the ai-sdlc flow comes next: the command to type, the prompt to give it and
  whether to start a new session first, worked out from this conversation, the branch and the files in
  `.scratch/`. Use when the user asks what to do next, how to go on, which command or prompt follows the
  one just run, or seems unsure between stages of the flow.
---

# The next step of the flow

Answer with the next step; do not take it. Most of the flow's commands only run when the user types them,
and many steps must start in a new session, which only the user can open.

## 1. Look

- **This conversation.** Which flow command ran here last and how it ended: an interview that settled one
  piece of work or several, a spec written, tickets approved, a ticket built, a review with findings left.
  Nothing ran yet: what the user wants to do.
- **The branch.** The current one and the default one. A feature branch is `<type>/<slug>`, and its work's
  folder, if it has one, is `.scratch/<slug>/`.
- **The work's folder.** Which of `map.md`, `spec.md`, `PLAN.md` exist. In `PLAN.md`: each ticket's
  status, the `Branch:` line, and Notes marked `Open:`. In `map.md`: whether questions are still open.
- **Git.** Uncommitted changes, commits ahead of the default branch, and the branch's PR on the hosting
  service: none, open or merged.
- **The project.** `docs/agents/issue-tracker.md` missing means the flow is not set up. Whether there is
  any product code yet, beyond the files the setup wrote. In `.scratch/backlog/BACKLOG.md`, if there is
  one, the next piece of work is the first `high` row not taken; with no `high` row, the first `—` row.

## 2. Decide

Take the first row that fits. What happened in this conversation outranks the files: they lag behind it.

**After a command in this conversation**

| What just happened                                                  | Next                                                                                                    |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `/setup-ai-sdlc` finished                                           | what its last message names: a restart with `claude -c`, `/setup-matt-pocock-skills`, `/setup-ai-sdlc` again. Once it has written the project files: the row for a project with no code yet, or the route table |
| `/grill-with-docs` settled one piece of work                        | Short route, same session: `/implement on a new branch <type>/<slug>`                                   |
| `/grill-with-docs` settled several pieces, each testable on its own | Full route, same session: `/to-spec`                                                                    |
| the interview outgrew the session, or kept needing a prototype      | `/handoff the next session charts a /wayfinder map`, move the file into `.scratch/`, `/clear`, then `/wayfinder @.scratch/<file>` |
| `/to-spec` wrote the spec                                           | same session: `/to-tickets and propose a model for each ticket, then write PLAN.md`                     |
| `/to-tickets` wrote `PLAN.md`                                       | `/clear`, then the rows for a plan below: the first build step creates the branch                       |
| `/wayfinder` wrote or advanced the map                              | `/clear`, then the row for a map below                                                                  |
| `/implement` committed a ticket of a plan                           | `/clear`, then the rows for a plan below                                                                |
| `/implement` finished the Short route, or `/diagnosing-bugs` a fix  | a new session: `/code-review <default-branch>`                                                          |
| `/improve-codebase-architecture` ended its interview                | same session: `/implement on a new branch refactor/<slug>` for one piece, or `/to-spec` for several      |
| `/code-review` reported findings                                    | same session: `Fix the findings that are not mine to decide; list the rest`. If they were real problems, `/retro` after the fixes |
| the session searched long, lacked information or went badly         | `/retro` here, before `/clear`                                                                          |
| a test fails and the agent cannot say why after a try or two        | `/diagnosing-bugs` in this session                                                                      |

**From the files, in a new session**

| What the files show                                           | Next                                                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| no `docs/agents/issue-tracker.md`                             | `/setup-ai-sdlc`; if the flow's skills are installed already, `/setup-matt-pocock-skills` (choose **Local markdown**), then `/setup-ai-sdlc` again |
| no product code yet: only what the setup wrote                | `/grill-with-docs <what the project is for, who uses it, what its first version must do>`; when the stack is still open and needs comparing, `/research <which stack fits …>` first |
| default branch, nothing in progress                           | the next backlog item, `/grill-with-docs @.scratch/backlog/<slug>.md`, or the route table below |
| a map with open questions                                     | `/wayfinder @.scratch/<slug>/map.md`                                                        |
| a map with no open question and no spec                       | `/to-spec @.scratch/<slug>/map.md`                                                          |
| a spec and no `PLAN.md`                                       | `/to-tickets @.scratch/<slug>/spec.md and propose a model for each ticket, then write PLAN.md` |
| Notes marked `Open:`                                          | answer them first, in the session that asked if it is still open; have the answers written into `PLAN.md` |
| a ticket `in-progress` waiting for the user's own check       | the check: a real device, a permission; then tell the agent the result                     |
| tickets still `todo`                                          | `/implement the next ticket from @.scratch/<slug>/PLAN.md on the branch named in it and update the plan; if that branch does not exist, create it from the branch the work will be merged into and commit GLOSSARY.md and docs/adr/ on it unless git ignores them`, or the one-run prompt below when every ticket is `todo` |
| the plan's branch is checked out in another worktree          | `/ship` in a session opened in that worktree; or `git worktree remove <path>`, then `git switch <branch>` in the main working tree and the row below |
| every ticket `done`                                           | `/code-review <default-branch>, spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md` — or `/ship` if the review already ran |
| a feature branch with commits and no folder (Short, Bug)      | `/code-review <default-branch>` — or `/ship` if the review already ran                     |
| an open PR                                                    | merge it: a squash merge, or a merge commit for a branch built by `/implement-spec`        |
| a merged PR, the branch still here                            | `/cleanup`                                                                                 |

Whether a review already ran is not in the files. Ask, or give both steps with the condition for each.

**Choosing a route** when the user has only an idea:

| The task is…                                                 | Next                                                                     |
| ------------------------------------------------------------ | ------------------------------------------------------------------------ |
| a small fix that fits one sentence                           | just ask the agent; no command                                           |
| a bug nobody can explain                                     | `Create the branch fix/<slug>`, then `/diagnosing-bugs <what you did, what you expected, what happened>` |
| code that works but is hard to change                        | `/improve-codebase-architecture <the area>`                              |
| needs a fact first: what an API allows, whether an idea works | `/research <the question>` or `/prototype <the question>`, then the interview |
| anything else                                                | `/grill-with-docs <what you want, not how to build it>`                  |

**The one-run prompt**, for a plan that is large but not critical:

```
/implement-spec @.scratch/<slug>/spec.md
Work on the branch named in @.scratch/<slug>/PLAN.md, not a new one. If it does not exist, fetch, create it from the branch the work will be merged into and commit GLOSSARY.md and docs/adr/ on it unless git ignores them.
Keep the plan up to date yourself. Leave the criteria only I can check unticked and list them at the end; they do not block the next ticket.
Run each implementer on the model PLAN.md gives its ticket, or on your own model if it gives none; resolve merge conflicts and run the final review on Opus.
Do not put ticket numbers in commit messages.
Final review: fix plain defects only, and list the findings that need my decision.
```

If another session works in this clone, add to it:

```
Create the branch in a new git worktree beside the repo; do not switch the main working tree.
Copy into it the files listed in .worktreeinclude, CLAUDE.local.md and .claude/skills/, if they exist.
```

Whether another session works there is not in the files: give the prompt with this addition and its
condition.

**A change wanted after the review**, in a new session:
`I just implemented @.scratch/<slug>/PLAN.md. One last change I need: <the change>. Note it in PLAN.md.`

## 3. Answer

- **One line on where the work stands**, from what you saw: the route, the stage, what is done.
- **Whether to `/clear` or open a new session first.**
- **What to type**, in a code block, ready to paste: the real slug, branch and paths in place of the
  placeholders. Leave a placeholder only for what only the user knows, such as what they want.
- **Two options at most**, each with the condition that picks it, when the state allows both.
- **The model comes first.** A review runs on Opus, `/implement-spec` too; `/implement` on the model
  `PLAN.md` gives the ticket. When the next step is one of these, put `/model <name>` before it.

Keep commands and prompts in English, as written above; the rest in the user's language.

- **Nothing after the command's name but a space.** `/to-tickets, then…` is not recognised as a command,
  and the skill does not load.
- **Name only installed skills.** Check `.claude/skills/`. A missing one means `/setup-ai-sdlc` has to run
  again; say so instead of naming the skill.
- **Uncommitted changes come first.** Name them before the next step: a new session does not see what was
  never written down or committed. Except `GLOSSARY.md` and `docs/adr/` while the plan's branch does not
  exist yet: the first build step commits them there.
