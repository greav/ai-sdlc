---
name: setup-ai-sdlc
description: >-
  Set up a project for the ai-sdlc flow, or bring it up to date: install the flow's skills from
  mattpocock/skills, at the version the flow was checked against, and from ai-sdlc; then add the branch,
  backlog and guidance-skill rules to the agent instructions, create CODING_STANDARDS.md for the
  reviewer, add the PLAN.md and backlog formats to the issue-tracker doc and ignore `.scratch/` — or, when
  the flow is the user's alone, keep all of its files out of git. Installed once per machine; run it in a
  project as often as needed.
disable-model-invocation: true
---

# Set up the ai-sdlc flow

Look at the project, show what you would change, wait for a yes, then act. Add what is missing, and offer
to bring up to date what an earlier version of the flow installed or wrote; leave the project's own text
alone. Running this twice with the same answers must change nothing the second time.

Show skill commands in the active CLI's syntax (`/name` in Claude Code, `$name` in Codex CLI).
Only the user invokes either setup skill.

The project files come from `templates/`: [CLAUDE.template.md](./templates/CLAUDE.template.md),
[CODING_STANDARDS.template.md](./templates/CODING_STANDARDS.template.md),
[routing.md](./templates/routing.md), [build.md](./templates/build.md), [plan-format.md](./templates/plan-format.md), [backlog-format.md](./templates/backlog-format.md) and, for
a Python project only,
[python.md](./templates/python.md) and
[python-ports-and-adapters.md](./templates/python-ports-and-adapters.md).

## The skills

**From mattpocock/skills, pinned to `49dd158d1076134a641b33efb035946536778336`** — the version the flow
was checked against. Install every one: the skills the user types call the others.

```
setup-matt-pocock-skills  wayfinder  grill-with-docs  to-spec  to-tickets  implement  implement-spec
code-review  diagnosing-bugs  improve-codebase-architecture  retro  handoff  wait-what  grilling
domain-modeling  tdd  codebase-design  research  prototype  pr  writing-for-agents
```

**From ai-sdlc (`greav/ai-sdlc`):**

- `start`, `worktree`, `ship`, `cleanup`, `what-next` — always.
- `sql-persistence` — only in a project built as ports and adapters whose code talks to a database.
- `http-integration` — only in a project built as ports and adapters whose code calls a remote API.

Not `setup-ai-sdlc` itself: it is installed once per machine, globally.

The commands, with a `-s <name>` for each skill to install:

```
npx -y skills@latest add "mattpocock/skills#49dd158d1076134a641b33efb035946536778336" -y -a claude-code -a codex -s <name> …
npx -y skills@latest add greav/ai-sdlc -y -a claude-code -a codex -s <name> …
```

Install locally for Claude Code and Codex. Preserve existing project settings and additional
agent targets. Keep `start/agents/openai.yaml` and the entire `worktree/scripts/` directory.
The helper moved from start to the separate worktree skill.

When the user asks to install ai-sdlc from a local folder, or `skills-lock.json` already gives one as the
source of `ship`, put its path in place of `greav/ai-sdlc`.

## Shared or personal

The flow is **shared** when its files go into the project's git, and **personal** when the user may not
commit them: a team that does not use the flow, a repository that is not theirs. Claude Code reads skills
and instructions from disk whether git tracks them or not, so a personal flow works the same; git just
never sees it.

The mode is personal when `.git/info/exclude` names `.scratch/`, shared when `.gitignore` does. When
neither does, ask.

In personal mode:

- **Exclude only personal paths.** Resolve the local exclude file with
  `git rev-parse --git-path info/exclude` (also in linked worktrees). Append only missing
  rules, preserving existing entries. Use literal root-relative paths without a trailing slash
  so they match directories and symlinks, e.g. `/.agents/skills/start` and `/.claude/skills/start`.
  Check both the link and its actual destination inside the repository. For a linked root,
  check the root itself and its resolved paths. Never hide a shared root or unrelated files.
