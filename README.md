# ai-sdlc

Keep your main checkout available while an agent investigates a bug or builds a feature in
a separate Git worktree. The project installer combines this repository's skills with a
[pinned set from mattpocock/skills](docs/skills.md).

[Set up a project](#setting-up-a-project) · [Workflow details](docs/workflow.md) · [Reference](#reference)

## Start or resume one task

Use `/start` in Claude Code or `$start` in Codex CLI. Examples below use Claude Code syntax.
Only you can invoke it. **Ask “what next?” for a read-only recommendation** or call
`/what-next` directly. You can still use specialist skills on their own.

| Route | Example | What happens |
| --- | --- | --- |
| Direct | `/start Fix the typo in the login label` | Isolate, check and commit a clear low-risk edit. No plan needed. |
| Bug | `/start B287 diagnosis only` | Save findings and stop before a fix. Ask explicitly to fix the bug to include a regression test and repair. |
| Short | `/start Add the approved export filter` | Resolve remaining questions and offer a manual `/implement` prompt for one ready change. |
| Full | `/start @.scratch/export/PLAN.md` | Resume the approved plan. Run `/implement` per ticket or use the supplied `/implement-spec` prompt for isolated parallel work. |

Use `/start next` for the first eligible backlog item, or supply an issue key, URL, spec,
ticket or investigation. A bare reference to an unexplained bug stops after diagnosis.
`--auto` allows continuation after investigation within your scope. Manual commands,
tracker approvals and publication still require your action.

### Moving between sessions

Start in the main checkout if that's where the skills are installed. Follow the proposed
directory switch or relaunch command if the CLI cannot move the current session. Open a
fresh session in the prepared worktree for implementation. Check the root and branch
before editing. Paste the supplied prompt there without a second start.

After a pause use `/start B287` or the same plan path. The agent checks the existing branch,
worktree, findings and PR. Claims and plans live in shared `.scratch/` with a stable folder
per task. One task covers one repository. External issues use the project's integration.
An issue alone creates no backlog item. If lookup fails, gated work waits for verification.

### Review, ship and clean up

1. Review the committed changes against the actual target in a fresh session when required.
   An earlier review may have missed uncommitted changes.
2. Run `/ship` from the feature worktree to check and push the change and create or update its PR.
   Merge it yourself according to project rules.
3. From the main checkout run `/cleanup B287` or specify the task slug. Inspect the preview.
   Only confirmed removals for that verified merged task proceed. Declining keeps the work.

Customize commands and prompts in `docs/agents/routing.md`. Both start and what-next read
this project file. Decline an installer diff to retain your edits.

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
1. If the project had no `.claude/skills/` folder before, restart Claude Code: exit and run `claude -c`.
   A session does not see skills in a folder created after it started.
1. `/setup-matt-pocock-skills`. When it asks where issues live, choose **Local markdown**. It writes
   `docs/agents/` and adds an `## Agent skills` block to the project's instructions: `CLAUDE.md`, or
   `AGENTS.md` when `CLAUDE.md` only imports it.
1. `/setup-ai-sdlc` again. It shows what it would write into the project and writes after you confirm.
1. In a new project with no code yet, start with
   `/grill-with-docs <what the project is for, who uses it, what its first version must do>`. The
   interview records the stack and the architecture as ADRs. When the stack is still open and needs
   comparing, run `/research <which stack fits …>` first.

## Reference

- [Workflow details](docs/workflow.md) — specialist commands, design, tickets and follow-up work.
- [CLI acceptance results](docs/start-verification.md) — tested journeys and outstanding checks.

- [Skills](docs/skills.md) — which skills require a manual start, which the agent can invoke and how they work together.
- [Project setup and updates](docs/project-setup.md) — generated files, [file lifetimes](docs/project-setup.md#file-lifetimes-in-a-shared-project), personal setup and updates.
- [Project instructions](docs/project-instructions.md) — when to split rules out of `CLAUDE.md` or `AGENTS.md`.
- [Local tools](docs/tools.md) — status lines, Claude Code profiles and hooks.
- [Maintaining ai-sdlc](docs/maintaining-ai-sdlc.md) — where to add skills and practices and how to update the pinned version.
