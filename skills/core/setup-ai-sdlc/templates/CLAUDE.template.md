# <project>

<One or two sentences: what this is and who uses it.>

## Implementation

For `implement` and `implement-spec`, including direct calls, read and follow
`docs/agents/build.md` in full before switching branches, editing or delegating.
Stop if unavailable. Project rules override conflicting skill defaults.

## Structure

\<Project-specific: the layers or modules, what may depend on what, how things are named.>

## Branches

Name a branch `<type>/<slug>`: type is `feat`, `fix`, `refactor`, `docs`, `test` or `chore`; the slug is a
few lowercase words joined by hyphens, in the glossary's terms. When the work has a folder in `.scratch/`,
use its name as the initial slug. Keep the folder stable on rename. A single ticket may be built on a short-lived branch of its own, which is
merged into the feature's branch and then deleted. Never commit feature work to the default branch.

## Backlog

Work found along the way that the current plan does not cover — an idea, a bug, a task — is neither done
on the side nor left in the chat: propose it as an item of `.scratch/backlog/`, and write it once the user
agrees. The format and the rules are in the `## Backlog` section of `docs/agents/issue-tracker.md`.

## Domain document edits

Workers report proposed glossary and ADR changes to the coordinator. Only the coordinator
writes them during parallel builds. Before editing, re-read the current document and check
for equivalent terms or decisions. Make targeted edits and reconcile concurrent changes.
Recheck the next ADR number immediately before creation. Never overwrite an existing ADR.
Keep tracked documents on the task branch and respect explicit copy rules. For personal docs,
edit the verified link target. For a new personal document without a shared directory link,
verify the path is ignored before creating it in the project's personal store (by default
the main checkout). Link it into the worktree without replacing files. In mixed directories
link individual files.

## Guidance skills

Invoke the matching skill before writing or changing such code. The reviewer checks the same rules through
`CODING_STANDARDS.md`.

- Code that reads or writes the database → `sql-persistence`
- Code that calls a remote API → `http-integration`

## Configuration

\<Project-specific: where configuration lives, how it reaches each class.>

## Testing

\<Project-specific: what runs, what is required before a change is considered done.>
