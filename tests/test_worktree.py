import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/core/start/scripts/worktree.py"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


class CheckoutTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.main = Path(folder.name).resolve() / "main"
        self.main.mkdir()
        self.tree = self.main.parent / "feature tree"
        git(self.main, "init", "-q", "-b", "base")
        git(self.main, "config", "user.email", "test@example.org")
        git(self.main, "config", "user.name", "Test")
        (self.main / "file").write_text("base")
        git(self.main, "add", "file")
        git(self.main, "commit", "-qm", "base")
        git(self.main, "switch", "-qc", "triage")
        git(self.main, "commit", "--allow-empty", "-qm", "other")

    def helper(self, *flags, cwd=None, path=None, branch="task", base="base", fails=False):
        result = subprocess.run(
            [sys.executable, SCRIPT, "--base", base, "--path", path or self.tree,
             "--branch", branch, *flags],
            cwd=cwd or self.main, text=True, capture_output=True,
        )
        self.assertEqual(bool(result.returncode), fails, result.stderr + result.stdout)
        if fails:
            self.assertTrue(result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_create_from_explicit_base_preserves_main(self):
        (self.main / "file").write_text("staged")
        git(self.main, "add", "file")
        (self.main / "file").write_text("unstaged")
        (self.main / "notes").write_text("private")
        index = self.main / ".git/index"
        before = index.read_bytes()
        self.helper()
        self.assertEqual(git(self.tree, "branch", "--show-current"), "task")
        self.assertEqual(git(self.tree, "rev-parse", "HEAD"), git(self.main, "rev-parse", "base"))
        self.assertEqual(git(self.main, "branch", "--show-current"), "triage")
        self.assertEqual(index.read_bytes(), before)
        self.assertEqual((self.main / "file").read_text(), "unstaged")
        self.assertEqual((self.main / "notes").read_text(), "private")

    def test_restore_existing_tip_then_retry_from_linked_checkout(self):
        git(self.main, "branch", "task", "triage")
        self.helper()
        self.helper(cwd=self.tree)
        self.assertEqual(git(self.tree, "rev-parse", "HEAD"), git(self.main, "rev-parse", "triage"))
        self.helper(branch="different", fails=True)
        self.helper(path="another", fails=True)
        self.assertFalse((self.main / "another").exists())

    def test_read_only_modes_and_ignored_fallback_from_worker(self):
        self.helper()
        path = ".worktrees/child"
        target = self.main / path
        options = dict(cwd=self.tree, path=path, branch="child")
        exclude = self.main / ".git/info/exclude"
        before = exclude.read_bytes()
        self.assertIn(str(target), self.helper("--dry-run", **options))
        self.helper("--check", fails=True, **options)
        self.assertEqual(exclude.read_bytes(), before)
        self.assertFalse(target.parent.exists())
        self.assertFalse(git(self.main, "branch", "--list", "child"))
        self.helper(**options)
        self.assertFalse(git(self.main, "status", "--porcelain"))
        index = Path(git(target, "rev-parse", "--absolute-git-dir")) / "index"
        stamp = index.stat().st_mtime_ns
        self.helper("--check", **options)
        self.assertEqual(index.stat().st_mtime_ns, stamp)
        self.helper("--check", base="triage", fails=True, **options)
        self.helper("--check", branch="other", path=target, fails=True)

    def test_detached_reuse_requires_clean_and_no_unique_work(self):
        git(self.main, "worktree", "add", "-q", "--detach", self.tree, "base")
        notes = self.tree / "notes"
        notes.write_text("mine")
        self.helper(fails=True)
        self.assertEqual(notes.read_text(), "mine")
        notes.unlink()
        self.helper("--dry-run")
        self.helper("--check", fails=True)
        self.assertFalse(git(self.tree, "branch", "--show-current"))
        self.helper()
        self.assertEqual(git(self.tree, "branch", "--show-current"), "task")
        git(self.tree, "switch", "-q", "--detach")
        git(self.tree, "commit", "--allow-empty", "-qm", "unique")
        tip = git(self.tree, "rev-parse", "HEAD")
        self.helper(fails=True)
        self.assertEqual(git(self.tree, "rev-parse", "HEAD"), tip)
        self.assertFalse(git(self.tree, "branch", "--show-current"))

    def test_occupied_and_redirected_destinations_are_preserved(self):
        self.tree.mkdir()
        notes = self.tree / "notes"
        notes.write_text("mine")
        self.helper(fails=True)
        self.assertEqual(notes.read_text(), "mine")
        link = self.main / "elsewhere"
        link.symlink_to(self.tree / "missing")
        self.helper(path=link, fails=True)
        self.assertFalse(link.exists())
        self.helper(path=".git/checkout", fails=True)
        self.assertFalse(git(self.main, "branch", "--list", "task"))

    def test_resources_partial_project_setup_and_shared_scratch(self):
        scratch = self.main / ".scratch"
        scratch.mkdir()
        (scratch / "notes").write_text("private")
        skill = self.main / ".agents/skills/local"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("my skill")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n.scratch/\n.agents/skills/local/\n")
        self.helper("--checkout-only")
        indirect = self.tree.parent / "indirect"
        indirect.symlink_to(scratch)
        link = self.tree / ".scratch"
        link.symlink_to(indirect)
        self.helper("--check", fails=True)
        self.assertFalse((self.tree / ".agents").exists())
        self.helper()
        self.assertEqual(Path(os.readlink(link)), indirect)
        installed = self.tree / ".agents/skills/local"
        self.assertTrue(installed.samefile(skill))
        before = installed.lstat().st_ino
        self.helper()
        self.helper("--check", cwd=self.tree)
        self.assertEqual(installed.lstat().st_ino, before)
        self.assertFalse(git(self.tree, "status", "--porcelain"))
        git(self.main, "worktree", "remove", self.tree)
        self.assertEqual((scratch / "notes").read_text(), "private")

    def test_resources_mixed_ownership_on_both_branches(self):
        for root in (".claude/skills", "docs/agents"):
            for item in ("team", "removed"):
                folder = self.main / root / item
                folder.mkdir(parents=True)
                (folder / "data").write_text("main")
            (self.main / root / "personal").mkdir()
            (self.main / root / "personal/data").write_text("personal")
            git(self.main, "add", root + "/team", root + "/removed")
        git(self.main, "commit", "-qm", "shared")
        git(self.main, "branch", "task", "HEAD")
        self.helper("--checkout-only")
        for root in (".claude/skills", "docs/agents"):
            git(self.tree, "rm", "-qr", root + "/removed")
            (self.tree / root / "team/data").write_text("target")
        git(self.tree, "commit", "-qam", "customize")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n.claude/skills/personal/\ndocs/agents/personal/\nCLAUDE.local.md\n")
        (self.main / "CLAUDE.local.md").write_text("@docs/agents/personal/data")
        self.helper()
        self.helper("--check")
        self.assertEqual((self.tree / "CLAUDE.local.md").read_text(), "@docs/agents/personal/data")
        for root in (".claude/skills", "docs/agents"):
            self.assertFalse((self.tree / root / "removed").exists())
            self.assertEqual((self.tree / root / "team/data").read_text(), "target")
            self.assertEqual((self.tree / root / "personal/data").read_text(), "personal")

    def test_resources_git_patterns_link_precedence_and_dry_run(self):
        (self.main / ".claude").mkdir()
        for name, directory in (("settings", "assets"), ("settings.local", "local")):
            (self.main / f".claude/{name}.json").write_text(
                '{"worktree":{"symlinkDirectories":["' + directory + '"]}}')
            (self.main / directory).mkdir()
            (self.main / directory / "data").write_text("untouched")
        (self.main / ".worktreeinclude").write_text("assets/\nlocal/\n*.txt\n!secret.txt\n")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\nassets/\nlocal/\ncopy.txt\nsecret.txt\n.env\n")
        for file in ("copy.txt", "secret.txt", "visible.txt", ".env"):
            (self.main / file).write_text("source")
        preview = self.helper("--dry-run")
        self.assertIn("link assets", preview)
        self.assertIn("copy copy.txt", preview)
        self.assertNotIn("copy assets/data", preview)
        self.assertFalse(self.tree.exists())
        self.helper()
        for directory in ("assets", "local"):
            self.assertTrue((self.tree / directory).samefile(self.main / directory))
        for file in ("secret.txt", "visible.txt", ".env"):
            self.assertFalse((self.tree / file).exists())
        copied = self.tree / "copy.txt"
        self.assertFalse(copied.is_symlink())
        self.assertEqual(copied.read_text(), "source")
        copied.write_text("edited")
        self.helper()
        self.assertEqual(copied.read_text(), "edited")
        self.assertEqual((self.main / "copy.txt").read_text(), "source")

    def test_resources_refuse_redirects_broken_links_and_configuration_escape(self):
        self.helper("--checkout-only")
        (self.main / ".claude").mkdir()
        config = self.main / ".claude/settings.json"
        config.write_text('{"worktree":{"symlinkDirectories":["../escape"]}}')
        self.helper(fails=True)
        self.assertFalse((self.main.parent / "escape").is_symlink())
        config.unlink()
        (self.main / ".scratch").mkdir()
        link = self.tree / ".scratch"
        link.symlink_to("missing")
        self.helper(fails=True)
        self.assertTrue(link.is_symlink())
        link.unlink()
        link.mkdir()
        self.helper(fails=True)
        self.assertFalse(link.is_symlink())
        link.rmdir()
        (self.main / ".scratch").rmdir()
        (self.main / "docs/agents").mkdir(parents=True)
        (self.main / "docs/agents/local").write_text("private")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/docs\n")
        outside = self.main.parent / "outside"
        outside.mkdir()
        (self.tree / "docs").symlink_to(outside)
        self.helper(fails=True)
        self.assertFalse(list(outside.iterdir()))

    def test_resources_reject_unsafe_rules_before_linking_and_require_named_env(self):
        self.helper("--checkout-only")
        (self.main / ".scratch").mkdir()
        (self.main / ".claude").mkdir()
        config = self.main / ".claude/settings.json"
        import json
        for entry in ("../main", str(self.main), ".git", "glob*", "bad\nrule"):
            if entry.startswith(("glob", "bad")):
                (self.main / entry).mkdir()
            config.write_text(json.dumps({"worktree": {"symlinkDirectories": [entry]}}))
            self.helper(fails=True)
            self.assertFalse((self.tree / ".scratch").exists())
        config.unlink()
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n.scratch/\n.env\n.env.local\n")
        (self.main / ".env").write_text("secret")
        (self.main / ".env.local").write_text("explicit")
        (self.main / ".worktreeinclude").write_text(".env*\n.env.local\n")
        self.helper()
        self.assertFalse((self.tree / ".env").exists())
        self.assertEqual((self.tree / ".env.local").read_text(), "explicit")

    def test_resources_unsafe_copy_cannot_create_a_checkout(self):
        (self.main / "data").symlink_to(self.main / "file")
        (self.main / ".worktreeinclude").write_text("data\n")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\ndata\n")
        self.helper(fails=True)
        self.assertFalse(self.tree.exists())
