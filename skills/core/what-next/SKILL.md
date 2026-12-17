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
- **Git.** Check the working tree and PR status. When needed, resolve `<target-branch>` from the PR base, the user's
  stated target, plan Notes or project rules. For a stacked PR use its immediate base. If unclear or
  conflicting, ask. Compare commits against the target and use its actual name in review commands.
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
| `/diagnosing-bugs` fixed a standalone bug and verified the original scenario, fix still uncommitted | same session: `Run the project's required checks. If they pass, commit only the changes for this fix. Explain the root cause in the commit message.` |
| Short change or standalone Bug fix committed | new session: `/code-review <target-branch>`. Skip review for a trivial change and use `/ship`. |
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
| a merged PR, the branch still here | `/cleanup` |
| the plan's branch is checked out in another worktree | continue in that worktree and apply the matching row below |
| a ticket `in-progress` waiting for the user's own check and no ready tickets | do the check and tell the agent the result |
| tickets still `todo`                                          | `/implement the next ticket from @.scratch/<slug>/PLAN.md on the branch named in it and update the plan; if that branch does not exist, create it from the branch the work will be merged into and commit GLOSSARY.md and docs/adr/ on it unless git ignores them`, or the one-run prompt below when every ticket is `todo` |
| an open PR with all work finished and reviewed | follow the project's merge policy once the PR is ready and required checks pass |
| every ticket `done`                                           | `/code-review <target-branch> spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md` — or `/ship` if the review already ran |
| a feature branch with commits and no folder (Short, Bug)      | `/code-review <target-branch>` — or `/ship` if the review already ran                     |

If a PR already exists, update it instead of opening a second one.
Count a review only if it covered the changes being shipped. The pinned `/implement` calls `code-review`
before committing, and `git diff <base>...HEAD` misses uncommitted work. If unsure, ask or give both steps
with the condition for each. For a standalone bug with an uncommitted fix, finish the checks and commit
before suggesting review. For a bug found inside a ticket, resume that ticket instead.

**Choosing a route** when the user has only an idea:

| The task is…                                                 | Next                                                                     |
| ------------------------------------------------------------ | ------------------------------------------------------------------------ |
| a small fix that fits one sentence                           | just ask the agent; no command                                           |
| a bug nobody can explain                                     | `Create the branch fix/<slug>`, then `/diagnosing-bugs <what you did, what you expected, what happened>` |
| code that works but is hard to change                        | `/improve-codebase-architecture <the area>`                              |
| needs a fact first: what an API allows, whether an idea works | `/research <the question>` or `/prototype <the question>`, then the interview |
| anything else                                                | `/grill-with-docs <what you want, not how to build it>`                  |

**The one-run prompt**, for independent tickets. Prefer one at a time for critical or overlapping work.

```
/implement-spec @.scratch/<slug>/spec.md
Use the branch in @.scratch/<slug>/PLAN.md as the integration branch.
If missing, fetch <target-branch> and create the plan branch from its latest tip.
On creation, commit this feature's GLOSSARY.md and docs/adr/ changes unless private or ignored.
Record the target branch in Notes. Keep local ticket numbers out of commit messages.
Run independent tickets in parallel and serialize overlapping edits.
Use each ticket's assigned model, falling back to your own.
Verify each worker can access the project instructions, skills, tickets and domain docs.
Update PLAN.md as tickets start and merge. Leave manual checks unticked and their tickets in progress.
Continue work that waits only on those checks. List outstanding checks at the end.
Use Opus for merge conflicts and the final review against <target-branch>.
Fix only clear defects. List findings that require my decision.
```

If another session uses the checkout, append the following. If unsure, show it as a conditional addition.

```
Use a separate git worktree without switching the current checkout.
Follow the project's worktree setup rules and preserve local-only files.
```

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

- Separate a command from its arguments with a space.
- **Name only installed skills.** Check `.claude/skills/`. A missing one means `/setup-ai-sdlc` has to run
  again; say so instead of naming the skill.
- **Uncommitted changes come first.** Name them before the next step: a new session does not see what was
  never written down or committed. Except `GLOSSARY.md` and `docs/adr/` while the plan's branch does not
  exist yet: the first build step commits them there.
