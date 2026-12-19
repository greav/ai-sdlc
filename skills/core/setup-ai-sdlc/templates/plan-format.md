## Feature plan

Create or extend one `.scratch/<slug>/PLAN.md` only for a backlog claim, approved ticket
breakdown or decisions and state needed across sessions that other sources cannot recover.
A spec alone needs no plan. Omit empty sections. Keep the slug unique across shared
scratch and stable across branch renames and late issue binding. Reuse the investigation folder. Reading an issue, preliminary
discussion and a small standalone fix recoverable from Git need no plan.

Save useful findings alone in `.scratch/<slug>/investigation.md` with source IDs, evidence,
reproduction, cause or uncertainty, options and open questions as applicable. Link from an
existing plan. For a preliminary backlog finding a dated item comment can suffice.

Start new plans with the title and pointer below. Omit absent references.
Include one Implementation row once the repository is known. Use a stable, unambiguous repository
ID across worktrees, such as normalized `host/org/repo` or an absolute local remote path.
Never use a remote alias or checkout folder name alone. Use `—` for missing cells. Add Tickets only on decomposition.

```markdown
# <Feature title>

Follow the plan maintenance rules in `docs/agents/issue-tracker.md`.

Backlog: B287
External issue: TEAM-123
Spec: [spec.md](spec.md)
Investigation: [investigation.md](investigation.md)

## Implementation

| Repository | Branch | Target | PR |
| --- | --- | --- | --- |
| host/org/repo | fix/example | main | — |

## Tickets

| #  | Ticket                         | Blocked by | Model  | Status |
| -- | ------------------------------ | ---------- | ------ | ------ |
| 01 | [<title>](issues/01-<slug>.md) | —          | sonnet | todo   |
| 02 | [<title>](issues/02-<slug>.md) | 01         | opus   | todo   |

## Notes

- Open: <decision needed>
```

### Agreeing on checks with the tickets

For local decomposition, include verification in the breakdown review. For each ticket
that needs tests, name the public interface, the behaviour to check and what it misses.
Reuse explicit decisions in the spec. Ask for approval of the proposed checks together
with the split and blockers. Approval of a split alone does not approve unseen checks.

After approval, include a short **Verification** note in the ticket alongside its
acceptance criteria. For example, “Approved: exercise the public export API and check
the document text. This does not cover visual layout.” Keep the tracker template and
the plan table unchanged. Do not infer approval from ticket status or a test command.

Before writing tests, use only the approved boundaries. For missing, changed or unclear
coverage, ask about the affected boundary first. Keep existing tickets usable as written.

### Finding and maintaining a plan

Read these rules from the active repository root before each update, even for shared scratch.
Match repository and branch first, then explicit links, then unambiguous legacy `Branch:`
headers or slug claims. Keep inline guidance and tables without a Tickets heading usable
without migration. Ask about collisions. Skip other repositories. Report multi-repository
plans as unsupported and preserve them and their claims. All tickets inherit one repository.
Verify progress and merge state with Git and the PR host. Missing branches, unavailable hosts
and absent ticket tables prove no completion.

- Re-read shared files before targeted edits. Coordinate changes to the same entry and reconcile
  concurrent edits. Preserve implementation details, links, Notes and existing ticket IDs, paths,
  blockers, models and progress when adding tickets.
- The single-ticket agent or coordinator updates progress here. Workers report changes, tests,
  checks and decisions to the coordinator. Keep ticket file Status lines unchanged. Tick acceptance
  criteria there. Start as `todo`, set `in-progress` on start and `done` only after integration
  and verification. Keep outstanding manual checks unticked and tickets in progress. Record waived
  checks and remaining uncertainty in Notes.
- Continue with the first eligible todo ticket whose blockers are done or await only manual
  checks. Skip work depending on unresolved decisions or contradicted assumptions.
  During decomposition propose sonnet by default or opus for difficult tickets (unclear requirements,
  cross-module changes, concurrency, subtle domain logic). The user may override assignments.
- Keep durable decisions and deviations in Notes. Mark only material unresolved questions
  `Open:`, naming affected work and a brief recommendation when justified. Keep discussion
  in chat. Replace the question with the decision or evidence that made it obsolete.
  Flag prior work needing recheck. Preserve progress and IDs. Omit activity logs and derived status.