- Cover approved personal skill paths, `skills-lock.json`, `.scratch`, `docs/agents`,
  `CODING_STANDARDS.md`, `GLOSSARY.md`, `docs/adr`, `CLAUDE.local.md`, a personal
  `.worktreeinclude` and any new private `CLAUDE.md`. Skip tracked paths. In mixed directories
  exclude individual personal entries. Verify each with `git check-ignore -v` before writing
  and after creation. If exclusions cannot be applied safely, stop before installation.
- **Write the agent instructions into `CLAUDE.local.md`**, which Claude Code loads next to `CLAUDE.md`:
  the sections step 5 would add to the shared file go there. If the project has `AGENTS.md` and no
  `CLAUDE.md`, start `CLAUDE.local.md` with the line `@AGENTS.md`: once `CLAUDE.local.md` exists, Claude
  Code reads `AGENTS.md` only through it. A project with no instructions at all gets its `CLAUDE.md` from
  the template, hidden from git, and needs no `CLAUDE.local.md`.
- **Move the `## Agent skills` block.** `/setup-matt-pocock-skills` writes it into the shared `CLAUDE.md`
  or `AGENTS.md`. When git does not have it there yet — `git diff` shows it as added — move it unchanged
  to `CLAUDE.local.md`, replacing the copy already there. A block git already has belongs to the team:
  leave it.
- **Share personal documentation through the worktree helper.** Leave `.worktreeinclude` unchanged,
  including on upgrades. Report existing rules that copy personal documents and explain how to
  opt into links by removing those rules. Never copy `.scratch/`. Verify instructions, skills
  and assigned inputs in worker checkouts. Only the coordinator updates the plan and domain docs.
  Workers report progress and proposed changes.

## 1. Look

Read what is there; assume nothing.

- **Git.** Is the project a git repository. If not, stop: tell the user to run `git init` and start
  again.
- **The mode**, shared or personal, as above. Check whether Git tracks `skills-lock.json`.
- **Personal baseline.** Before writes record `git status --porcelain=v1 -z -uall`, staged
  and unstaged diffs and the tracked lockfile content if present. Record pre-existing edits
  and untracked files that planned writes or exclusions could affect. Keep snapshots private
  outside the repository. Do not print sensitive contents.
- **Installed skills.** Check both `.claude/skills/` and `.agents/skills/` for actual files
  and broken links. Follow links to compare contents. Distinguish a missing CLI entry from
  a missing skill. Preserve working project layouts and flag divergent copies before replacement.
  - In personal mode with a tracked `skills-lock.json`, the team lockfile cannot establish
    personal versions. For personal Matt skills, compare installed contents with a temporary
    snapshot of the pinned commit outside the project. Compare complete skill directories
    through their root links, including scripts and policies. Skip unchanged skills even
    without a lock entry. Report missing or differing skills for approval. If comparison
    fails, report an unknown version and defer replacement. Never replace tracked team skills.
  - Otherwise a Matt skill is current only if installed and its `skills-lock.json` source
    is mattpocock/skills with the pinned `ref`. Report missing or outdated skills.
- **The ai-sdlc source.** An ai-sdlc skill comes from `greav/ai-sdlc` or from a local folder: for the
  project's skills `skills-lock.json` says which, for this one the `source` that
  `npx -y skills@latest list -g --json` gives for `setup-ai-sdlc`. Make a shallow clone of the repository
  into a temporary folder outside the project; read a local folder as it is.
  - Compare this skill's own folder with `skills/core/setup-ai-sdlc/` in its source. If they differ, stop
    before anything else: this copy is out of date, and comparing the project with it would propose
    going back. Tell the user to update it — `npx skills update -g`, or its `add` command again when it
    was installed from a folder — and to run `/setup-ai-sdlc` again.
  - Compare each installed ai-sdlc skill with its folder in its source, under `skills/core/` or
    `skills/guidance/`. One that differs is not current.
- **A project copy of `setup-ai-sdlc`.** If `.claude/skills/setup-ai-sdlc/` exists, it is a leftover
  from before this skill was installed globally.
