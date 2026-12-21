import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/core/worktree/scripts/worktree.py"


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

    def helper(self, *flags, cwd=None, path=None, branch="task", base="base",
               fails=False, diagnostics=False):
        result = subprocess.run(
            [sys.executable, SCRIPT, "--base", base, "--path", path or self.tree,
             "--branch", branch, *flags],
            cwd=cwd or self.main, text=True, capture_output=True,
        )
        self.assertEqual(bool(result.returncode), fails, result.stderr + result.stdout)
        if fails:
            self.assertTrue(result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        return result.stderr if diagnostics else result.stdout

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

    def test_default_worktree_excludes_only_the_worktree_directory(self):
        path = ".claude/worktrees/task"
        self.helper(path=path)
        self.helper("--check", path=path)
        self.assertIn("/.claude/worktrees/", (self.main / ".git/info/exclude").read_text().splitlines())
        (self.main / ".claude/team.md").write_text("team instructions")
        self.assertEqual(git(self.main, "status", "--porcelain", "-uall"), "?? .claude/team.md")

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

    def test_personal_documents_shared_across_tasks_and_survive_removal(self):
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/docs/adr/\n/docs/agents/\n/GLOSSARY.md\n/CODING_STANDARDS.md\n")
        for root in ("docs/agents", "docs/adr"):
            (self.main / root).mkdir(parents=True)
        for name in ("GLOSSARY.md", "CODING_STANDARDS.md"):
            (self.main / name).write_text("original")
        self.helper()
        self.helper("--check")
        other = self.main.parent / "other"
        self.helper(path=other, branch="second")
        for name in ("GLOSSARY.md", "CODING_STANDARDS.md", "docs/agents", "docs/adr"):
            self.assertTrue((self.tree / name).is_symlink())
            self.assertTrue((self.tree / name).samefile(other / name))
        (self.tree / "docs/adr/0001-choice.md").write_text("shared")
        self.assertEqual((other / "docs/adr/0001-choice.md").read_text(), "shared")
        git(self.main, "worktree", "remove", self.tree)
        self.assertEqual((self.main / "docs/adr/0001-choice.md").read_text(), "shared")

    def test_personal_directory_cannot_hide_a_broken_link(self):
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/docs/adr/\n")
        (self.main / "docs/adr").mkdir(parents=True)
        (self.main / "docs/adr/0001.md").symlink_to("missing")
        self.helper(fails=True)
        self.assertFalse(self.tree.exists())

    def test_include_keeps_selected_personal_docs_independent(self):
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/docs/adr/\n/GLOSSARY.md\n")
        (self.main / "docs/adr").mkdir(parents=True)
        (self.main / ".worktreeinclude").write_text("GLOSSARY.md\ndocs/adr/private.md\n")
        for name in ("GLOSSARY.md", "docs/adr/private.md", "docs/adr/shared.md"):
            (self.main / name).write_text("original")
        self.helper()
        self.helper("--check")
        self.assertFalse((self.tree / "docs/adr").is_symlink())
        self.assertTrue((self.tree / "docs/adr/shared.md").is_symlink())
        for name in ("GLOSSARY.md", "docs/adr/private.md"):
            (self.tree / name).write_text("local")
            self.assertEqual((self.main / name).read_text(), "original")

    def test_external_project_links_and_mixed_skill_root(self):
        local = self.main.parent / "local"
        (local / "docs/adr").mkdir(parents=True)
        (local / "GLOSSARY.md").write_text("shared")
        (local / "settings.local.json").write_text(
            '{"worktree":{"symlinkDirectories":["GLOSSARY.md","docs/adr",'
            '"CLAUDE.local.md",".claude/settings.local.json"]}}')
        (self.main / ".claude/skills/team").mkdir(parents=True)
        (self.main / ".claude/skills/team/SKILL.md").write_text("base")
        git(self.main, "add", ".claude/skills/team")
        git(self.main, "commit", "-qm", "team")
        git(self.main, "branch", "task", "HEAD")
        (self.main / ".claude/skills/team/SKILL.md").write_text("main edits")
        (self.main / ".claude/skills/personal").mkdir()
        (self.main / ".agents").mkdir()
        (self.main / ".agents/skills").symlink_to("../.claude/skills")
        (self.main / "docs").mkdir()
        (self.main / ".worktreeinclude").write_text("GLOSSARY.md\ndocs/adr/\n")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/.agents\n/.claude/skills/personal\n/.claude/settings.local.json\n"
                         "/docs/adr\n/GLOSSARY.md\n")
        (self.main / ".claude/settings.local.json").symlink_to(local / "settings.local.json")
        for name in ("GLOSSARY.md", "docs/adr"):
            (self.main / name).symlink_to(local / name)
        self.helper("--checkout-only")
        (self.tree / "docs").mkdir()
        (self.tree / "docs/adr").symlink_to(local / "docs/adr")
        self.helper()
        self.helper("--check")
        self.assertTrue((self.tree / "GLOSSARY.md").samefile(local / "GLOSSARY.md"))
        self.assertTrue((self.tree / ".claude/settings.local.json").samefile(local / "settings.local.json"))
        self.assertFalse((self.tree / "CLAUDE.local.md").exists())
        self.assertEqual((self.tree / ".agents/skills/team/SKILL.md").read_text(), "base")
        self.assertTrue((self.tree / ".agents/skills/personal").samefile(self.main / ".claude/skills/personal"))

    def test_optional_config_path_missing_but_broken_link_fails(self):
        (self.main / ".claude").mkdir()
        (self.main / ".claude/settings.json").write_text(
            '{"worktree":{"symlinkDirectories":["docs/adr","GLOSSARY.md"]}}')
        preview = subprocess.run([sys.executable, SCRIPT, "--base", "base", "--branch", "task",
                                  "--path", self.tree, "--dry-run"], cwd=self.main,
                                 text=True, capture_output=True, check=True)
        self.assertIn("Skipping missing optional path: docs/adr", preview.stderr)
        (self.main / "GLOSSARY.md").symlink_to("missing")
        self.helper(fails=True)
        self.assertFalse(self.tree.exists())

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
        self.assertIn("Link takes precedence over .worktreeinclude: assets", preview)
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

    def test_independent_copy_cannot_share_source_through_links(self):
        self.helper("--checkout-only")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/cache\n")
        (self.main / ".worktreeinclude").write_text("cache/\n")
        (self.main / "cache").mkdir()
        source = self.main / "cache/input"
        source.write_text("main")
        dest = self.tree / "cache/input"
        dest.parent.symlink_to(source.parent)
        self.helper("--check", fails=True)
        dest.parent.unlink()
        dest.parent.mkdir()
        dest.symlink_to(source)
        self.helper(fails=True)
        dest.unlink()
        os.link(source, dest)
        self.helper("--check", fails=True)
        self.assertEqual(source.read_text(), "main")

    def test_common_credentials_require_literal_paths(self):
        names = (".npmrc", "credentials.json", "id_ed25519", "private.pem", "client.key")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n" + "\n".join(names) + "\n")
        for name in names:
            (self.main / name).write_text("local")
        (self.main / ".worktreeinclude").write_text("*\n/credentials.json\n")
        self.helper()
        for name in names:
            self.assertEqual((self.tree / name).exists(), name == "credentials.json")

    def test_redirected_worktree_parent_and_system_aliases(self):
        (self.main / ".worktrees").symlink_to(self.main.parent)
        self.helper(path=".worktrees/redirected", fails=True)
        self.assertFalse((self.main.parent / "redirected").exists())
        self.assertFalse(git(self.main, "branch", "--list", "task"))
        if sys.platform == "darwin":
            for alias in ("/var", "/tmp"):
                with tempfile.TemporaryDirectory(dir=alias + "/tmp" if alias == "/var" else alias) as root:
                    self.helper("--dry-run", path=Path(root) / "checkout")

    @unittest.skipUnless(os.name == "posix", "requires POSIX file size limits")
    def test_interrupted_copy_cannot_leave_partial_file_on_retry(self):
        self.helper("--checkout-only")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/data\n")
        (self.main / ".worktreeinclude").write_text("data\n")
        source = self.main / "data"
        source.write_bytes(b"x" * 100000)
        result = subprocess.run(
            [sys.executable, "-c",
             "import resource,runpy,sys; resource.setrlimit(resource.RLIMIT_FSIZE, (4096,4096)); "
             "sys.argv.pop(0); runpy.run_path(sys.argv[0], run_name='__main__')",
             SCRIPT, "--base", "base", "--path", self.tree, "--branch", "task"],
            cwd=self.main, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.tree / "data").exists())
        self.helper()
        self.assertEqual((self.tree / "data").read_bytes(), source.read_bytes())

    def test_personal_relative_import_in_mixed_rules_directory(self):
        root = self.main / ".claude/rules"
        root.mkdir(parents=True)
        (root / "team.md").write_text("team")
        git(self.main, "add", ".claude/rules/team.md")
        git(self.main, "commit", "-qm", "main-only rules")
        (root / "local.md").write_text("local")
        (self.main / "CLAUDE.local.md").write_text("@.claude/rules/local.md")
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\nCLAUDE.local.md\n.claude/rules/local.md\n")
        self.helper()
        self.helper("--check")
        self.assertTrue((self.tree / ".claude/rules/local.md").samefile(root / "local.md"))
        self.assertFalse((self.tree / ".claude/rules/team.md").exists())

    def test_personal_skill_promoted_to_team_cannot_leak_into_older_branch(self):
        rel = Path(".claude/skills/example")
        source = self.main / rel
        source.mkdir(parents=True)
        (source / "SKILL.md").write_text("personal")
        with (self.main / ".git/info/exclude").open("a") as f:
            f.write(f"\n/{rel}\n")
        self.helper()
        self.helper("--check")
        (source / "SKILL.md").write_text("only in main")
        git(self.main, "add", "-f", str(rel))
        git(self.main, "commit", "-qm", "promote skill")
        for flags in (("--check",), ("--dry-run",), ()):
            self.assertIn(str(rel), self.helper(*flags, fails=True, diagnostics=True))
            self.assertTrue((self.tree / rel).samefile(source))
        (self.tree / rel).unlink()
        self.helper("--check")
        self.helper()
        self.assertFalse(os.path.lexists(self.tree / rel))

    def test_include_preserves_owner_execute_without_granting_other_access(self):
        with (self.main / ".git/info/exclude").open("a") as f:
            f.write("\n/local/\n")
        (self.main / ".worktreeinclude").write_text("local/\n")
        folder = self.main / "local"
        folder.mkdir()
        for name, mode in (("dev.sh", 0o755), ("data", 0o644)):
            (folder / name).write_text("input")
            (folder / name).chmod(mode)
        self.helper()
        self.helper("--check")
        script = self.tree / "local/dev.sh"
        self.assertEqual(script.stat().st_mode & 0o777, 0o700)
        self.assertEqual((self.tree / "local/data").stat().st_mode & 0o777, 0o600)
        script.chmod(0o600)
        self.helper()
        self.assertEqual(script.stat().st_mode & 0o777, 0o600)

    def test_ignored_alias_follows_target_team_skill_and_skips_removed_skill(self):
        for name in ("team", "removed"):
            skill = self.main / ".agents/skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("main")
        git(self.main, "add", "-f", ".agents")
        git(self.main, "commit", "-qm", "team skills")
        git(self.main, "branch", "task")
        self.helper("--checkout-only")
        git(self.tree, "rm", "-qr", ".agents/skills/removed")
        (self.tree / ".agents/skills/team/SKILL.md").write_text("target")
        git(self.tree, "commit", "-qam", "target skills")
        aliases = self.main / ".claude/skills"
        aliases.mkdir(parents=True)
        for name in ("team", "removed"):
            (aliases / name).symlink_to("../../.agents/skills/" + name)
        with (self.main / ".git/info/exclude").open("a") as f:
            f.write("\n/.claude/skills/\n")
        git(self.main, "worktree", "remove", self.tree)
        self.assertIn("checkout-local .agents/skills/team", self.helper("--dry-run"))
        self.helper()
        self.helper("--check")
        self.assertFalse(os.path.lexists(self.tree / ".claude/skills/removed"))
        alias = self.tree / ".claude/skills/team"
        self.assertTrue(alias.samefile(self.tree / ".agents/skills/team"))
        self.assertEqual((alias / "SKILL.md").read_text(), "target")
        removed = alias.parent / "removed"
        removed.symlink_to(aliases / "removed")
        self.helper("--check", fails=True)
        self.helper(fails=True)
        self.assertTrue(removed.samefile(aliases / "removed"))
        removed.unlink()
        alias.unlink()
        alias.symlink_to(aliases / "team")
        for flags in (("--check",), ()):
            self.helper(*flags, fails=True)
        self.assertTrue(alias.samefile(aliases / "team"))

    def test_dirty_check_preserves_index_and_edits_but_setup_stops(self):
        self.helper()
        tracked = self.tree / "file"
        tracked.write_text("staged")
        git(self.tree, "add", "file")
        tracked.write_text("draft")
        (self.tree / "new").write_text("untracked")
        index = Path(git(self.tree, "rev-parse", "--absolute-git-dir")) / "index"
        before = index.read_bytes()
        self.assertIn("uncommitted", self.helper("--check", diagnostics=True))
        self.helper(fails=True)
        self.assertEqual(before, index.read_bytes())
        self.assertEqual(tracked.read_text(), "draft")
        self.assertEqual((self.tree / "new").read_text(), "untracked")

    def test_locked_check_diagnoses_missing_resource_without_repair(self):
        self.helper()
        (self.main / ".scratch").mkdir()
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/.scratch\n")
        git(self.main, "worktree", "lock", self.tree)
        message = self.helper("--check", fails=True, diagnostics=True)
        self.assertIn("Locked worktree", message)
        self.assertIn("Missing link", message)
        self.assertFalse(os.path.lexists(self.tree / ".scratch"))
        self.assertIn("locked", git(self.main, "worktree", "list", "--porcelain"))

    def test_setup_adds_new_personal_skill_without_replacing_links(self):
        self.helper()
        with (self.main / ".git/info/exclude").open("a") as stream:
            stream.write("\n/.agents/skills/\n/.claude/skills/\n")
        for name in ("first", "second"):
            skill = self.main / ".claude/skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(name)
            alias = self.main / ".agents/skills" / name
            alias.parent.mkdir(parents=True, exist_ok=True)
            alias.symlink_to("../../.claude/skills/" + name)
            self.helper("--check", fails=True)
            self.helper(cwd=self.tree)
            self.helper("--check")
            for root in (".agents", ".claude"):
                self.assertTrue((self.tree / root / "skills" / name).samefile(skill))
            first = self.tree / ".agents/skills/first"
            if name == "first":
                stamp = first.lstat().st_ctime_ns
            else:
                self.assertEqual(stamp, first.lstat().st_ctime_ns)

    def test_explicit_nested_worker_is_rejected(self):
        self.helper()
        nested = self.tree / ".claude/worktrees/worker"
        self.helper(cwd=self.tree, path=nested, branch="worker", fails=True)
        self.assertFalse(nested.exists())
        self.assertFalse(git(self.main, "branch", "--list", "worker"))

    def test_locked_detached_and_attached_worktrees_are_not_reused(self):
        git(self.main, "worktree", "add", "-q", "--detach", self.tree, "base")
        for attached in (False, True):
            if attached:
                git(self.tree, "switch", "-qc", "task")
            git(self.main, "worktree", "lock", "--reason", "reserved", self.tree)
            for flags in (("--dry-run",), ("--check",), ("--checkout-only",), ()):
                self.helper(*flags, fails=True)
            self.assertEqual(git(self.tree, "branch", "--show-current"), "task" if attached else "")
            git(self.main, "worktree", "unlock", self.tree)

    def test_clean_unfinished_merge_blocks_reuse(self):
        self.helper()
        git(self.tree, "merge", "-q", "--no-ff", "--no-commit", "triage")
        self.assertFalse(git(self.tree, "status", "--porcelain"))
        for flags in (("--dry-run",), ("--check",), ()):
            self.helper(*flags, fails=True)
        self.assertEqual(git(self.tree, "rev-parse", "MERGE_HEAD"),
                         git(self.main, "rev-parse", "triage"))

    def test_nonignored_resource_blocks_preview_and_creation(self):
        (self.main / "CLAUDE.local.md").write_text("personal")
        exclude = self.main / ".git/info/exclude"
        before = exclude.read_bytes()
        for flags in (("--dry-run",), ()):
            self.helper(*flags, path=".worktrees/task", fails=True)
            self.assertFalse((self.main / ".worktrees").exists())
            self.assertFalse(git(self.main, "branch", "--list", "task"))
            self.assertEqual(exclude.read_bytes(), before)

    def test_exclusions_are_safe_and_deduplicated_across_worktrees(self):
        exclude = self.main / ".git/info/exclude"
        before = exclude.read_bytes()
        exclude.unlink()
        external = self.main.parent / "external"
        external.write_bytes(before)
        exclude.symlink_to(external)
        self.helper("--dry-run", path=".worktrees/task", fails=True)
        self.helper(path=".worktrees/task", fails=True)
        self.assertEqual(external.read_bytes(), before)
        exclude.unlink()
        exclude.write_bytes(before + b"\n.scratch/\n")
        (self.main / ".scratch").mkdir()
        for branch in ("one", "two"):
            self.helper(path=".worktrees/" + branch, branch=branch)
        lines = exclude.read_text().splitlines()
        for rule in ("/.worktrees/", "/.scratch"):
            self.assertEqual(lines.count(rule), 1)
