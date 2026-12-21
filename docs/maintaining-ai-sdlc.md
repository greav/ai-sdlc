# Maintaining ai-sdlc

[Back to ai-sdlc](../README.md#reference)

## Where a new file goes

To decide where a new file goes in this repository, ask **when the agent needs it**, not what it is about.

| When it is needed                              | Put it in                                  | Why                                                                           |
| ---------------------------------------------- | ------------------------------------------ | ----------------------------------------------------------------------------- |
| on every request                               | `CLAUDE.template.md` in `setup-ai-sdlc`    | it ends up in `CLAUDE.md`, which is always loaded: keep it short              |
| whenever a certain kind of work comes up       | `skills/<kind>/<name>/`                    | only its description is always loaded; the rest loads when the work comes up  |
| once per project, to be written into it        | `templates/` in `setup-ai-sdlc`            | `/setup-ai-sdlc` writes it into the project; the copy belongs to the project  |
| when a decision in its area has to be made     | `practices/`                               | options and trade-offs useful in more than one project; copied in when needed |
| never by the agent: it is for a person to read | the project's own `docs/`                  | it explains and records; nothing acts on it                                   |

If a document fits two rows, split it into two files, one for each row.

## Skill layout

Each skill is a directory:

- `SKILL.md` — required. The description that triggers the skill, then steps or rules in imperative form.
  It loads every time the skill fires, so keep it short.
- `reference.md` — optional. Why the rules hold: the reasoning, the trade-offs, the sources. Add it when
  that reasoning would bloat `SKILL.md`; it is read only when someone needs to know *why*. The guidance
  skills have one; `ship` and `cleanup` do not.
- Other files — optional. Whatever the skill reads or copies while it runs: `setup-ai-sdlc` carries a
  `templates/` folder with the files it writes into a project.

Skills come in two kinds, one folder each, split the way mattpocock/skills splits them:

- **Core skills** (`skills/core/`) implement the workflow. Install `setup-ai-sdlc` globally
  and `start`, `worktree`, `what-next`, `task-status`, `ship` and `cleanup` per project. Keep `start` manual in both
  CLIs. Install `worktree` with its [helper](../skills/core/worktree/scripts/README.md) before updating `start`.
  Edit the [routing template](../skills/core/setup-ai-sdlc/templates/routing.md) for shared
  choices and short prompts used by start and what-next. The executor reads the installed
  [build guide](../skills/core/setup-ai-sdlc/templates/build.md). Keep critical checkout
  and publication limits in the prompt when changing either template.
- **Guidance skills** (`skills/guidance/`) are rules for a kind of code — `sql-persistence`,
  `http-integration`. The agent loads them itself when the code fits; they hold no workflow, because the
  code they govern is written inside `/implement`'s. A project gets the ones its code needs. Both assume
  a project built as ports and adapters and use its port names — repository, reader, gateway.
  `/setup-ai-sdlc` writes those sections only into a new Python project built that way; any other project
  must define them in its own instructions.

A rule goes in `guidance/` even when every project would want it; `core/` holds only the flow's steps.
The folders exist only here: in a project, skills sit flat in `.claude/skills/` and `.agents/skills/`.

Write the description for the situation, not for the request. A core skill triggers on what the user
asks for; a guidance skill triggers on the shape of the code being written or reviewed ("a port whose
adapter makes network calls"). Guidance skills are the ones that get forgotten, so their descriptions name
the code, not the intent — and `CLAUDE.md` and `CODING_STANDARDS.md` point at them as well.

### When to add a guidance skill

Add one when all three are true:

- **The rules are for a kind of code**, such as database access or calls to a remote API, not for one
  project.
- **You want the same rules in every project, kept in one place.** This is what a skill gives over a file
  in a project's `docs/agents/`: it installs and updates with one command.
- **A reviewer could point at a violation in a diff.** A choice between options that is made once is a
  practice, not a rule.

Rules that belong to one project stay in that project: see [Splitting a project's instructions](project-instructions.md).

### How to add one

1. Create `skills/guidance/<name>/SKILL.md`. The description names the code the rules apply to. The body
   is the rules in imperative form, each with what goes wrong when it is broken.
1. Add `reference.md` if the rules need their reasoning written down.
1. Add a line for the skill to both templates in `skills/core/setup-ai-sdlc/templates/`: the Guidance
   skills section of `CLAUDE.template.md` and the pointer list of `CODING_STANDARDS.template.md`. The
   first is how the agent writing code finds the skill, the second is how the reviewer does.
1. Add it to the ai-sdlc list in `skills/core/setup-ai-sdlc/SKILL.md`, with the kind of project that
   needs it.
1. In each project that needs it: run `/setup-ai-sdlc` again. It installs the skill and adds its lines.

## Practices

`practices/` holds what is worth knowing before making a decision in some area — the options, what each
costs, the traps, what was measured — written so it can serve more than one project. A draft stays in the
project it came from; a document comes here once it has been generalised.

The folder is flat. A file's name starts with its area — `persistence-`, `http-`, `packaging-` — so
sorting groups an area together without a directory per area; add one only once an area outgrows a few
files.

What a project chose does not belong here: that is the project's ADR. When a decision comes up, copy the
practice into the project's `docs/`, adapt it, and let the ADR link to that copy.

## Moving to a new version of mattpocock/skills

1. Check that three things still hold in the new version: tickets live in `.scratch/<slug>/`,
   `/implement` neither creates a branch nor closes a ticket, and `/code-review` finds the spec in
   `.scratch/` and the standards in `CODING_STANDARDS.md`. Prefer a release tag to a commit.
1. Update the single `mattpocock/skills#<revision>` pin in
   [setup-ai-sdlc](../skills/core/setup-ai-sdlc/SKILL.md).
1. In the [skill reference](skills.md), link to the same tag or commit and record the date
   you checked the workflow and the release version. If the commit includes changes after
   that release, say so. Check the skill counts, invocation modes and dependencies. Commit and push.
1. Check [bootstrap](../skills/core/setup-ai-sdlc/references/bootstrap.md) against the
   upstream setup block and templates. Test fresh setup and repeat upgrades in shared and
   personal projects, including a tracked team lockfile and reversed skill links.
1. Refresh the global installer using the [installation command](../README.md#once-per-machine)
   with the intended source. Run `/setup-ai-sdlc` in each project. Review upstream migration
   instructions before any separate manual setup.
