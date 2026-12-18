# Choosing the next step

Use the first matching next step below. Current conversation outcomes can clarify stale files.
Verify actual progress against Git and the PR host. Respect explicit scope and project gates.
Ask about conflicting evidence, ambiguous ownership or work spanning repositories.

## After a command

| Outcome | Next action |
| --- | --- |
| Setup stopped early | Follow its last message (restart with `claude -c`, upstream setup or setup again). After installation use project state below. |
| Interview or architecture discussion settled the design | Summarize decisions. Offer Implementation for one ready change or Specification for several, in this session. Use a refactor branch for architecture work. |
| Interview outgrew context or repeatedly needed prototypes | Handoff, move the file into shared scratch, reset context and Map from it. |
| Specification written | Tickets here. |
| Tickets approved, Map advanced or a plan ticket committed | Fresh session in the intended checkout. Use project state below. |
| Standalone bug fixed and reproduction verified but changes uncommitted | Commit here. Inside a ticket resume that ticket instead. |
| Standalone change committed | Fresh Review, or Ship for a trivial change if project rules permit. |
| Review found problems | Resolve here. For real defects follow fixes with Retro. Recheck review coverage. |
| Session went badly, searched too long or lacked information | Retro before clearing context. |
| Test failure still unexplained after one or two attempts | Diagnosis here. |

## Project state

| Evidence | Next action |
| --- | --- |
| Missing docs/agents/issue-tracker.md | Setup. If flow skills are already installed, Upstream setup with Local markdown first, then Setup again. |
| No product code yet | Design around purpose, users and first version. Research first if comparing stacks. |
| Merged PR with local branch remaining | Cleanup. |
| Branch checked out elsewhere | Continue there after checking ownership, then apply the following rows. |
| Open plan decisions | Answer first, preferably in the session that asked. Record answers in the plan. |
| Map with open questions | Map. |
| Settled map without spec | Specification from map. |
| Spec awaiting decomposition, even with a ticketless plan | Tickets from spec. |
| In-progress ticket awaiting manual verification and none ready | User checks and reports back. |
| Ready approved tickets | Implementation of next eligible ticket. Offer One run for independent todo tickets when workers can be isolated. Prefer sequential for overlapping or critical edits. |
| Other unfinished tickets | Identify blockers or resume confirmed unfinished work. Never restart workers blindly. |
| Finished work (all tickets done or verified standalone commits) | Fresh Review unless already covered or exempt. Then Ship, updating any existing PR. For a ready reviewed PR with checks passed, leave merge to the user. |
| Idle default branch with no explicit or contextual task | First eligible backlog item in priority order, Design from its file for an unsettled idea. Otherwise use readiness below. |

Count review only if it covers the changes to ship. Pinned implement reviews before committing.
A three-dot comparison against HEAD misses uncommitted edits. If unsure, ask or explain both
conditions. Use Revision in a fresh session for a requested change after review.

## Readiness

Inspect relevant code, tests and history first. Routine reading needs no separate action.
Reassess after discoveries. Choose ordinary engineering details locally.

| Evidence | Action |
| --- | --- |
| One or two facts only the user knows | Ask directly. |
| Requested investigation or decision depends on local evidence | Explore. Report evidence and stop at the requested boundary or decision. |
| Unknown or unconfirmed cause of a defect | Diagnosis. A Bug label alone is insufficient. |
| Working code is hard to change | Architecture. |
| Substantial external question or experiment needed | Research or Prototype with explicit prototype consent, then interview. |
| Domain terms need agreement | Terminology. |
| Unsettled behaviour or costly design choice | Interview or manual Design with domain docs. |
| Unambiguous, local, low-risk, easily verified edit | Direct. Skip planning and implementation skills. If unsure use Implementation. |
| One ready change | Implementation. |
| Several independently testable outcomes or dependencies | Sketch split, reuse existing artifacts and offer Specification or Tickets as appropriate. |

For a bare reference stop after diagnosis and propose a fix. An explicit fix
request or `--auto` permits a full diagnosis and fix unless scope is limited. For diagnosis only,
constrain the skill or investigate directly. Always remove probes. After an interview stop unless continuation was
requested. Never bypass decisions, manual invocations, publication or cleanup approvals.

## Prompts

The action names above map to the skills and arguments below. Render leading slash skill names
as `/implement` in Claude Code, `$implement` in Codex CLI or `/skill:implement` in Pi, substituting
the selected skill name. Plain requests need no command. Fill real references, paths and names.
Check only the selected skill. Read its installed `SKILL.md` directly through symlinks
(e.g. `.claude/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`) and check the
active CLI's policy and discovery. A glob miss does not prove absence. If installed but
undiscovered after switching, try a fresh launch there before suggesting repair.
Respect installed restrictions. Setup, Design, Specification, Tickets, Implementation,
One run, Ship and Cleanup require user invocation here.
Only the user can invoke start. For missing skills explain the gap, recommend setup-ai-sdlc
and also offer an alternative where permitted. Wait for a choice before substituting.
Never auto-publish, even as a draft.

