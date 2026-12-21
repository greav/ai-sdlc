# Prepare a linked checkout

Run the installed helper from the main checkout or a linked checkout of the same repository.
Use the actual main skill path, even if the target cannot yet discover it.

```sh
helper=/absolute/main/.agents/skills/worktree/scripts/worktree.py
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example --dry-run
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example
python3 "$helper" --base origin/main --branch feat/example --path .claude/worktrees/example --check
```

Fetch remote targets first. For resumed work or restoration, use the verified existing
branch tip as the base. Relative paths start at the main checkout. Follow the project's
creation procedure. If setup needs a checkout, create with `--checkout-only`, run project
setup, then repeat without that option. The helper never launches project setup.

Use `--check` for read-only diagnostics. It warns on dirty attached trees and still checks
resources. Locks and unfinished operations block reuse and return failure even if resources
pass. Setup refuses dirty trees. Verify permissions and assigned inputs in the session.

Use `--dry-run` for unfamiliar setups, unusual links or broad include patterns. It checks
source ignore rules before creation and reports links overriding copies. Omit
`--checkout-only` to preview resources. Target ignore rules require an existing checkout.

Prepare the shared main `.scratch` directory when needed. Keep personal resources ignored in main.
The helper can add exact local Git exclusions for links when directory-only rules miss them.
An ignored alias to a tracked skill points to the target checkout's version. If that branch
removed the skill, the alias stays absent. If a personal skill becomes tracked in main,
the helper rejects stale links in older checkouts and leaves them for inspection.
It links personal skills individually, shares scratch and reads Claude's project and local
`worktree.symlinkDirectories`. The helper accepts repository-relative files and directories,
reports absent optional paths and rejects broken links. Keep mixed roots out of that setting.
Configured links take precedence over `.worktreeinclude`, which copies selected ignored regular
files independently and preserves existing copies. New copies are private and retain
the source owner's execute bit. Other personal documents are linked.
Ignored `docs/agents/` and `docs/adr/` are linked as directories when neither branch tracks
their contents and no copy is selected. Mixed directories, existing real directories in the
destination and source directories containing symlinks use individual links by default.
Name environment files and common credential files such as `.npmrc`, `credentials.json` and
`*.pem` explicitly by path. Matching is filename-based. Review wildcard selections in dry-run
for other sensitive files. The helper includes personal Markdown in `.claude/rules/`. Check
other relative imports separately. Resolve broken links and ownership conflicts before retrying.