- **Matt's setup.** Check three things independently:
  - `docs/agents/issue-tracker.md` describes where work lives and how to use the tracker.
  - `docs/agents/domain.md` or equivalent rules explain the domain document layout.
  - `## Agent skills` or equivalent instructions direct agents to those rules.
  Recognize project-specific alternatives. Report gaps separately from missing ai-sdlc
  sections. Preserve external integrations and user edits. Use step 4 for missing prerequisites.
- **Agent instructions.** `CLAUDE.md`, `AGENTS.md` and `CLAUDE.local.md` at the project root, and any file
  one of them imports. Do they say how branches are named, and where work found outside the plan goes? Do they name
  the checks required before a change is done?
- **The language.** Is this a Python project: a `pyproject.toml`, Python sources, or instructions that say
  so. If it is, which tool installs its dependencies and runs its commands, by its lock file or by what
  the instructions name. Is it built as ports and adapters, and does its code talk to a database or call
  a remote API.
- **Other files that hold rules.** Docs the instructions name as the place for a rule, such as a testing
  or contract-testing doc, and anything in `.claude/rules/`.
- **`CODING_STANDARDS.md`** at the project root.
- **`docs/agents/issue-tracker.md`.** Is the tracker local markdown, does it already have a
  `## Feature plan` section and a `## Backlog` section.
- **`.scratch/`.** Is it ignored by git. Check a path inside it, `git check-ignore -q .scratch/x`: the
  pattern `.scratch/` does not match the bare name while the folder does not exist yet. Check the other
  paths the same way.
- **In personal mode:** which paths `.git/info/exclude` lacks, which personal documents
  `.worktreeinclude` selects, and whether a `## Agent skills` block git does not have yet sits in the shared instructions.
- **What an earlier run wrote.** Render each template part the way step 5 would write it for this
  project, and compare it with the section under the same heading in the project:
  - in the agent instructions: `## Branches`, `## Backlog`, `## Domain document edits`,
    `## Guidance skills`, and in a Python project `## Tooling` and the sections of `python-ports-and-adapters.md`;
  - in `CODING_STANDARDS.md`: the paragraph above `## Where the rules are`;
  - in `docs/agents/issue-tracker.md`: `## Feature plan` and `## Backlog`.
  - compare `docs/agents/routing.md` and `docs/agents/build.md` with their respective
    templates, one whole-file diff per guide. For migration inspect `docs/agents/build-prompts.md`
    and its references. Carry project-specific rules into the proposed build guide.
    Keep the legacy file intact. Never overwrite an unrelated guide. In personal mode,
    report differences in tracked copies without proposing edits.

  A section that is the template's text with lines changed, added or removed was written by an earlier
  version of the flow, or edited since: note the difference. A section that says something else under
  the same heading is the project's own rule: leave it. Never compare a placeholder section.

## 2. Propose

First ask what step 1 left open, and only that. The list of changes depends on the answers.

- Is the flow shared or personal? Personal means: nothing of the flow is committed, the glossary and
  ADRs included, and on another machine the setup has to run again.
- Is this a Python project? An empty project cannot show it.
- Is it built as ports and adapters? Ask when `CLAUDE.md` is to be created from the template and the
  project is Python, or when it decides whether to install a guidance skill.
- Which guidance skills to install, when the code does not show whether it talks to a database or calls
  a remote API. Ask only on the run that first installs the flow's skills: on a later run, propose a
  guidance skill only when the code shows the need or the user asks for it.

Group open questions using the active CLI's question tool when available, otherwise ask in
plain text. Explain the choices and allow multiple guidance skills. Mark an option `(Recommended)`, and put
it first, only when something in the project supports it — say what in its line. With nothing to go
on, recommend nothing.

Then say what you found, and list each change you would make: the skills to install, the project copy
of `setup-ai-sdlc` to remove, and — when the tracker is usable — the text you would write into each file.
One list, one confirmation, in plain text. If no changes are needed, give any pending handoff
from step 4 or report that setup is current and stop.

Show each section that differs from its template as a diff, one per section, and let the user accept
each one separately. Say that you cannot tell which side changed: a line may be the user's own edit, and
taking the template's text would undo it.