| Action | Prompt |
| --- | --- |
| Setup | `/setup-ai-sdlc` |
| Upstream setup | `/setup-matt-pocock-skills` |
| Terminology | `/domain-modeling <unsettled terms>` |
| Interview | `/grilling <task and open decisions>` |
| Design | `/grill-with-docs <desired outcome or @backlog-file>` |
| Explore | `Investigate <question>. Report evidence and remaining uncertainty.` |
| Diagnosis | `/diagnosing-bugs <steps, expected and actual results, scope and stopping point>` |
| Architecture | `/improve-codebase-architecture <area>` |
| Research | `/research <question>` |
| Prototype | `/prototype <question>` |
| Direct | `Make <change> in isolation. Run applicable checks and commit only this change.` |
| Handoff | `/handoff The next session will chart a wayfinder map.` |
| Map | `/wayfinder @<handoff or map path>` |
| Specification | `/to-spec <agreed design or @map-file>` |
| Tickets | `/to-tickets @<spec> Read docs/agents/issue-tracker.md. Propose models and test boundaries with the split. Get approval together and record approved Verification in each applicable ticket. After approval write local tickets only. Add Tickets with ID, link, blockers, Model and Status per docs/agents/issue-tracker.md to <plan path>, preserving implementation, references, evidence, Notes, existing progress and legacy guidance. Include the rules pointer in new plans.` |
| Implementation | `/implement <change or @ready-ticket> on <branch>. Update @<plan> if present. Leave manual checks open.` |
| Commit | `Run required checks. If they pass, commit only this fix and explain the root cause in the message.` |
| Review | `/code-review <target-branch> <if applicable: spec @spec, decisions in @plan Notes>` |
| Resolve | `Fix findings that need no decision from me. List the rest.` |
| Revision | `I just implemented @<plan>. Make <change> and note it in the plan.` |
| Retro | `/retro` |
| Ship | `/ship` |
| Cleanup | `/cleanup` |

Use Opus for Review and One run, the assigned ticket model for Implementation. If unavailable,
use the coordinator's model and say so. Put the native model selector first when needed and
supported (Claude Code `/model <name>`).

Append task references, relevant evidence, constraints and required checks to handoffs.
For a prepared checkout, put this guard immediately after the command and task reference,
including after a reset or restart. Fill in the absolute path and branch.

```
First check the current checkout: git rev-parse --show-toplevel && git branch --show-current
Use the initial session directory. No cd, git -C, workdir override or switching first.
If verification fails or the checkout differs from <absolute-worktree> on <branch>, STOP. Report the
mismatch and give a relaunch command. Do not switch, delegate or edit.
```

If planning happened elsewhere, recommend user-invoked start with the plan to prepare isolation
before building. For direct skill use without preparation, specify the intended new branch and
verified target. If occupied, require a separate worktree following project setup rules without
switching the current checkout. On branch creation commit only relevant glossary and ADR changes
unless private or ignored. For a backlog item append
`Recheck <IDs> before claiming. Set Taken by to <stable slug> on creating or adopting the first
work branch and maintain its plan per docs/agents/issue-tracker.md.`

### Build handoff

After approval recommend a fresh session or context reset in the verified integration tree.
No second start there. Use Implementation for a single change or ticket. Choose One run
for independent tickets only if the harness can isolate workers. Give one complete prompt.
Append to either build prompt, filling in required checks and omitting irrelevant clauses:

```
Read docs/agents/issue-tracker.md and the supplied inputs. Preserve open decisions.
After checkout verification, complete any required pending issue binding there before edits.
Reuse a matching binding. Stop if a required binding fails or conflicts.
Use the approved test boundaries from the ticket or spec. Include them when delegating.
Ask before testing at a new, changed or unconfirmed boundary. Reuse confirmed decisions.
Run <checks> and the skill’s own review. Inspect the committed diff against <target-branch>.
Recommend outstanding post-commit review in a fresh session. Override publication steps.
Do not push, open a draft, change PR state, close external issues or invoke ship.
```

### One run

```
/implement-spec @.scratch/<slug>/spec.md
Reuse <absolute-worktree> on <branch> from @.scratch/<slug>/PLAN.md for integration.
Never create a second integration tree.
Confirm <target-branch> in the plan. Keep local ticket numbers out of commit messages.
Run independent tickets in parallel and serialize overlapping edits.
Use each ticket's assigned model, falling back to your own.
Create a separate worktree and branch per implementer at the current integration tip.
Before edits each worker verifies its actual root, branch, starting commit, project binding
and access to instructions, skills, tickets, evidence and domain docs. Follow project setup.
Use <absolute start helper path> only when needed or required. Stop on mismatch, never reset.
Workers alone may use explicit per-command directories. Keep edits and tests in assigned trees.
Merge the integration tip into each worker branch before reporting back. Merge verified work
into the prepared integration tree. Leave the main checkout untouched.
Only the coordinator updates PLAN.md as tickets start and merge. Verify integration before done.
Leave manual checks unticked and their tickets in progress. Continue other eligible work.
List outstanding checks at the end. Use Opus for merge conflicts and final review against
<target-branch> when available, otherwise your own model.
Fix only clear defects. List findings that require my decision.
```
