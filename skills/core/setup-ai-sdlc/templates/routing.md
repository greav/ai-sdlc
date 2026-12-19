# Choosing the next step

Use the first matching next step below. Current conversation outcomes can clarify stale files.
Verify actual progress against Git and the PR host. Respect explicit scope and project gates.
Ask about conflicting evidence, ambiguous ownership or work spanning repositories.

## After a command

| Outcome | Next action |
| --- | --- |
| Setup stopped early | Follow its handoff in the active CLI. Restart only if the installed skill is undiscovered. After installation use project state below. |
| Interview or architecture discussion settled the design | Summarize decisions. Offer Implementation for one ready change or Specification for several, in this session. For architecture work reuse the task branch or create `refactor/<slug>` at build time. |
| Interview outgrew context or repeatedly needed prototypes | Handoff, move the file into shared scratch, reset context and Map from it. |
| Specification written | Tickets here. |
| Tickets approved, Map advanced or a plan ticket committed | Fresh session in the intended checkout. Use project state below. |
| Standalone bug fixed and reproduction verified but changes uncommitted | Commit here. Inside a ticket resume that ticket instead. |
| Standalone change committed | Fresh Review, or Ship for a trivial change if project rules permit. |
| Review found problems | Resolve here. Review subsequent changes. Offer Retro after fixes for recurring or systemic issues or a major missed defect. |
| Session went badly, searched too long or lacked information | Retro before clearing context. |
| Test failure still unexplained after one or two attempts | Diagnosis here. |

## Project state

On resume, check the matching PR first. For an open PR, report draft status, outstanding
checks and feedback. Offer to address comments. Act on them only when requested.
If only waiting for review and no work was requested, stop. For explicit work or unfinished
implementation, continue below. Never publish or change PR state automatically.

| Evidence | Next action |
| --- | --- |
| Missing or unusable docs/agents/issue-tracker.md | Setup. If already installed, use Upstream setup for the missing configuration, then Setup again. Prefer Local markdown for internal tickets and preserve external integrations. |
| Merged PR | Offer Cleanup for remaining resources. If symptoms persist, clarify whether this is the same defect or a new one first. |
| PR closed without merge | Ask how to proceed before resuming. |
| No product code yet | Design around purpose, users and first version. Research first if comparing stacks. |
| Interrupted work or uncertain activity | Reconcile changes and ownership before scheduling work. Resume the affected ticket once confirmed. |
| Branch checked out elsewhere | Continue there after checking ownership, then apply the following rows. |
| Open plan decisions | Answer first, preferably in the session that asked. Record answers in the plan. |
| Map with open questions | Map. |
| Settled map without spec | Specification from map. |
| Spec awaiting decomposition, even with a ticketless plan | Tickets from spec. |
| Only manual checks remain | User checks and reports back. |
| Ready approved tickets | Implementation of the next eligible ticket per the tracker. Pending manual checks alone allow other eligible work to continue. |
| Other unfinished tickets | Identify blockers or resume confirmed unfinished work. Never restart workers blindly. |
| Finished work (all tickets done or verified standalone commits) | Fresh Review unless already covered or exempt. Offer Ship to publish pending changes or create a missing PR. For an up-to-date PR report outstanding steps and leave merge to the user. |
| Idle default branch with no explicit or contextual task | First eligible backlog item in priority order, Design from its file for an unsettled idea. Otherwise use readiness below. |

Offer One run only for at least two independent ready tickets with isolated workers and
no active workers. On resume verify completed work against Git first. Prefer sequential
Implementation for critical or overlapping edits and dependency chains.

Review the whole committed branch after the last ticket unless already covered or exempt.
Pinned implement reviews before committing, so a three-dot diff against HEAD can miss edits.
Count a final One run review if it covers the shipped changes. Recheck later edits.
For a requested follow-up use Revision in a fresh session. Review behaviour changes against
the commit immediately before the revision if the earlier work was already reviewed.

For ongoing tasks without a matching row, use Readiness below.

## Readiness

For an unfixed bug with saved findings, check the affected code and relevant changes
before repeating diagnosis. Recheck only doubtful conclusions. If the cause still holds,
summarize it and offer a fix for a bare reference, then stop. For an explicit fix request
reuse the evidence and route the fix below. Respect narrower requests.

Start with a brief check of relevant code, tests and history. Confirm an apparent cause
before skipping Diagnosis. Routine reading needs no separate action.
Reassess after discoveries. Choose ordinary engineering details locally.

| Evidence | Action |
| --- | --- |
| One or two facts only the user knows | Ask directly. |
| Question about system behaviour or feasibility requiring local evidence | Explore. Report evidence and stop at the requested boundary or decision. |
| Defect or regression whose cause still needs investigation | Diagnosis. A Bug label alone is insufficient. |
| Working code is hard to change | Architecture. |
| Substantial external question or experiment needed | Research or Prototype with explicit prototype consent, then interview. |
| Domain terms need agreement | Terminology. |
| Unsettled behaviour or costly design choice | Interview. Use Terminology when new terms or lasting design decisions arise. Offer manual Design for an explicit interview with docs. |
| Unambiguous, local, low-risk, easily verified edit | Direct. Skip planning and implementation skills. If unsure use Implementation. |
| One ready change | Implementation. |
| Several independently testable outcomes or dependencies | Sketch split, reuse existing artifacts and offer Specification or Tickets as appropriate. |

For diagnosis alone or a bare bug reference, report findings and stop before fixing.
Propose a fix when supported and in scope. An explicit fix request permits the full
Diagnosis cycle if the cause still needs investigation. For a known cause choose Direct
or Implementation by risk and scope. Reassess if a design decision or decomposition is needed.
For a manual standalone fix, create `fix/<slug>` from the verified target before diagnosis
or reuse the existing fix branch. Inside a ticket stay on its branch and resume the ticket.

Continue from investigation to discussion or from diagnosis to an authorized fix in the
same session when possible. After an interview summarize decisions and offer the next
command. Stop at manual stages without asking for separate route approval. Respect
publication and cleanup approvals.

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
| Direct | `Make <change> and run the applicable checks.` |
| Handoff | `/handoff The next session will chart a wayfinder map.` |
| Map | `/wayfinder @<handoff or map path>` |
| Specification | `/to-spec <agreed design or @map-file>` |
| Tickets | `/to-tickets @<spec> Follow docs/agents/issue-tracker.md. Propose models and test boundaries with the split. After approval, write local tickets only and update <plan path>. Preserve existing progress and decisions.` |
| Implementation | `/implement` (see build prompts below) |
| One run | `/implement-spec` (see build prompts below) |
| Commit | `Run required checks. If they pass, commit only this fix and explain the root cause in the message.` |
| Review | `/code-review <target-branch> <if applicable: spec @spec, decisions in @plan Notes>` |
| Resolve | `Fix findings that need no decision from me. List the rest.` |
| Revision | `Make <change> and update @<plan>.` Without a plan: `Make <change> on the current feature branch.` |
| Retro | `/retro` |
| Ship | `/ship` |
| Cleanup | `/cleanup` |

Use Opus for Review and One run, the assigned ticket model for Implementation. If unavailable,
use the coordinator's model and say so. Put the native model selector first when needed and
supported (Claude Code `/model <name>`).

For Implementation and One run only, read [build-prompts.md](./build-prompts.md).
Keep manual work in the current checkout when suitable. For an existing task elsewhere,
recommend worktree enter. For requested isolation without an existing checkout offer
worktree create for the checkout alone or start for task routing. Leave occupied trees alone.