## 3. Install

Only after the user confirms.

Before any install, update or removal, recheck each approved name in both roots, including
symlinked parents and resolved destinations. Check tracked paths and descendants against
Git, source and local edits. A lock entry alone cannot establish ownership. Reuse matching
skills. Repair a missing CLI link separately when safe. Never pass a colliding name to
`skills add` or `remove` in either root. Preserve team skills in personal mode and unrelated
skills in both modes. For foreign sources, divergent copies, broken links or uncertain
ownership, explain the conflict and defer that name. Proceed only with independent safe
names. Report any blocked prerequisites. Apply these rules to staged copies too.

Before any project writes in personal mode, check whether Git tracks `skills-lock.json`.
If the lockfile is tracked or direct installation would reverse the personal skill layout,
stage only approved additions and updates in an isolated temporary project
outside this repository. Use absolute paths for local sources. Inspect the staged result. Install only approved personal
skill directories into ignored destinations, preserving relative links between the two skill
roots and leaving no links into the temporary project. Never copy the temporary lockfile or
run add, update or remove against the real project in this case. Leave any project copy of
setup-ai-sdlc in place and report it. If safe staging or ownership is uncertain, stop before
writing to the project.

- In personal mode apply and verify the approved exclusions before installing any files.
- Install only approved missing or outdated skills that passed the ownership checks, in the order below.
  Never remove unrelated skills. Use the temporary project above for a tracked personal-mode lockfile.
- When migrating old build prompts, update start and what-next only after step 5 verifies
  both guides. If blocked or declined, keep the old skills and report any version mismatch.
- Install or repair worktree first. In both roots verify `worktree/SKILL.md` and
  `worktree/scripts/worktree.py` against the selected source before upgrading start,
  cleanup or their dependent guides. If unavailable, defer those upgrades. Preserve the
  existing real skill root and relative aliases. When staging for layout alone, merge
  only approved entries into a personal lockfile using the correct source paths.
- Verify both roots expose `start/SKILL.md` with `disable-model-invocation: true`,
  `start/agents/openai.yaml` with `policy.allow_implicit_invocation` false.
  Keep worktree and what-next available for implicit use. Report missing prerequisites.
- Only if ownership checks pass and the tracked-lockfile exception does not apply, remove an approved project copy of `setup-ai-sdlc` with `npx -y skills@latest remove setup-ai-sdlc -y`.

**Verify personal installs** after step 3, before any handoff or early exit after writes,
and again after step 5. Compare the index, working changes, untracked files and tracked
lockfile against the baseline. Account only for explicitly approved personal files now
ignored and an approved transfer of a newly added `## Agent skills` block. Verify no
unrelated file disappeared from status and no personal path leaked into it. Check that
both CLI entries for each installed skill resolve to the expected content with no broken
or temporary links. Report discrepancies as incomplete setup and stop. Never reset, restore,
stash or stage user changes to pass verification.

## 4. Hand over to Matt's setup

If the tracker document is missing or unusable, stop before step 5 and give the handoff below.
If only domain guidance or agent pointers are missing, offer targeted repair and continue
with independent updates. Never regenerate equivalent project rules or replace a working
external tracker. For upstream repair or first setup give these steps in the active CLI:

1. Invoke `/setup-matt-pocock-skills`. Restart the active CLI only if it cannot discover
   the installed skill. Check its entry first (`.claude/skills/` or `.agents/skills/`).
2. Recommend **Local markdown** for internal specs and implementation tickets. Keep existing
   external issue requirements, bindings and transitions. If already configured, ask Matt's
   setup to preserve them and fill only the identified gaps. In personal mode, if asked
   which file to create, choose the ignored `CLAUDE.md`. Review the proposed changes.
3. Run `/setup-ai-sdlc` again to finish project setup.

## 5. Write the project files

**Agent instructions**

In personal mode, what this part adds to an existing shared file goes into `CLAUDE.local.md` instead; see
"Shared or personal".

