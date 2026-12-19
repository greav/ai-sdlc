# Choosing the next step

Respect the requested scope, route and project gates. Flag material risks and clarify
conflicts, ownership or cross-repository work. Verify progress against Git and the PR host.
Use the first applicable step for eligible work. If no row fits, use Readiness, with or
without a plan. Carry forward decisions from this session when records are stale.

## Before recommending or starting work

Check the conversation, findings and any plan Notes. A material open question blocks only
work that depends on it. Use Readiness to resolve it. Continue independent work.
If the original symptom persists or new evidence undermines the approach, pause affected
work even after approval or passing tests. Preserve progress, flag affected results for
recheck and recommend the next investigation. Ask before changing agreed behaviour, scope, architecture or checks.
After agreement update only affected artifacts. Never restart the whole plan by default.

## After a command

| Outcome | Next action |
| --- | --- |
| Setup stopped early | Follow its handoff in the active CLI. Restart only if the installed skill is undiscovered. After installation use project state below. |
| Design settled | Summarize decisions and apply Readiness here. For architecture work reuse the task branch or create `refactor/<slug>` at build time. |
| Interview outgrew context or repeatedly needed prototypes | Handoff, move the file into shared scratch, reset context and Map from it. |
| Specification written | Tickets here. |
| Tickets approved, Map advanced or a plan ticket committed | Fresh session in the intended checkout. Use project state below. |
| Standalone bug fixed and reproduction verified but changes uncommitted | Commit here. Inside a ticket resume that ticket instead. |
| Standalone change committed | Fresh Review, or Ship for a trivial change if project rules permit. |
| Review found problems | Resolve here. Review subsequent changes. Offer Retro after fixes for recurring or systemic issues or a major missed defect. |
| Session went badly, searched too long or lacked information | Retro before clearing context. |
| Test failure still unexplained after one or two attempts | Diagnosis here. |

## Project state

On resume check the matching PR first. Report open PR draft status, checks and feedback.
Offer to address feedback. Act only on request. Stop if just waiting for review.

| Evidence | Next action |
| --- | --- |
| Missing or unusable docs/agents/issue-tracker.md | Setup. If already installed, use Upstream setup for the missing configuration, then Setup again. Prefer Local markdown for internal tickets and preserve external integrations. |
| Merged PR | Offer Cleanup for remaining resources. If symptoms persist, clarify whether this is the same defect or a new one first. |
| PR closed without merge | Ask how to proceed before resuming. |
| No product code yet | Design around purpose, users and first version. Research first if comparing stacks. |
| Interrupted work or uncertain activity | Reconcile changes and ownership before scheduling work. Resume only confirmed, eligible work. |
| Branch checked out elsewhere | Continue there after checking ownership, then apply the following rows. |
| Map with open questions | Map. |
| Settled map without spec | Specification from map. |
| Spec awaiting decomposition, even with a ticketless plan | Tickets from spec. |
| Only manual checks remain | User checks and reports back. |
| Ready approved tickets | Next eligible ticket per tracker or One run below. Pending manual checks alone need not block others. |
| Other unfinished tickets | Identify blockers or resume confirmed unfinished work. Never restart workers blindly. |
| All tickets done or standalone work verified | Fresh Review unless covered or exempt. Offer Ship for unpublished changes or a missing PR. Otherwise report remaining steps and leave merge to the user. |
| Idle default branch with no explicit or contextual task | First eligible backlog item in priority order, Design from its file for an unsettled idea. Otherwise use readiness below. |

Offer One run only for at least two independent ready tickets with isolated workers and
no active workers. On resume verify completed work against Git first. Prefer sequential
Implementation for critical or overlapping edits and dependency chains.

Review the whole committed branch after the last ticket unless already covered or exempt.
Pinned implement reviews before committing, so a three-dot diff against HEAD can miss edits.
Count a final One run review if it covers the shipped changes. Recheck later edits.
For a requested follow-up use Revision in a fresh session. Review behaviour changes against
the commit immediately before the revision if the earlier work was already reviewed.

## Readiness

Check relevant code, tests and history. Revisit only doubtful findings. Separate symptoms,
hypotheses and confirmed causes. Clarify the goal first if it determines what to test.
Before settling on a solution, check assumptions that could change it using the smallest
useful test, preferably a reported example. State evidence gaps. For substantial unknowns
propose a bounded investigation or research ticket and keep dependent choices provisional.

| Need | Action |
| --- | --- |
| Local facts or feasibility | Explore using code, data or a bounded technical experiment. |
| Unexplained defect or regression | Diagnosis. Confirm simple causes directly. Check the symptoms regardless of issue type. |
| Substantial external primary-source investigation | Research. Check isolated facts directly. |
| Throwaway UI or interactive logic demonstration | Prototype with explicit consent. |
| Working code is hard to change | Architecture. |
| Domain terms need agreement | Terminology. |
| One or two simple questions only the user can answer | Ask directly. |
| Interdependent product or design choices | Interview. Use Terminology for lasting decisions. Offer manual Design for an explicit interview with docs. |

Handle routine engineering choices locally. When asking, explain trade-offs and recommend
an option when evidence supports it. After investigation reassess here in the same session.
Skip interviews when decisions are settled.

For a bare bug reference or diagnosis alone, reuse valid findings, report the cause or
uncertainty and stop before fixing. Suggest a fix when supported. An explicit fix request
permits the full Diagnosis cycle within scope. For manual standalone fixes use the existing
fix branch or create `fix/<slug>` from the verified target before diagnostic edits.
Inside a ticket stay on its branch.

Choose by outcome regardless of issue, file, test or acceptance criterion count.
Check the original outcome when possible. Disclose gaps and never claim an unresolved fix.

| Ready work | Action |
| --- | --- |
| Clear, local, low-risk, easily verified edit | Direct. Skip planning. If unsure use Implementation. |
| One coherent outcome feasible in one pass | Short → Implementation. |
| Outcomes worth splitting, substantial dependencies or too much for one pass | Full → sketch the split and offer Specification or Tickets. Reuse existing artifacts. |

## Prompts

Render commands as `/implement` in Claude Code, `$implement` in Codex CLI or
`/skill:implement` in Pi. Substitute the skill, actual paths and arguments.
Check the selected skill's installed `SKILL.md` through links, CLI discovery and policy.
A glob miss is inconclusive. After switching try a fresh launch before repair.
If missing, recommend setup-ai-sdlc, offer permitted alternatives and wait for a choice.
Respect installed restrictions. Offer manual commands and stop. Only the user invokes start, Setup, Design,
Specification, Tickets, Implementation, One run, Ship and Cleanup. Never auto-publish or change PR state.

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
