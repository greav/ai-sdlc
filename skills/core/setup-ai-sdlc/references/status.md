# Check the current installation

Report only. Reuse the inspection criteria in setup steps 1–3 and 6. Skip all setup
actions, questions, previews and approval requests. Never write files, install, repair,
fetch, clone, run npx, execute project code or invoke another skill. Use
`git --no-optional-locks` for every Git command in every shell, including subprocesses.
Plain `git status` can rewrite the index. Inspect only the current checkout,
its configuration and relevant sources. Never enumerate other worktrees or inspect
task records, session history, Jira or PRs.

## Compare what is available

- Infer mode and resolve the source in step 1 order using existing metadata, including
  the setup entry in `~/.agents/.skill-lock.json` when available. Report the selected
  path or repository, branch, commit and local changes where known. Check the global
  install separately from any project copy. If setup differs, keep going with the
  selected source’s inventory, pin and templates. If missing or ambiguous, never
  substitute another source. Use the running inventory for local availability, policies,
  links, exclusions and document presence. Mark source comparisons Unknown.
- Compare the step 2 groups separately, including installed and required guidance.
  Use available trusted local snapshots for content checks. Distinguish a recorded
  pin from verified contents. Count accessible skills per CLI through working links,
  separately from version and invocation policy. Exclude global setup and unrelated
  skills. Report missing files, divergent copies, broken links and policy mismatches.
- Check the step 3 documents and their dependencies. Treat compatible project
  customizations as current. Identify missing requirements and uncertain differences.
  For personal mode use the ownership and exclusion criteria in
  [personal.md](personal.md) without taking a baseline. Check for tracked or exposed
  personal paths without printing private content. Respect team-owned files.
- Assess worktree preparation and command conflicts from step 2 using available
  evidence. Distinguish configured overrides and on-disk registration from observed
  CLI behavior. Never probe by launching a command.

## Summarize and stop

Default to at most 150 words. Give mode, source and overall health, then one compact
table of group counts, CLI availability and verification gaps. List only actionable
exceptions with impact and fixes in dependency order. Omit individual passing files,
command logs and detailed diffs unless requested. Never ask to apply changes.