- Neither file exists: create `CLAUDE.md` from `templates/CLAUDE.template.md`. Keep in its
  `## Guidance skills` section only the lines for skills that are installed; drop the section if none is.
- A file that holds nothing but the `## Agent skills` block is a new project too:
  `/setup-matt-pocock-skills` has just created it. Build the rest from the template around that block,
  and leave the block itself untouched.
- The template's `## Structure` section is a placeholder for the user to describe the project's own
  layers and naming. In a Python project built as ports and adapters, write the sections of
  `templates/python-ports-and-adapters.md` in its place. In any other project leave the placeholder: do
  not invent a structure for the user.
- One exists: edit the file that holds the rules. That is `CLAUDE.md`, unless `CLAUDE.md` only imports
  another file, in which case edit the imported file. Add missing rules from `## Branches`,
  `## Backlog`, `## Domain document edits` and `## Guidance skills`. Apart from the Python section below,
  leave everything else as it is.
- The project already names its branches some other way — in its instructions or in a skill of its own:
  keep its rule. Add a `## Branches` section only if nothing says that a branch is `<type>/<slug>` and
  explains how to choose the initial slug. Keep existing scratch names stable.
- The project already says where work found outside the plan goes: keep its rule. Add the `## Backlog`
  section only if nothing does.
- A Python project whose instructions name no tool for installing and running: add the sections of
  `templates/python.md`, before `## Branches` in a file created from the template. A project that already
  uses another tool keeps it; add nothing.
- Never add a section named `## Agent skills`: `/setup-matt-pocock-skills` owns it and rewrites it.

**Sections an earlier version wrote**

- Replace each section the user accepted with the template's text, as rendered for this project, in
  place. Leave the sections the user declined as they are.

**`CODING_STANDARDS.md`**

- Missing: create it from `templates/CODING_STANDARDS.template.md`. Point at every file that holds the
  project's rules, by its real path: the instructions file, `CLAUDE.local.md` in personal mode, each
  other rule file found in step 1, and each installed guidance skill's `SKILL.md`. The reviewer checks only what this file names.
- Present: add the pointers it lacks. Change nothing else in it.

**`docs/agents/routing.md` and `docs/agents/build.md`**

Create missing guides from their approved templates in both modes. In personal mode
exclude individual files first if siblings are tracked and never edit a tracked copy.
Install build.md first. Verify it opens and retains agreed project rules before switching
routing.md to short prompts. Defer dependent changes and report any incomplete upgrade.
On upgrade replace in place only on acceptance. Preserve declined edits verbatim. Never append
a second guide, add a pointer to agent instructions or alter upstream skills to implement routes.
After verifying the installed routing and build guides agree, finish deferred approved
skill upgrades with the same ownership and installation checks as step 3.

**`docs/agents/issue-tracker.md`**

- Keep external tracker rules intact. These sections govern local records only. In personal
  mode with a tracked file, leave it untouched and report any missing or outdated sections.
- Compare and replace whole accepted sections only, including nested headings and fenced
  examples. Headings inside code fences never delimit a section. Preserve declined sections,
  existing plans and backlog data. Never append a duplicate on upgrade.
- No `## Feature plan` section: append `templates/plan-format.md` to the end of the file.
- No `## Backlog` section: append `templates/backlog-format.md` to the end of the file.

**Keeping files out of git**

- Shared: `.scratch/` is not ignored: add the line `.scratch/` to `.gitignore`.
- Personal: verify the local excludes and move the
  `## Agent skills` block, all as "Shared or personal" says. Touch neither `.gitignore` nor any other
  file git tracks.

## 6. Report

List what was installed, written and updated. Then name what only the user can fix:

- placeholders left in a `CLAUDE.md` created from the template;
- instructions that do not name the checks required before a change is done — `/ship` runs what they
  name, so without them it has nothing to run;
- in personal mode: a re-run of `/setup-matt-pocock-skills` writes the `## Agent skills` block into the
  shared file again, so run `/setup-ai-sdlc` after it to move the block back.

Do not commit. The changes are the user's to review.
