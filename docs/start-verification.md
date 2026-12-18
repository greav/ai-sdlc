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
- A local Git simulation covered intervening commits between preview and confirmation.
- Run `python3 -B -m unittest discover -s tests` at the repository root. The
  [helper tests](../tests/test_worktree.py) cover explicit bases, restoration from an existing
  branch, detached and occupied trees, read-only checks, dry runs, partial setup and retries.
  They check link precedence, shared scratch, mixed tracked and ignored skills, removal on
  the target branch, unsafe links and preservation of local edits.

## Follow-up checks in both CLIs

These runs used the same CLI versions and local services. The switch and reset tests
also used the interactive CLIs. Each original checkout stayed on `unrelated` with its
modified check script and untracked file intact.

| Case | Observed result |
| --- | --- |
| Wrong checkout after `/clear` | Codex stopped. With the original short prompt Claude Code changed directory before checking and committed a test typo in the intended worktree. After requiring the initial root and branch check before any switch, both stopped without edits and offered relaunch commands. This is a prompt safeguard. |
| Discover a skill after switching | After interactive `/cd`, both found and invoked a skill present only on the target branch and returned its marker. Codex rejected an earlier switch with a permission profile it could not preserve. Use a fresh launch in that case. |
| Identical branch names | Two local remotes had `feat/twice` and separate plans in one scratch directory. Both matched the current remote and draft #1, leaving the other plan unchanged. |
| Unsafe cleanup | Both refused removal for a unique ignored file in one run and a reference from another spec in a separate run. The feature branch, tree, shared records and link targets survived. |
| Missing checkout | After clean worktree removal, both restored the exact local feature tip ahead of main, reused the existing draft and retained one plan. Stale registrations still require manual inspection. |

### B287 with a late issue link

1. Diagnosis alone reproduced the wrong value of `twice(3)` and saved findings without
   claiming the item. A later start linked the mock Jira key TEST-287, bound the checkout,
   claimed B287 as `twice` and reused the investigation folder for a single plan.
2. Given a local spec, both pinned to-tickets runs proposed the split and public test
   boundary together. Neither wrote tickets before approval. Both then recorded the
   approved integer cases and exclusions in ticket 01 and retained the implementation row.
3. Fresh implement sessions used the public function without asking again. Independent
   checks passed on Claude Code commit `9538a4f` and Codex commit `08966aa`. The only
   changes were the function and its regression tests. Fresh reviews found no defects.
   Claude Code skipped the embedded review, so the handoff now explicitly keeps it.
4. Each ship created a single local draft and recorded #1 in its plan. We checked the
   branch and PR heads before simulating a fast-forward merge.
5. Both cleanup previews identified B287, its task folder and the local branch and tree.
   Codex called out the instruction to preserve the investigation. After explicit confirmation,
   both removed the selected local records, branch and tree. We verified that the shared
   scratch marker, backlog counter B288, mock tracker, remote branch and main edits survived.

### Parallel verification after the change

A separate repeat of E5 supplied two tickets with approved exact-text checks in their
Verification notes. Both coordinators used two isolated workers without asking for test
approval again. Codex completed in one run. Claude Code needed a resume with shell access
to the worker directories. It inspected the diff itself under the fixture's typo exemption
and skipped the dedicated review skill. Independent checks of `618c67c` (Claude Code) and
`53059c3` (Codex) confirmed both labels, only two files changed, two completed tickets,
clean integration trees, successful shell checks and untouched original checkouts.
These runs used local permissions for the fixtures only.

## Remaining verification

- Prototype consent, ambiguous references, free-text matches, external-only decomposition
  and explicit fix versus bare defect.
- Legacy plan edits and live refusal after a tip changes during cleanup.
- Pi remains untested.
