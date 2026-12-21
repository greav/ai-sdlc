"""Create or inspect one linked checkout from within the same repository."""

import argparse
import json
import os
import shutil
import stat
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


def validate_resource_path(rel):
    if (not rel.parts or rel.is_absolute() or ".." in rel.parts or ".git" in rel.parts
            or any(c in str(rel) for c in "*?[]\\") or not str(rel).isprintable()
            or str(rel).endswith(" ")):
        raise ValueError(f"Unsafe resource path: {rel!r}")


def configured_links(main):
    links = set()
    scratch = Path(".scratch")
    if (main / scratch).exists() or (main / scratch).is_symlink():
        links.add(scratch)
    for name in ("settings.json", "settings.local.json"):
        config = main / ".claude" / name
        if not config.exists() and not config.is_symlink():
            continue
        settings = json.loads(config.read_text())
        if not isinstance(settings, dict) or not isinstance(settings.get("worktree", {}), dict):
            raise ValueError(f"Invalid worktree configuration in {config}")
        entries = settings.get("worktree", {}).get("symlinkDirectories", [])
        if not isinstance(entries, list) or not all(isinstance(p, str) for p in entries):
            raise ValueError(f"Invalid symlinkDirectories in {config}")
        for entry in entries:
            rel = Path(entry)
            validate_resource_path(rel)
            source = main / rel
            try:
                mode = source.stat().st_mode
            except FileNotFoundError:
                if any(p.is_symlink() and not p.exists() for p in (source, *source.parents)):
                    raise ValueError(f"Broken configured link: {source}")
                print(f"Skipping missing optional path: {rel}", file=sys.stderr)
                continue
            if not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
                raise ValueError(f"Expected a file or directory: {source}")
            links.add(rel)

    return links


def included_copies(main, occupied):
    include = main / ".worktreeinclude"
    if not include.exists():
        return set()
    ignored = paths(main, "ls-files", "-z", "-oi", "--exclude-standard")
    selected = paths(main, "ls-files", "-z", "-oi", f"--exclude-from={include}")
    named = {line.lstrip("/") for line in include.read_text().splitlines()}
    return {rel for rel in (ignored & selected) - occupied
            if not requires_literal_path(rel) or str(rel) in named}


def resources(main, target_files, destination, *, dry_run):
    tracked = paths(main, "ls-files", "-z")
    owned = tracked | target_files
    target_owned = target_files | {parent for item in target_files for parent in item.parents}
    occupied = target_owned | tracked | {parent for item in tracked for parent in item.parents}
    links = configured_links(main)
    skill_roots = {Path(root, "skills") for root in (".agents", ".claude", ".pi", ".codex")}
    # A formerly personal link can outlive promotion to a tracked skill in main.
    # Such links disappear from the setup plan, so validate them before filtering.
    for rel in occupied - target_owned:
        if rel.parent in skill_roots and (destination / rel).is_symlink():
            raise ValueError(f"Stale link to main-only team skill: {destination / rel}")
    for root in sorted(skill_roots):
        folder = main / root
        if folder.is_dir():
            for item in folder.iterdir():
                rel = item.relative_to(main)
                if (item.is_dir() or item.is_symlink()) and rel not in occupied:
                    links.add(rel)

    copies = included_copies(main, occupied)
    for name in ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "AGENTS.override.md",
                 "CODING_STANDARDS.md", "GLOSSARY.md"):
        item = main / name
        if (item.exists() or item.is_symlink()) and Path(name) not in occupied | copies:
            links.add(Path(name))
    for root in ("docs/agents", "docs/adr", ".claude/rules"):
        folder = main / root
        rel_root = Path(root)
        if rel_root in links:
            continue
        if folder.is_symlink() and not folder.exists():
            raise ValueError(f"Broken documentation link: {folder}")
        # Share new documents too, unless a branch owns part of the tree, a copy
        # was requested, or an earlier setup already populated a real directory.
        dest = destination / root
        if (root != ".claude/rules" and folder.is_dir() and rel_root not in occupied
                and not any(rel_root in item.parents for item in copies)
                and (dest.is_symlink() or not dest.exists()) and ignored(main, rel_root)
                and not any(item.is_symlink() for item in folder.rglob("*"))):
            links.add(rel_root)
            continue
        for item in folder.rglob("*"):
            if root == ".claude/rules" and item.suffix.lower() != ".md":
                continue
            rel = item.relative_to(main)
            if (item.is_file() or item.is_symlink()) and rel not in occupied | copies:
                links.add(rel)

    if dry_run:
        overlaps = {part for item in copies for part in (item, *item.parents) if part in links}
        for rel in sorted(overlaps):
            print(f"Link takes precedence over .worktreeinclude: {rel}")
    for rel in sorted(links | copies):
        validate_resource_path(rel)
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
    # Git cannot check a path below a symlink (e.g. .agents/skills -> ../.claude/skills).
    for parent in reversed(rel.parents):
        if (root / parent).is_symlink():
            rel = parent
            break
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


