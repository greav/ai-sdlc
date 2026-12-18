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
