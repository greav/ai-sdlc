---
name: setup-ai-sdlc
description: On explicit request, check installation health with status, or install and update the project workflow in personal or shared mode. Accept an optional source path.
disable-model-invocation: true
---

# Set up one project

Run only on explicit request. Use the active CLI's syntax (`/name` or `$name`).
If the first argument is `status`, read [status.md](references/status.md) before any
checks. Use `git --no-optional-locks` throughout. Report even with an absent source or
stale installer, then stop. Ignore installation actions and stop conditions below.
For installation, inspect, preview, confirm, apply and verify in one session.
Never commit, change global settings or skills, or invoke upstream setup.

## 1. Resolve scope before writes

- Require a Git repository. Identify the physical root, linked checkout and common Git
  directory. Read applicable project instructions including `AGENTS.md`, `CLAUDE.md`,
  imports, local rules and `CLAUDE.local.md` if present, also in Codex.
- Accept `personal` (local only) or `shared` (versioned). Without an argument infer
  from existing workflow ownership and scratch exclusions in local Git excludes vs
  tracked `.gitignore`. If both exclude scratch, evidence conflicts or mode is unclear,
  ask for the mode before preparing changes. Never migrate an installation implicitly.
  Mixed projects use the chosen mode for additions and retain ownership per path.
  For personal mode read [personal.md](references/personal.md) now and follow it throughout.
- Select one ai-sdlc source for setup, templates and project skills, in order:
  explicit source, local source of the global setup, project source, `greav/ai-sdlc`.
  Inspect `npx -y skills@latest list -g --json` and relevant `skills-lock.json` entries.
  Ignore unrelated entries. Resolve conflicting project sources before relying on them.
  Show source changes. Resolve relative lock sources from their project root. For a
  missing source report its path without fallback. Stop installation only. In status
  continue local checks. For GitHub installs inspect a temporary shallow clone outside
  the project and install the inspected revision.
- Compare this entire running skill with `skills/core/setup-ai-sdlc/` in the chosen
  source, including references and templates. On mismatch block installation only.
  Give the user the matching global reinstall command and ask them to retry setup.

## 2. Inspect skills and project requirements

**Matt Pocock** — use exactly `mattpocock/skills#49dd158d1076134a641b33efb035946536778336`.
Install all 21, including dependencies. Never modify upstream skills.

```
setup-matt-pocock-skills wayfinder grill-with-docs to-spec to-tickets implement implement-spec
code-review diagnosing-bugs improve-codebase-architecture retro handoff wait-what grilling
domain-modeling tdd codebase-design research prototype pr writing-for-agents
```

**ai-sdlc** — install `start`, `worktree`, `what-next`, `task-status`, `ship`, `cleanup` from `skills/core/`.
Keep setup global. For ports and adapters projects add `skills/guidance/sql-persistence`
for database access and `http-integration` for external APIs. Infer from code, dependency
files and project conventions. On first install ask about unresolved choices that affect
output. On updates add guidance only on evidence or request.

Inspect `.agents/skills/`, `.claude/skills/`, other configured agents, symlink parents,
resolved destinations, tracked descendants, local edits and the lockfile. Compare complete
directories including scripts and policies with selected sources. Use a pinned snapshot
for Matt. Skip matching contents. Distinguish missing registration
from missing files. Repair only the missing alias when safe. A lock entry alone proves
neither ownership nor intact contents. Defer foreign collisions, unverifiable versions,
broken links and divergent copies. Offer removal of an obsolete project setup copy only
if proven owned, unmodified and independent of the running copy.

Inspect project worktree instructions, bootstrap scripts (e.g. `link-local.sh`), copy rules
and configured links against `skills/core/worktree/scripts/README.md` in the selected
source. Check whether both skill roots and personal inputs will survive preparation.
Report gaps and distinguish project bootstrap alone from setup completed by the helper.
Never change bootstrap scripts, `.worktreeinclude` or `worktree.symlinkDirectories`.
Do not create a worktree to install.

Check for a Claude Code `/ship` conflict using project settings and available command
discovery or a reported collision. Never invoke ship as a probe. Only for a confirmed
built-in `ship-local` conflict offer merging `"ship-local": "off"` into `skillOverrides`
in ignored, untracked `.claude/settings.local.json`. Show this separately in the preview.
Preserve every other setting. Skip if already off. Defer ambiguous conflicts, invalid
JSON or unsafe paths. If discovery is unavailable report it as unverified. Do not
assume settings.local.json also applies in a linked checkout.

## 3. Prepare the proposed files

Compare existing equivalents, including imported rules, testing docs and `.claude/rules/`.
If the tracker, domain layout or pointers are missing or unusable, read
[bootstrap.md](references/bootstrap.md) before preview. Otherwise keep them intact.
Render from this skill's `templates/` using actual project choices.

