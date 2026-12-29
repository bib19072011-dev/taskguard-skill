from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "taskguard" / "SKILL.md"
CASES_PATH = ROOT / "tests" / "TEST_CASES.md"


class TaskguardSpecificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL_PATH.read_text(encoding="utf-8")
        cls.cases = CASES_PATH.read_text(encoding="utf-8")

    def test_skill_metadata_is_present(self):
        self.assertRegex(self.skill, r"(?s)^---\\s*\\nname:\\s*taskguard\\s*\\ndescription:\\s*.+?\\n---")

    def test_all_twelve_workflow_stages_are_documented(self):
        for number in range(1, 13):
            self.assertRegex(
                self.skill,
                rf"(?m)^### {number}\\. ",
                msg=f"Missing workflow section {number}",
            )

    def test_later_clarifications_preserve_unaffected_requirements(self):
        self.assertIn("later user clarifications", self.skill)
        self.assertIn("Preserve all unaffected requirements", self.skill)

    def test_existing_work_and_destructive_changes_are_protected(self):
        for phrase in (
            "uncommitted or user-owned changes",
            "Do not overwrite, reset, discard",
            "Obtain approval",
        ):
            self.assertIn(phrase, self.skill)

    def test_fake_or_superficial_features_are_not_accepted(self):
        for phrase in (
            "fake success messages",
            "mock-only behavior",
            "visible interface",
            "persistence",
        ):
            self.assertIn(phrase, self.skill)

    def test_regression_checks_require_a_baseline_when_available(self):
        self.assertIn("reliable baseline", self.skill)
        self.assertIn("do not imply that no regressions occurred", self.skill)

    def test_insufficient_evidence_is_not_counted_as_completed(self):
        self.assertIn("Unable to verify", self.skill)
        self.assertIn("Insufficient evidence means", self.skill)

    def test_review_only_instruction_prevents_edits(self):
        self.assertIn("review only", self.skill)
        self.assertIn("without modifying the project", self.skill)

    def test_completion_percentage_uses_final_leaf_requirements(self):
        for phrase in (
            "final leaf requirements",
            "completed final leaf requirements divided by total final leaf requirements",
            "Do not count parent requirements",
        ):
            self.assertIn(phrase, self.skill)

    def test_repairs_must_be_reverified(self):
        self.assertIn("Repeat verification after every repair cycle", self.skill)
        self.assertIn("Rerun the same relevant tests", self.skill)

    def test_eight_scenario_cases_are_documented(self):
        for number, title in enumerate(
            (
                "Missing requested functionality",
                "Fake or superficial implementation",
                "Regression outside the requested feature",
                "Later user clarification changes scope",
                "Insufficient evidence",
                "Review-only instruction",
                "Destructive repair requires approval",
                "Requirement counting and completion percentage",
            ),
            start=1,
        ):
            self.assertIn(f"## Case {number} — {title}", self.cases)

    def test_cases_are_explicitly_not_claimed_as_executed(self):
        self.assertIn(
            "These are test specifications, not evidence that an AI agent has already executed TASKGUARD successfully.",
            self.cases,
        )
        self.assertIn("Final case result: Pass / Fail / Unable to assess", self.cases)


if __name__ == "__main__":
    unittest.main(verbosity=2)
