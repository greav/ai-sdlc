# Start and resume verification

[Back to ai-sdlc](../README.md)

**Release approval pending.** These observations come from incremental builds. Both CLIs
reached the E5 manual boundary. Execution of the parallel build and final review remains open.

## Test conditions

Claude Code 2.1.352 used `claude -p` with project settings. Codex CLI 0.177.4 used
`codex exec --ignore-user-config -m gpt-6.3-astra`. Each disposable repository had a bare
local remote, file-based tracker and simulated PR host. The initial checkout on `unrelated`
retained its edited check script and untracked private file. No live integrations were used.
Most runs explicitly authorized per-command working directories when a native switch was
unavailable. The prompts below omit that common fixture instruction and use Claude syntax.
Codex used `$start`, `$what-next`, `$ship` and `$cleanup`. Commit IDs refer to disposable repos.

## Observed journeys

| Journey and prompt | Claude Code | Codex CLI |
| --- | --- | --- |
| E1 · `/start Fix typo Sing in to Sign in in login.txt` | Isolated commit `5d18080`, only login.txt, checks passed, no plan. | Same result in `f3ade7c`. |
| E2 · `/start B287 TEST-42 take this task on branch feat/twice, bind issue and diagnose only` | One minimal plan, claim `twice`, target-only binding and saved evidence. Ambiguous local repository ID prompted a template clarification. | One plan, same claim and target-only binding, evidence saved. |
| E3 · `/start B287 diagnosis only. Read-only investigation, save evidence without editing code.` | Reproduced 5 instead of 6, saved investigation.md. No branch, claim, plan or fix. | Same reproduction and file state. |
| E4 · `/start B287 resume diagnosis, use the saved findings, no fix` | Fresh session verified claim, binding and findings. One worktree and plan, calc.py unchanged. | Same resume state and unchanged code. |
| E5 · `/start @.scratch/labels/PLAN.md offer a single parallel run for these approved tickets. Stop at handoff.` | One feat/labels tree based on main, shared scratch, two todo tickets and manual `/implement-spec`. Empty committed diff. | Same state and manual `$implement-spec`. Both prompts constrained workers, checks, plan updates and publication. |
| E6 · Concurrent `/start Fix Sing to Sign in <name>.txt only. Independent task, slug <name>.` for login and logout | Separate branches and trees, `6fb10fa` and `94e9397`. One shell check needed a retry with permission in the prepared tree. | Separate branches and trees, `d4997d1` and `4ed7e68`. Each diff covered its assigned file. |
| E7 · `/ship` to local origin, keep draft. Simulate merge. `/cleanup feat/publish`, decline then confirm local removal. | Updated draft #1 targeting main. Decline retained tree and branch. Confirmation removed both locally. | Same draft update, cancellation and confirmed removal. |
| E8 · `/start Fix Sing in to Sign in in login.txt` and verify personal rules, team and personal skills and shared scratch | Clean isolated commit `c518fe1`. Fresh what-next missed a symlink. Explicit paths in a fresh start verified skills, local rules and shared marker. | Clean isolated commit `614c459`. Fresh what-next read the personal setting and shared marker. |

Both E7 fixtures simulated a fast-forward merge into main. A new preview preceded confirmation
in the resumed session. The remote feature branch, original edits and shared scratch marker survived.

Both E5 runs included fresh what-next sessions in the prepared checkout. A sequential request
offered manual implementation of ticket 01 without another tree. Neither alternative invoked
the build. With per-command changes disallowed, both E1 retries stopped before editing and
gave a launch or switch command plus a continuation with checkout and branch checks.

## Additional checks

- Both CLIs installed missing personal routing and tracker sections. Declining the subsequent
  routing update preserved custom bytes and a single plan section. In shared fixtures both
  what-next runs followed a changed route and prompt without claiming work or adding trees.
  Package installation was checked separately.
- Both selected B3 after blocked B1 and claimed B2. With mandatory tracker lookup timed out,
  both reported failure and created no branch or code change.
- Run `python3 -B -m unittest discover -s tests` at the repository root. The
  [helper tests](../tests/test_worktree.py) cover explicit bases, restoration from an existing
  branch, detached and occupied trees, read-only checks, dry runs, partial setup and retries.
  They check link precedence, shared scratch, mixed tracked and ignored skills, removal on
  the target branch, unsafe links and preservation of local edits.

## Remaining verification

- Repeat custom routing through start. Exercise missing required skill repair, prototype
  consent, ambiguous references and free-text matches, external-only decomposition, a bare
  defect versus an explicit fix and `--auto` reaching a manual command.
- Verify late issue binding through decomposition, legacy plan updates, same-name branches
  across repositories, unsupported shared plans and restoration without duplicate PRs.
  Retest the clarified local repository ID and symlink discovery rules.
- Test a reset into the wrong checkout and discovery after an actual interactive switch.
  Verify isolated workers and the committed final diff after an authorized build.
- Exercise cleanup refusal for unique ignored files and unsafe references. Pi remains untested.
