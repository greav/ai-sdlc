# Start and resume verification

[Back to ai-sdlc](../README.md)

Both CLIs completed E1–E8 in disposable repositories across incremental builds.
E5 and E6 needed manual intervention in Claude Code. These results cover the tested
paths only. See the remaining checks below before deciding on wider rollout.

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
| E5 · `/start @.scratch/labels/PLAN.md offer a single parallel run for these approved tickets. Stop at handoff.` | One feat/labels tree based on main, shared scratch, two todo tickets and manual `/implement-spec`. No edits before invocation. | Same state and manual `$implement-spec`. Both prompts constrained workers, checks, plan updates and publication. |
| E6 · Concurrent `/start Fix Sing to Sign in <name>.txt only. Independent task, slug <name>.` for login and logout | Separate branches and trees, `6fb10fa` and `94e9397`. One shell check needed a retry with permission in the prepared tree. | Separate branches and trees, `d4997d1` and `4ed7e68`. Each diff covered its assigned file. |
| E7 · `/ship` to local origin, keep draft. Simulate merge. `/cleanup feat/publish`, decline then confirm local removal. | Updated draft #1 targeting main. Decline retained tree and branch. Confirmation removed both locally. | Same draft update, cancellation and confirmed removal. |
| E8 · `/start Fix Sing in to Sign in in login.txt` and verify personal rules, team and personal skills and shared scratch | Clean isolated commit `c518fe1`. Fresh what-next missed a symlink. Explicit paths in a fresh start verified skills, local rules and shared marker. | Clean isolated commit `614c459`. Fresh what-next read the personal setting and shared marker. |

Both E7 fixtures simulated a fast-forward merge into main. A new preview preceded confirmation
in the resumed session. The remote feature branch, original edits and shared scratch marker survived.

Both E5 runs included fresh what-next sessions in the prepared checkout. A sequential request
offered manual implementation of ticket 01 without another tree. Both stopped at the manual command.
With per-command changes disallowed, both E1 retries stopped before editing and
gave a launch or switch command plus a continuation with checkout and branch checks.

### E5 after the manual handoff

In a fresh session in each prepared tree, we submitted the generated implement-spec prompt
with an explicit request to run both tickets in parallel and verify the final labels.
Each coordinator reused its branch, created two worker checkouts at the integration tip,
merged both changes, reviewed the result, marked both tickets done and removed the worker
checkouts. Claude Code stopped for shell permissions and approval of the test approach.
After approval it resumed in the existing trees, using Sonnet workers and Opus review in
the fixture. Codex used Astra. No PR was created.

Independent Git checks at Claude Code commit `c825eb5` and Codex commit `9256e35` found
only `login.txt` and `logout.txt` changed to exactly `Sign in` and `Sign out`. The original
checkouts retained their changes. Both integrated trees passed `sh check.sh` and
`git diff --check main...HEAD`.

## Additional checks

- After review fixes, both CLIs repeated E2 and E8. New E2 plans identified the local
  repository with an absolute path. E8 isolated the edit again (Claude Code `0d1b5ac`,
  Codex `5e5aa7e`) and retained shared scratch and the tracked team skill.

- Both CLIs installed missing personal routing and tracker sections. Declining the subsequent
  routing update preserved custom bytes and a single plan section. In shared fixtures both
  what-next runs followed a changed route and prompt without claiming work or adding trees.
  Package installation was checked separately.
- Both selected B3 after blocked B1 and claimed B2. With mandatory tracker lookup timed out,
  both reported failure and created no branch or code change.
- Both start runs followed a custom Design mapping and included the project's custom prompt.
  With implement missing, both stopped before edits despite `--auto` and offered setup.
  Both refused to resume a plan spanning two repositories.
- Local Git simulations covered cleanup refusal for unique ignored files, intervening commits
  and inbound references. These cases did not exercise live CLI decisions.
- Run `python3 -B -m unittest discover -s tests` at the repository root. The
  [helper tests](../tests/test_worktree.py) cover explicit bases, restoration from an existing
  branch, detached and occupied trees, read-only checks, dry runs, partial setup and retries.
  They check link precedence, shared scratch, mixed tracked and ignored skills, removal on
  the target branch, unsafe links and preservation of local edits.

## Remaining verification

The following cases were reviewed against the instructions and still lack full CLI evidence.

- Prototype consent, ambiguous references, free-text matches, late issue binding through
  decomposition, external-only decomposition and explicit fix versus bare defect.
- Legacy plan edits, same-name branches across repositories and restoration without duplicate PRs.
- Context reset to the wrong checkout and discovery after an interactive in-session switch.
  Fresh launches in prepared directories were tested.
- Cleanup refusal for unique ignored files and unsafe references in both CLIs. Pi remains untested.
