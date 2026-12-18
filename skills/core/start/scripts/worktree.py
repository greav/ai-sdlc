"""Create or inspect one linked checkout from within the same repository."""

import argparse
import subprocess
import sys
from pathlib import Path


def git(root, *args):
    result = subprocess.run(["git", "--no-optional-locks", "-C", root, *args],
                            text=True, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"git {args[0]} failed in {root}: {args[1:]}")
    return result.stdout.rstrip("\n")


def checkout(args):
    listing = git(".", "worktree", "list", "--porcelain", "-z")
    trees = {}
    for record in listing.rstrip("\0").split("\0\0"):
        fields = record.split("\0")
        trees[Path(fields[0][len("worktree "):])] = fields[1:]
    main = next(iter(trees))
    requested = main / args.path
    if requested.is_symlink():
        raise ValueError(f"Destination is a symlink: {requested}")
    path = requested.resolve()
    metadata = Path(git(main, "rev-parse", "--absolute-git-dir"))
    if metadata in (path, *path.parents) or ".git" in path.parts:
        raise ValueError(f"Destination inside Git metadata: {path}")
    if path == main or "bare" in trees[main]:
        raise ValueError("Expected a linked checkout separate from the main checkout")
    branch = args.branch
    ref = "refs/heads/" + branch
    git(main, "check-ref-format", ref)
    if branch.startswith("-") or git(main, "check-ref-format", "--branch", branch) != branch:
        raise ValueError(f"Invalid branch: {branch}")
    for other, fields in trees.items():
        if other != path and "branch " + ref in fields:
            raise ValueError(f"{branch} already checked out at {other}")
    base = git(main, "rev-parse", "--verify", "--end-of-options", args.base + "^{commit}")
    exists = ref in git(main, "for-each-ref", "--format=%(refname)", ref).splitlines()
    if exists:
        git(main, "merge-base", "--is-ancestor", base, ref)
    if path not in trees:
        if args.check:
            raise ValueError(f"No registered worktree at {path}")
        if path.exists() and (not path.is_dir() or any(path.iterdir())):
            raise ValueError(f"Occupied destination: {path}")
        if args.dry_run:
            print(f"Would create {path} on {branch} from {ref if exists else base}")
            return
        if main / ".worktrees" in path.parents:
            exclude = metadata / "info/exclude"
            if exclude.is_symlink() or exclude.parent.is_symlink():
                raise ValueError(f"Unsafe exclude path: {exclude}")
            if not exclude.exists() or b"/.worktrees/" not in exclude.read_bytes().splitlines():
                exclude.parent.mkdir(exist_ok=True)
                with exclude.open("ab") as output:
                    output.write(b"\n/.worktrees/\n")
            git(main, "check-ignore", "-q", str(path) + "/")
        start = [path, branch] if exists else ["-b", branch, path, base]
        git(main, "worktree", "add", *start)
    common = git(path, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if (Path(git(path, "rev-parse", "--show-toplevel")) != path
            or Path(common) != metadata):
        raise ValueError(f"Wrong repository or checkout root at {path}")
    if git(path, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"):
        raise ValueError(f"Uncommitted work at {path}")
    if "detached" in trees.get(path, []) and not args.check:
        expected = git(main, "rev-parse", ref) if exists else base
        if git(path, "rev-parse", "HEAD") != expected:
            raise ValueError(f"Detached HEAD at {path} differs from expected tip {expected}")
        if args.dry_run:
            print(f"Would attach {path} to {branch} at {expected}")
            return
        switch = ["--no-guess", branch] if exists else ["-c", branch, base]
        git(path, "switch", *switch)
    if git(path, "symbolic-ref", "HEAD") != ref:
        raise ValueError(f"Expected {path} on {branch}")
    git(path, "merge-base", "--is-ancestor", base, "HEAD")
    print(f"{path} on {args.branch} (base {base})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="required ancestor or new branch starting point")
    parser.add_argument("--path", required=True, help="absolute or relative to main checkout")
    parser.add_argument("--branch", required=True, help="local branch name")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="preview without writing")
    mode.add_argument("--check", action="store_true", help="verify without writing")
    try:
        checkout(parser.parse_args())
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit(str(error))
