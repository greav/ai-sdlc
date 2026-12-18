# Prepare a linked checkout

Run the installed helper from the main checkout or a linked checkout of the same repository.
Use the actual main skill path, even if the target cannot yet discover it.

```sh
helper=/absolute/main/.agents/skills/start/scripts/worktree.py
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example --dry-run
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example --check
```

Fetch remote targets first. To restore an existing branch, use its verified tip as the base.
For later checks the base must still be an ancestor of the branch. Relative paths start at the main
checkout. For project-specific creation run the project tool first. If it needs an existing checkout, use `--checkout-only` first, run project setup,
then repeat without that option. The helper never launches project setup. Check mode only verifies.
Use `--dry-run` for unfamiliar setups, unusual links or broad include patterns. It checks
source ignore rules before creation. Omit `--checkout-only` to preview resources.
The target's own ignore rules are checked once the checkout exists. Locked worktrees and
unfinished Git operations block reuse. Verify permissions and assigned inputs in the session.

Prepare the shared main `.scratch` directory when needed. Keep personal resources ignored in main.
The helper can add exact local Git exclusions for links when directory-only rules miss them.
An ignored alias to a tracked skill points to the target checkout's version. If that branch
removed the skill, the alias stays absent. The helper refuses conflicting existing links.
It links personal skills individually, shares scratch and reads Claude's project and local
`worktree.symlinkDirectories`. The helper accepts repository-relative files and directories,
reports absent optional paths and rejects broken links. Keep mixed roots out of that setting.
Configured links take precedence over `.worktreeinclude`, which copies selected ignored regular
files independently and preserves existing copies. Other personal documents are linked.
Ignored `docs/agents/` and `docs/adr/` are linked as directories when neither branch tracks
their contents and no copy is selected. Mixed directories, existing real directories in the
destination and source directories containing symlinks use individual links by default.
Name environment files and common credential files such as `.npmrc`, `credentials.json` and
`*.pem` explicitly by path. Matching is filename-based. Review wildcard selections in dry-run
for other sensitive files. The helper includes personal Markdown in `.claude/rules/`. Check
other relative imports separately. Resolve broken links and ownership conflicts before retrying.
