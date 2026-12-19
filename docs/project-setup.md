# Project setup and updates

[Back to ai-sdlc](../README.md#reference)

Start with the [installation steps](../README.md#setting-up-a-project). See the [skill reference](skills.md) for the installed commands.

On a fresh install, check for skills in `.agents/skills/` and links to them in
`.claude/skills/`. Existing projects may use a different layout. Setup checks both locations.

Setup checks the tracker instructions, domain documentation rules and the agent instructions
that point to them. Existing equivalents count. If only part of the configuration is missing,
review the proposed repairs and keep project-specific rules.

## Files created or updated by setup

| What it sets up                | In a new project                          | In a project that already has instructions                          |
| ------------------------------ | ----------------------------------------- | ------------------------------------------------------------------- |
| agent instructions             | creates `CLAUDE.md` from a template       | adds missing branch, backlog, domain document and guidance rules |
| `CODING_STANDARDS.md`          | creates it                                | creates it, pointing at the project's own rules                     |
| `docs/agents/issue-tracker.md` | appends the `PLAN.md` and backlog formats | the same                                                            |
| `docs/agents/routing.md` | installs stage choices and commands | offers a diff and preserves declined changes |
| `docs/agents/build.md` | installs implementation rules | offers a diff and preserves declined changes |
| `.gitignore`                   | adds `.scratch/`                          | the same; when the flow is personal, `.git/info/exclude` instead    |

When upgrading from `build-prompts.md`, review local additions in the proposed `build.md`
before adopting the new routing guide. Setup keeps the old file for existing references.

Afterwards it tells you what is left for you: placeholders to fill in a new `CLAUDE.md`, or instructions
that do not name the checks required before a change is done (`/ship` runs what they name).

Two things depend on the kind of project, and the skill asks when it cannot tell:

- **Python**: it adds a `## Tooling` section telling the agent to use `uv`, unless the project already
  uses another tool.
- **Python built as ports and adapters**: a new `CLAUDE.md` also gets the architecture sections — layers,
  ports, naming, errors. Any other new project gets a `## Structure` placeholder for you to fill in.

`CLAUDE.md` is for the agent writing code. `CODING_STANDARDS.md` is for the agent reviewing it: it points
at the same rules, so they are checked even if nobody invoked the skill while writing.

## Shared project layout

```
CLAUDE.md or AGENTS.md           rules for writing code, plus the Agent skills block
CODING_STANDARDS.md              pointers for the reviewer
.gitignore                       contains .scratch/
skills-lock.json                 written by the installer: which skills are installed, and from where
.agents/skills/                  project skills for Codex CLI
.claude/skills/                  Claude Code skills, including links to the shared installation
docs/agents/routing.md           project routes for start and what-next
docs/agents/build.md             shared rules for implement and implement-spec
docs/agents/issue-tracker.md     how tickets are tracked, with the PLAN.md and backlog formats at the end
docs/agents/domain.md            how the skills use the glossary and ADRs
```

## File lifetimes in a shared project

| Lives as long as | Files                                                                          | Where                               |
| ---------------- | ------------------------------------------------------------------------------ | ----------------------------------- |
| the feature      | `investigation.md`, `spec.md`, `PLAN.md`, tickets                                                  | `.scratch/<slug>/`, ignored by git  |
| until resolved   | backlog items, `BACKLOG.md`                                                    | `.scratch/backlog/`, ignored by git |
| the project      | `CLAUDE.md`, `CODING_STANDARDS.md`, `GLOSSARY.md`, `docs/adr/`, `docs/agents/` | the project's git                   |
| this repository  | skills, practices                                                              | here                                |

Before a feature's files are deleted, anything still worth knowing moves to a longer-lived file: a new term goes to
`GLOSSARY.md`, a decision that must not be undone goes to an ADR, work left for later goes to the
backlog. `/ship` checks this for you.

An ADR is one short paragraph, written only for a decision that is hard to reverse, surprising without
context, and a real trade-off. The `domain-modeling` skill writes it, in its own format.

## Keeping the flow to yourself

Choose **personal** in `/setup-ai-sdlc` to keep the flow local to your clone. The agent can read
skills and instructions from disk without adding them to version control.

- **Files are hidden through `.git/info/exclude`, not `.gitignore`.** It works the same way, but it is not
  committed, so nobody else sees it. In mixed directories setup excludes individual personal
  paths. A rule like `/.claude/skills/start` covers both a directory and a symlink.
- Setup checks both skill locations before installation and skips conflicting names. It
  preserves tracked team skills and the team lockfile. Before reporting success it checks
  the installed links and compares Git changes with the state before setup.
- **The rules go into `CLAUDE.local.md`**, which Claude Code loads next to `CLAUDE.md` and keeps out of
  git: the branch and backlog rules, the guidance-skill lines, and the `## Agent skills` block, which the
  setup moves out of the shared file after `/setup-matt-pocock-skills` writes it there. There is no
  `AGENTS.local.md`: with only `AGENTS.md`, `CLAUDE.local.md` starts with the line `@AGENTS.md`.
- **Prepare each checkout.** Use `/worktree setup` for an existing linked checkout and `/worktree check` to verify it. The [helper](../skills/core/worktree/scripts/README.md) honors
  configured links and shares scratch, individual personal skills, glossary and standards.
  It links fully personal `docs/adr/` and `docs/agents/` directories so new files survive cleanup.
  In mixed directories it links personal files individually and keeps the branch’s tracked files.
- Setup leaves `.worktreeinclude` unchanged. Existing copy rules still apply unless a configured
  link takes precedence. Reconcile edited copies before cleanup. To use shared links in new
  worktrees, remove unwanted copy rules for personal documents.
- During parallel builds workers send glossary and ADR proposals to their coordinator. Across
  features, re-read shared files and check ADR numbers before writing. These checks reduce
  collisions but do not lock files.

What this costs:

- No history of the glossary, the ADRs or the rules. A fresh clone or another machine needs the setup
  again, and `git clean -x` removes all of it.
- Re-running `/setup-matt-pocock-skills` writes the `## Agent skills` block into the shared file again.
  Run `/setup-ai-sdlc` after it to move the block back.

## Updating the skills later

```
npx skills update -g    # /setup-ai-sdlc itself, first
/setup-ai-sdlc          # then in each project
```

- In a project, `/setup-ai-sdlc` compares the skills from this repository with the repository and
  reinstalls the ones that changed. It also shows how each section it wrote earlier differs from the
  current template, as a diff per section, and replaces only the ones you accept. It cannot tell your own
  edit of a line from a change in the flow, so read each diff before you accept it.
- If `/setup-ai-sdlc` itself is older than this repository, it says so and stops: update it first.
- The skills from mattpocock/skills stay at their pinned commit; `update` does not move them.
- `npx skills update -g` does not update a skill installed from a local folder: run its `add` command
  again.
- Run `/setup-ai-sdlc` again also after re-running `/setup-matt-pocock-skills` or when the project needs
  another guidance skill.
