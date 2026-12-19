# ai-sdlc

Choose how to begin each task. You can call skills directly or use `/start` to prepare
a separate Git worktree. Both workflows use the same [project skills](docs/skills.md).

[Set up a project](#setting-up-a-project) · [Workflow details](docs/workflow.md) · [Reference](#reference)

Examples use Claude Code syntax. In Codex CLI use `$start`, `$implement`, and so on.
Ask “what next?” for a read-only recommendation at any stage.

## Call skills directly

- **Short** — Run `/grill-with-docs` and then `/implement` in the same session.
- **Full** — Follow `/grill-with-docs` with `/to-spec` and `/to-tickets`. In a fresh session,
  run `/implement` per ticket or `/implement-spec` for a parallel build.

You can work in your current checkout without running `/start`.
Use `/worktree` to prepare or switch checkouts without starting a task.
[Manual workflow and ready-to-use prompts](docs/workflow.md#manual-workflow)

## Start or resume one task

Use `/start` when you want to keep the main checkout free for other work.
Only you can invoke it.

| Route | Example | What happens |
| --- | --- | --- |
| Direct | `/start Fix the typo in the login label` | Isolate, check and commit a clear low-risk edit. No plan needed. |
| Bug | `/start B287 diagnosis only` | Save findings and stop before a fix. Ask explicitly to fix the bug to include a regression test and repair. |
| Short | `/start Add the approved export filter` | Resolve remaining questions and offer a manual `/implement` prompt for one ready change. |
| Full | `/start @.scratch/export/PLAN.md` | Resume the approved plan. Run `/implement` per ticket or use the supplied `/implement-spec` prompt for isolated parallel work. |

`/start next` recommends a backlog item without starting it. Resume a task by ID or slug.
[Worktree setup, handoff and resumption](docs/workflow.md#isolated-workflow-with-start)

## Setting up a project

### Once per machine

```
npx skills@latest add greav/ai-sdlc -g -a claude-code -a codex --skill setup-ai-sdlc
```

This installs one skill, `/setup-ai-sdlc`, for every project on the machine. It installs everything else
itself.

### In each project

If the team does not use this flow, choose [personal setup](docs/project-setup.md#keeping-the-flow-to-yourself)
to keep the files local.

1. `/setup-ai-sdlc`. It looks at the project, asks what it cannot tell, and after you confirm installs the
   flow's skills into the project. Then it stops and tells you the next step.
1. `/setup-matt-pocock-skills`. Choose **Local markdown** for internal tickets and keep any
   existing external tracker integration. Restart your CLI only if it cannot find the installed skill.
1. `/setup-ai-sdlc` again. It shows what it would write into the project and writes after you confirm.
1. In a new project with no code yet, start with
   `/grill-with-docs <what the project is for, who uses it, what its first version must do>`. The
   interview records the stack and the architecture as ADRs. When the stack is still open and needs
   comparing, run `/research <which stack fits …>` first.

## Reference

- [Workflow details](docs/workflow.md) — specialist commands, design, tickets and follow-up work.
- [Skills](docs/skills.md) — which skills require a manual start, which the agent can invoke and how they work together.
- [Project setup and updates](docs/project-setup.md) — generated files, [file lifetimes](docs/project-setup.md#file-lifetimes-in-a-shared-project), personal setup and updates.
- [Project instructions](docs/project-instructions.md) — when to split rules out of `CLAUDE.md` or `AGENTS.md`.
- [Local tools](docs/tools.md) — status lines, Claude Code profiles and hooks.
- [Maintaining ai-sdlc](docs/maintaining-ai-sdlc.md) — where to add skills and practices and how to update the pinned version.
