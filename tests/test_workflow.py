"""Static checks for instructions shared by fresh CLI sessions."""

import unittest
from pathlib import Path

CORE = Path(__file__).resolve().parents[1] / "skills/core"


def instructions(skill):
    return " ".join((CORE / skill / "SKILL.md").read_text().split())


class WorkflowTest(unittest.TestCase):
    def test_issue_binding_follows_switch_and_verification(self):
        steps = instructions("start").split("## Prepare for edits")[1].split("##")[0]
        switch = steps.index("Switch the actual session")
        verify = steps.index("Stop on mismatch", switch)
        self.assertGreater(steps.index("Bind the"), verify)
        self.assertIn("pending binding", steps[switch:verify])
        routing = (CORE / "setup-ai-sdlc/templates/routing.md").read_text()
        build = routing.split("### Build handoff")[1].split("### One run")[0]
        self.assertRegex(build, r"After checkout verification.*pending issue binding.*before edits")

    def test_review_target_precedence_before_pr(self):
        rule = instructions("what-next").split("**Git.**")[1].split("**The project.**")[0]
        self.assertRegex(rule, r"Implementation.*`Target`.*Notes.*project rules.*remote default")
        self.assertIn("PR base", rule)

    def test_personal_version_check_precedes_install_proposal(self):
        setup = instructions("setup-ai-sdlc")
        discovery = setup.split("## 1. Look")[1].split("## 2.")[0]
        self.assertRegex(discovery, r"personal mode.*tracked `skills-lock.json`.*compare.*pinned")
        self.assertIn("unchanged", discovery)
        self.assertIn("Never copy the temporary lockfile", setup)
