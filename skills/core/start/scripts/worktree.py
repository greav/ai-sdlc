"""Create or inspect one linked checkout from within the same repository."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def git(root, *args):
    result = subprocess.run(["git", "--no-optional-locks", "-C", root, *args],
                            text=True, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"git {args[0]} failed in {root}: {args[1:]}")
    return result.stdout.rstrip("\n")


def paths(root, *args):
    return {Path(p) for p in git(root, *args).split("\0") if p}


def requires_literal_path(rel):
    name = rel.name.lower()
    return (name.startswith((".env", "credentials.", "secrets.", "id_rsa", "id_dsa",
                             "id_ed25519", "id_ecdsa"))
            or name in {".npmrc", ".netrc", ".pypirc", ".git-credentials", "credentials"}
            or name.endswith((".pem", ".key", ".p12", ".pfx"))
            or any(part in {".ssh", ".aws", ".gnupg"} for part in rel.parts))


def resources(main, target_files):
    tracked = paths(main, "ls-files", "-z")
    owned = tracked | target_files
    target_owned = target_files | {parent for item in target_files for parent in item.parents}
    occupied = target_owned | tracked | {parent for item in tracked for parent in item.parents}
    links = set()
    scratch = Path(".scratch")
    if (main / scratch).exists() or (main / scratch).is_symlink():
        links.add(scratch)
    for name in ("settings.json", "settings.local.json"):
        config = main / ".claude" / name
        if not config.exists():
            continue
        settings = json.loads(config.read_text())
        if not isinstance(settings, dict) or not isinstance(settings.get("worktree", {}), dict):
            raise ValueError(f"Invalid worktree configuration in {config}")
        entries = settings.get("worktree", {}).get("symlinkDirectories", [])
        if not isinstance(entries, list) or not all(isinstance(p, str) for p in entries):
            raise ValueError(f"Invalid symlinkDirectories in {config}")
        for entry in entries:
            rel = Path(entry)
            if (not rel.parts or rel.is_absolute() or ".." in rel.parts or ".git" in rel.parts
                    or not (main / rel).is_dir()):
                raise ValueError(f"Unsafe or missing directory in {config}: {entry}")
            links.add(rel)

    for root in (".agents", ".claude", ".pi", ".codex"):
        folder = main / root / "skills"
        if folder.is_dir():
            for item in folder.iterdir():
                rel = item.relative_to(main)
                if (item.is_dir() or item.is_symlink()) and rel not in occupied:
                    links.add(rel)

    copies = set()
    include = main / ".worktreeinclude"
    if include.exists():
        ignored = paths(main, "ls-files", "-z", "-oi", "--exclude-standard")
        selected = paths(main, "ls-files", "-z", "-oi", f"--exclude-from={include}")
        named = {line.lstrip("/") for line in include.read_text().splitlines()}
        copies = {rel for rel in (ignored & selected) - occupied
                  if not requires_literal_path(rel) or str(rel) in named}
    for name in ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "AGENTS.override.md",
                 "CODING_STANDARDS.md", "GLOSSARY.md"):
        item = main / name
        if (item.exists() or item.is_symlink()) and Path(name) not in occupied | copies:
            links.add(Path(name))
    for root in ("docs/agents", "docs/adr", ".claude/rules"):
        for item in (main / root).rglob("*"):
            if root == ".claude/rules" and item.suffix.lower() != ".md":
                continue
            rel = item.relative_to(main)
            if (item.is_file() or item.is_symlink()) and rel not in occupied | copies:
                links.add(rel)

    for rel in sorted(links | copies):
        if (any(c in str(rel) for c in "*?[]\\") or not str(rel).isprintable()
                or str(rel).endswith(" ") or ".git" in rel.parts):
            raise ValueError(f"Unsafe resource path: {rel!r}")
        if any(parent in links for parent in rel.parents):
            continue
        if rel in occupied or any(parent in owned for parent in rel.parents):
            raise ValueError(f"Tracked path conflict: {rel}")
        # An ignored alias can point at a team resource under a different skill root.
        # Resolve ownership before deciding whether to share anything from main.
        if rel not in links:
            yield rel, ("copy", rel)
            continue
        resolved = (main / rel).resolve(strict=True)
        canonical = resolved.relative_to(main) if main in resolved.parents else None
        if canonical in occupied:
            yield rel, ("alias" if canonical in target_owned else "removed", canonical)
        else:
            yield rel, ("link", rel)


def ignored(root, rel):
    result = subprocess.run(["git", "--no-optional-locks", "-C", root,
                             "check-ignore", "-q", "--", rel])
    if result.returncode not in (0, 1):
        raise ValueError(f"Cannot check ignore rules for {root / rel}")
    return result.returncode == 0


def ensure_exclusions(metadata, rules, *, dry_run):
    if not rules:
        return
    exclude = metadata / "info/exclude"
    if exclude.is_symlink() or exclude.parent.is_symlink():
        raise ValueError(f"Unsafe exclude path: {exclude}")
    existing = set(exclude.read_bytes().splitlines()) if exclude.exists() else set()
    missing = {rule.encode() for rule in rules} - existing
    if missing and not dry_run:
        exclude.parent.mkdir(exist_ok=True)
        with exclude.open("ab") as output:
            output.write(b"\n" + b"\n".join(sorted(missing)) + b"\n")


def require_idle(path, fields):
    if any(field == "locked" or field.startswith("locked ") for field in fields):
        raise ValueError(f"Locked worktree: {path}")
    gitdir = Path(git(path, "rev-parse", "--absolute-git-dir"))
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "REBASE_HEAD",
                   "rebase-apply", "rebase-merge", "sequencer", "BISECT_START", "index.lock"):
        if (gitdir / marker).exists():
            raise ValueError(f"Unfinished Git operation at {path}: {marker}")


def prepare(main, path, metadata, args, preview=None):
    target_files = (paths(main, "ls-tree", "-rz", "--name-only", preview) if preview
                    else paths(path, "ls-files", "-z"))
    plan = dict(resources(main, target_files))
    if not preview:
        changes = git(path, "status", "--porcelain", "-z", "--untracked-files=all",
                      "--ignore-submodules=none").split("\0")
        allowed = {"?? " + str(rel) for rel in plan if (path / rel).is_symlink()}
        if any(change and change not in allowed for change in changes):
            raise ValueError(f"Uncommitted work at {path}")

    pending = []
    excludes = set()
    for rel, (action, canonical) in plan.items():
        dest = path / rel
        if action == "removed":
            if dest.is_symlink() or dest.exists():
                raise ValueError(f"Alias to removed team resource: {dest}")
            continue
        source = main / rel
        resolved = source.resolve(strict=True)
        if action == "alias" and not preview:
            resolved = (path / canonical).resolve(strict=True)
            if resolved != path / canonical or resolved.is_dir() != source.is_dir():
                raise ValueError(f"Incompatible team resource: {path / canonical}")
        if metadata in (resolved, *resolved.parents) or resolved == main or resolved in main.parents:
            raise ValueError(f"Unsafe source: {source}")
        if not os.access(source, os.R_OK | (os.X_OK if source.is_dir() else 0)):
            raise ValueError(f"Unreadable source: {source}")
        if action == "copy" and (source.is_symlink() or not source.is_file()):
            raise ValueError(f"Expected regular file: {source}")
        if any((path / parent).is_symlink() for parent in rel.parents):
            if action in ("link", "alias") and dest.resolve(strict=True) == resolved:
                continue
            raise ValueError(f"Redirected destination: {dest}")
        # Source rules are known before creation. Target rules require a checkout.
        if preview or not ignored(path, rel):
            if args.check:
                raise ValueError(f"Not ignored: {rel}")
            if not ignored(main, rel):
                raise ValueError(f"Resource must be ignored in the main checkout: {rel}")
            if not preview:
                excludes.add(rel)
        if dest.is_symlink():
            if action not in ("link", "alias") or dest.resolve(strict=True) != resolved:
                raise ValueError(f"Conflicting link: {dest}")
        elif dest.exists():
            if action != "copy" or not dest.is_file() or dest.samefile(source):
                raise ValueError(f"Occupied destination: {dest}")
        elif args.check:
            raise ValueError(f"Missing {action}: {dest}")
        elif args.dry_run:
            if action == "alias":
                print(f"Would link {rel} to checkout-local {canonical}")
            else:
                print(f"Would {action} {rel}")
        else:
            pending.append((rel, action, canonical))
    ensure_exclusions(metadata, {f"/{rel}" for rel in excludes}, dry_run=args.dry_run)
    if args.dry_run or preview:
        return
    for rel in excludes:
        git(path, "check-ignore", "-q", "--", rel)
    for rel, action, canonical in pending:
        dest = path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if action == "alias":
            dest.symlink_to(os.path.relpath(path / canonical, dest.parent))
        elif action == "link":
            dest.symlink_to(main / rel)
        else:
            # Expose only a complete file, without replacing a concurrent writer.
            with tempfile.NamedTemporaryFile(dir=dest.parent) as output:
                with (main / rel).open("rb") as source:
                    shutil.copyfileobj(source, output)
                output.flush()
                os.link(output.name, dest)


def checkout(args):
    listing = git(".", "worktree", "list", "--porcelain", "-z")
    trees = {}
    for record in listing.rstrip("\0").split("\0\0"):
        fields = record.split("\0")
        trees[Path(fields[0][len("worktree "):])] = fields[1:]
    main = next(iter(trees))
    requested = main / args.path
    for component in (requested, *requested.parents):
        if (sys.platform == "darwin" and component in (Path("/tmp"), Path("/var"))
                and component.resolve() == Path("/private") / component.name):
            continue
        if component.is_symlink():
            raise ValueError(f"Destination traverses a symlink: {component}")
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
        if not args.checkout_only:
            prepare(main, path, metadata, args, ref if exists else base)
        nested = main / ".worktrees" in path.parents
        if nested:
            ensure_exclusions(metadata, {"/.worktrees/"}, dry_run=args.dry_run)
        if args.dry_run:
            print(f"Would create {path} on {branch} from {ref if exists else base}")
            return
        if nested:
            git(main, "check-ignore", "-q", str(path) + "/")
        start = [path, branch] if exists else ["-b", branch, path, base]
        git(main, "worktree", "add", *start)
    require_idle(path, trees.get(path, []))
    common = git(path, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if (Path(git(path, "rev-parse", "--show-toplevel")) != path
            or Path(common) != metadata):
        raise ValueError(f"Wrong repository or checkout root at {path}")
    if args.checkout_only or "detached" in trees.get(path, []):
        if git(path, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"):
            raise ValueError(f"Uncommitted work at {path}")
    if "detached" in trees.get(path, []) and not args.check:
        expected = git(main, "rev-parse", ref) if exists else base
        if git(path, "rev-parse", "HEAD") != expected:
            raise ValueError(f"Detached HEAD at {path} differs from expected tip {expected}")
        if not args.checkout_only:
            prepare(main, path, metadata, args, expected)
        if args.dry_run:
            print(f"Would attach {path} to {branch} at {expected}")
            return
        switch = ["--no-guess", branch] if exists else ["-c", branch, base]
        git(path, "switch", *switch)
    if git(path, "symbolic-ref", "HEAD") != ref:
        raise ValueError(f"Expected {path} on {branch}")
    git(path, "merge-base", "--is-ancestor", base, "HEAD")
    if not args.checkout_only:
        prepare(main, path, metadata, args)
    print(f"{path} on {args.branch} (base {base})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="required ancestor or new branch starting point")
    parser.add_argument("--path", required=True, help="absolute or relative to main checkout")
    parser.add_argument("--branch", required=True, help="local branch name")
    parser.add_argument("--checkout-only", action="store_true", help="defer resource setup")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="preview without writing")
    mode.add_argument("--check", action="store_true", help="verify without writing")
    try:
        checkout(parser.parse_args())
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit(str(error))
