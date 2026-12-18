# Prepare a linked checkout

Run the installed helper from the main checkout or a linked checkout of the same repository.
Use the actual main skill path, even if the target cannot yet discover it.

```sh
helper=/absolute/main/.agents/skills/start/scripts/worktree.py
python3 "$helper" --base origin/main --branch feat/example --path .worktrees/example --dry-run
python3 "$helper" --base origin/main --branch feat/example --path .worktrees/example
python3 "$helper" --base origin/main --branch feat/example --path .worktrees/example --check
```

Fetch the chosen base first. For resume use the original base commit, which must be an ancestor
of the branch. Relative paths start at the main checkout. For project-specific creation run the
project tool first. If it needs an existing checkout, use `--checkout-only` first, run project setup,
then repeat without that option. The helper never launches project setup. Check mode only verifies.
Dry-run checks that personal resources are ignored in main before creating a branch.
The target's own ignore rules are checked once the checkout exists. Locked worktrees and
unfinished Git operations block reuse. Verify permissions and assigned inputs in the session.

Prepare the shared main `.scratch` directory when needed. Keep personal resources ignored in main.
The helper can add exact local Git exclusions for links when directory-only rules miss them.
An ignored alias to a tracked skill points to the target checkout's version. If that branch
removed the skill, the alias stays absent. The helper refuses conflicting existing links.
It links personal skills individually, shares scratch and reads Claude's project and local
`worktree.symlinkDirectories`. Use repository-relative directories. Keep mixed team and personal
roots out of that setting. Ignored regular files matching Git patterns in `.worktreeinclude` are
copied unless linked. Existing copies must be independent regular files and retain their edits.
Name environment files and common credential files such as `.npmrc`, `credentials.json` and
`*.pem` explicitly by path. Matching is filename-based. Review wildcard selections in dry-run
for other sensitive files. The helper includes personal Markdown in `.claude/rules/`. Check
other relative imports separately. Resolve broken links and ownership conflicts before retrying.
