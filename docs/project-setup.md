# Project setup and updates

[Back to ai-sdlc](../README.md#reference)

Start with the [installation steps](../README.md#setting-up-a-project). See the [skill reference](skills.md) for the installed commands.

Choose `shared` for versioned project files or `personal` for local additions. Without a
mode, setup checks existing ownership and ignore rules and asks if unclear. It preserves
the project's skill layout, including projects where Claude Code holds the directories
and Codex uses relative links.

For local Markdown, setup reads the pinned upstream templates and prepares the tracker,
domain guidance and instruction pointers in one preview. Keep any external tracker rules.
Use `/setup-matt-pocock-skills` separately only if the installer identifies a gap requiring
manual configuration. Review its proposed writes before accepting.

If the Claude Code built-in `ship-local` conflicts with `/ship`, setup can offer a
project-only override in ignored `.claude/settings.local.json`. File checks alone cannot
confirm which command a running CLI will use.

## Files created or updated by setup

| What it sets up                | In a new project                          | In a project that already has instructions                          |
| ------------------------------ | ----------------------------------------- | ------------------------------------------------------------------- |
| agent instructions             | creates `CLAUDE.md` from a template       | adds missing branch, backlog, domain document and guidance rules |
| `CODING_STANDARDS.md`          | creates it                                | creates it, pointing at the project's own rules                     |
| `docs/agents/issue-tracker.md` | seeds local Markdown with plan and backlog rules | merges local sections while keeping tracker integrations |
| `docs/agents/domain.md` | adds domain documentation guidance | keeps equivalent project rules |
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
- Personal rules and tracker pointers go directly into `CLAUDE.local.md` beside team
  instructions. With only `AGENTS.md`, it imports that file. A project with no existing
  instructions gets an ignored `CLAUDE.md`. In Codex the ai-sdlc workflow skills
  explicitly read local rules. For direct builds, setup can offer a private
  `AGENTS.md` with the build rule where safe. If team instructions prevent this,
  use the full prompt from `what-next` so the executor loads `docs/agents/build.md`.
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
- Running upstream setup separately may write to team files. Use an isolated copy
  for manual configuration if necessary. Setup can offer to move a verified new,
  unstaged Agent skills block with your approval.

## Check the current installation

Run `/setup-ai-sdlc status` in Claude Code or `$setup-ai-sdlc status` in Codex CLI.
It checks the source, installed skills, CLI registrations, guides and worktree settings
for the current checkout without changing files. It reports what it cannot verify
locally, including versions without a trusted local copy. Run setup separately to
apply changes.

## Updating the skills later

Run `/setup-ai-sdlc` in the project. It prefers an explicit source, then the local
source of the global installer, then the project lockfile, then `greav/ai-sdlc`.
If the selected source is unavailable or the installer differs, resolve that first.
To refresh only the global installer, repeat the [installation command](../README.md#once-per-machine)
with the intended repository or absolute local path.

Review the proposed diffs. You can decline individual changes. Setup defers dependent
upgrades if the retained guides or skills would be incompatible. Matt's skills stay
at the pinned commit.