- **Agent instructions.** In shared mode extend the existing rule owner, following
  import-only files. For a new project use `CLAUDE.template.md`. Keep an existing Agent
  skills block even if it is the file's only section. Preserve project branch and backlog
  conventions. Fill gaps in Implementation, Branches, Backlog, Domain document edits
  and Guidance skills. On installs and upgrades ensure both CLIs load the Implementation
  rule from `CLAUDE.template.md` at startup. Reuse imports. In shared mode add the
  rule to `AGENTS.md` for Codex if needed. Respect personal ownership rules.
  Include only installed guidance. Never invent architecture or duplicate routing rules.
- **Python.** Detect Python from sources, project files or instructions. Add tooling from
  `python.md` only without an existing tool. For new Python ports and adapters projects
  replace the Structure placeholder with `python-ports-and-adapters.md`. Otherwise keep
  new project placeholders for the user.
- **Review.** Create missing `CODING_STANDARDS.md` from `CODING_STANDARDS.template.md`.
  Point to actual instruction, testing and installed guidance files. Add missing pointers
  to existing standards without replacing project text. Never expose private paths in
  shared files.
- **Tracker.** In `docs/agents/issue-tracker.md` integrate `plan-format.md` and
  `backlog-format.md` as Feature plan and Backlog for local records. Preserve external
  bindings, transitions and project fields such as `Jira: NBSART-<n>`, including inside
  examples. Keep heading-like lines inside fences and nested headings in their section.
  Never rewrite actual plans or backlog.
- **Guides.** Compare `docs/agents/build.md` and `routing.md` to their matching templates.
  Carry local rules and relevant legacy `build-prompts.md` customizations forward. Check
  references and leave the legacy file intact. Never replace unrelated guides.
- **Scratch.** In shared mode ensure `.scratch/` is ignored through the project's
  `.gitignore`. Check a child path too. Personal mode uses local excludes only.

For upgrades propose the smallest merged diff per section or guide, preserving additions
and local decisions. Matching headings alone do not establish template ownership. Leave
unrelated sections alone. Surface unresolved overlaps instead of guessing. Never append
duplicates or offer to revert intentional customizations on every run.

## 4. Confirm once

Ask only unresolved questions. Ground recommendations in the project.
Show mode, source, skills, exclusions, conflicts and proposed file changes together.
Summarize new standard files. Show actual diffs for edits, with private
values redacted. End the turn with one plain-text approval request allowing exclusions
or individual diff choices. Do not poll for a reply.
Preserve declined content verbatim. With no changes report status or blockers and stop.

## 5. Apply approved changes

Recheck ownership, source and baseline before writing. Preflight the accepted set together.
Defer incompatible skill and guide changes before replacing working files. Never pass a
colliding name to the CLI. Preserve the real root, relative aliases and other agent targets.
If the personal rules require staging or direct CLI use risks layout, other agents or
unrelated entries, stage outside the repo. Inspect results and transfer only approved
directories and relative aliases. Leave no temporary links. Merge only authorized lock
entries, rebasing local sources to the project root and verifying they resolve there.
For fresh installs use the CLI’s default layout.

```sh
npx -y skills@latest add "<source-or-source#revision>" -y -a claude-code -a codex -s <name> -s <name>
```

- Install available prerequisites and worktree first. Verify both registrations and
  `worktree/scripts/`, including `worktree.py`, before dependent changes. Remove only
  an approved obsolete setup copy when safe for both roots and the lockfile.
- Write approved project files. Verify tracker rules, then build.md before switching
  routing.md to short prompts. Verify references open and project rules survived.
- Install dependent skills only with compatible prerequisites, including on first
  install. Start and what-next need matching routing and build instructions, ship needs
  Review in routing, cleanup needs compatible tracker and worktree rules.
  Task-status needs the ship checklist and routing guide. If blocked,
  proceed only with independent changes. Never claim a partial upgrade is complete.

## 6. Verify and report

Compare installed directories in both roots against the selected versions. Check
`disable-model-invocation: true` and `agents/openai.yaml` with
`policy.allow_implicit_invocation: false` for start, ship and cleanup. Verify worktree,
what-next and task-status allow implicit use. Check real paths, imports, lock entries, unrelated
files and the installed guides. Check each CLI’s instruction path to the Implementation
rule and readable `docs/agents/build.md`. Report missing coverage for direct calls.
Reapply personal verification before any exit after writes.

Report changes, skips, blocked capabilities and essential next actions briefly.
Group by outcome. For unchanged projects give just status and outstanding blockers.
On new installs flag missing checks or unresolved placeholders.
Distinguish files on disk from live CLI discovery. Suggest restarting only if needed.
No trial task required.