def idle_blocker(path, fields):
    if any(field == "locked" or field.startswith("locked ") for field in fields):
        return f"Locked worktree: {path}"
    gitdir = Path(git(path, "rev-parse", "--absolute-git-dir"))
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "REBASE_HEAD",
                   "rebase-apply", "rebase-merge", "sequencer", "BISECT_START", "index.lock"):
        if (gitdir / marker).exists():
            return f"Unfinished Git operation at {path}: {marker}"


def prepare(main, path, metadata, args, preview=None):
    target_files = (paths(main, "ls-tree", "-rz", "--name-only", preview) if preview
                    else paths(path, "ls-files", "-z"))
    plan = dict(resources(main, target_files, path, dry_run=args.dry_run))
    if not preview:
        changes = git(path, "status", "--porcelain", "-z", "--untracked-files=all",
                      "--ignore-submodules=none").split("\0")
        allowed = {"?? " + str(rel) for rel in plan if (path / rel).is_symlink()}
        if any(change and change not in allowed for change in changes):
            if not args.check:
                raise ValueError(f"Uncommitted work at {path}")
            print(f"Warning: uncommitted work at {path}", file=sys.stderr)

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
                    if os.fstat(source.fileno()).st_mode & stat.S_IXUSR:
                        os.fchmod(output.fileno(), 0o700)
                output.flush()
                os.link(output.name, dest)


def worktree_paths(request):
    listing = git(".", "worktree", "list", "--porcelain", "-z")
    trees = {}
    for record in listing.rstrip("\0").split("\0\0"):
        fields = record.split("\0")
        trees[Path(fields[0][len("worktree "):])] = fields[1:]
    main = next(iter(trees))
    requested = main / request
    for component in (requested, *requested.parents):
        if (sys.platform == "darwin" and component in (Path("/tmp"), Path("/var"))
                and component.resolve() == Path("/private") / component.name):
            continue
        if component.is_symlink():
            raise ValueError(f"Destination traverses a symlink: {component}")
    path = requested.resolve()
    if any(tree != main and tree in path.parents for tree in trees):
        raise ValueError(f"Nested linked checkout: {path}")
    metadata = Path(git(main, "rev-parse", "--absolute-git-dir"))
    if metadata in (path, *path.parents) or ".git" in path.parts:
        raise ValueError(f"Destination inside Git metadata: {path}")
    if path == main or "bare" in trees[main]:
        raise ValueError("Expected a linked checkout separate from the main checkout")
    return trees, main, path, metadata


def checkout(args):
    trees, main, path, metadata = worktree_paths(args.path)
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
        nested = {f"/{root}/" for root in (".claude/worktrees", ".worktrees")
                  if main / root in path.parents}
        if nested:
            ensure_exclusions(metadata, nested, dry_run=args.dry_run)
        if args.dry_run:
            print(f"Would create {path} on {branch} from {ref if exists else base}")
            return
        if nested:
            git(main, "check-ignore", "-q", str(path) + "/")
        start = [path, branch] if exists else ["-b", branch, path, base]
        git(main, "worktree", "add", *start)
    blocker = idle_blocker(path, trees.get(path, []))
    if blocker:
        if not args.check:
            raise ValueError(blocker)
        print(blocker, file=sys.stderr)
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
    if blocker:
        raise ValueError("Checkout unavailable for reuse")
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
