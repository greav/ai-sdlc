# Personal installation

Keep team files, global configuration and user edits intact. These rules take precedence
over shared file generation and direct install instructions.

## Before changes

Record `git status --porcelain=v1 -z -uall`, staged and unstaged diffs, tracked lockfile
contents, and pre-existing files affected by exclusions or writes. Keep snapshots private
outside the project. Check linked roots and their targets, including external personal
stores, before proposing writes. Never assume a symlink grants ownership.

Use `git rev-parse --git-path info/exclude` in any checkout. Preview only missing literal
root-relative entries without trailing slashes so both directories and symlinks match.
After approval, apply these first. Check with `git check-ignore -v` before and after creation.
Verify aliases and in-repository destinations, including linked roots. Stop before installing
if exclusions cannot be applied safely.

Cover personal entries in both skill roots, the personal lockfile, `.scratch`, agent docs,
standards, glossary, ADRs, private instruction files and approved local settings. Preserve
existing rules. Never hide tracked, team or unrelated files. In mixed trees exclude only
specific personal paths, e.g. `/.agents/skills/start` and `/.claude/skills/start`.
Leave tracked guides, standards and tracker files untouched. Report missing requirements.

## Instructions

Put personal rules and pointers directly in ignored `CLAUDE.local.md`. With only a team
`AGENTS.md`, include `@AGENTS.md` once at the top. With no instructions, use a private
ignored `CLAUDE.md` from the template. Do not shadow team instructions or create
`AGENTS.override.md`. Preserve existing imports. Our workflow skills read local rules in
Codex too. For direct upstream calls, use an existing personal Codex instruction
file or, if no team or inherited rules would be shadowed, offer an ignored root
`AGENTS.md` containing just the Implementation rule. Check exclusions and include
it in the preview. Never change team files for this. If a CLI cannot load the rule
automatically, report the gap and recommend the full build prompt from `what-next`.

If a manual upstream run added an Agent skills block to a shared file, offer a targeted
transfer only with proof of that origin, an unstaged addition absent from both HEAD and
index and explicit approval. Preserve local edits on both sides. Never move an existing
team block. If uncertain leave it and report. This transfer is the only permitted tracked
diff adjustment. Do not run upstream setup against team files as part of personal setup.

## Installation and checks

Never replace tracked team skills. If Git tracks the lockfile, preserve it byte for byte.
Compare personal skills directly with the selected sources without requiring lock entries.
Use the isolated staging procedure in step 5 for a tracked lockfile or incompatible layout.
In either case never run add, update or remove against the real project. Keep project
copies of setup in place. Install only into verified ignored destinations.

After writes and before every handoff or exit compare Git state and tracked lockfile
against the baseline. Allow only approved personal files becoming ignored and the approved
block transfer. No other paths may disappear or leak into status. Verify links resolve
to expected contents. On discrepancy stop and report incomplete setup. Never reset,
restore, stash or stage user edits to make checks pass.
