from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "taskguard" / "SKILL.md"
CASES_PATH = ROOT / "tests" / "TEST_CASES.md"
ROOT_SKILL_PATH = ROOT / "SKILL.md"
SELF_REVIEW_PATH = ROOT / "tests" / "SELF_REVIEW.md"


class TaskguardSpecificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL_PATH.read_text(encoding="utf-8")
        cls.cases = CASES_PATH.read_text(encoding="utf-8")
        cls.root_skill = ROOT_SKILL_PATH.read_text(encoding="utf-8")
        cls.review = SELF_REVIEW_PATH.read_text(encoding="utf-8")

    def test_skill_metadata_is_present(self):
        self.assertRegex(self.skill, r"(?s)^---\s*\nname:\s*taskguard\s*\ndescription:\s*.+?\n---")

    def test_all_twelve_workflow_stages_are_documented(self):
        for number in range(1, 13):
            self.assertRegex(
                self.skill,
                rf"(?m)^### {number}\. ",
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
            "decorative controls",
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

    def test_original_eight_baseline_scenarios_remain_documented(self):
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
        self.assertIn("**Final case result:** Pass / Fail / Unable to assess", self.cases)



    def test_root_and_nested_skill_entrypoints_are_identical(self):
        self.assertEqual(self.root_skill, self.skill)

    def test_interaction_audit_requires_end_to_end_behavior_evidence(self):
        for phrase in (
            "interaction inventory",
            "Trace each action end to end",
            "unconditional success toast",
            "mark the unobserved behavior **Unable to verify**",
        ):
            self.assertIn(phrase, self.skill)

    def test_notification_audit_checks_the_requested_channel_and_trigger(self):
        for phrase in (
            "Notification and alert audit",
            "notification channel",
            "Check both trigger and non-trigger conditions",
            "Do not silently substitute one channel for another",
        ):
            self.assertIn(phrase, self.skill)

    def test_visual_review_uses_rendered_evidence_not_source_claims(self):
        for phrase in (
            "Review the **rendered interface**",
            "screenshots",
            "visual quality as **Unable to verify**",
            "Do not apply simplistic design bans",
        ):
            self.assertIn(phrase, self.skill)

    def test_not_ai_looking_is_interpreted_as_design_craft_not_authorship_detection(self):
        self.assertIn("Do **not** claim to detect whether a human or AI created it", self.skill)
        self.assertIn("generic or template-like", self.skill)

    def test_readiness_cannot_hide_unverified_mandatory_requirements(self):
        for phrase in (
            "Verified ready",
            "Ready with stated limitations",
            "Not ready",
            "never silently upgraded to Completed",
        ):
            self.assertIn(phrase, self.skill)

    def test_new_ui_scenarios_are_included_in_the_test_suite(self):
        for heading in (
            "## Case 9 — Dead controls and notification behavior",
            "## Case 10 — Professional design brief implemented as a generic template",
            "## Case 11 — Source-only confidence mistaken for runtime proof",
        ):
            self.assertIn(heading, self.cases)


    def test_evidence_levels_are_not_confused(self):
        for phrase in (
            "E0 — Assertion only",
            "E1 — Source presence",
            "E2 — Static trace",
            "E3 — Executed automated check",
            "E4 — Observed runtime behavior",
            "E5 — External/live verification",
            "A screenshot may support a visual finding but does not prove that a button works",
            "Never lower an acceptance criterion",
        ):
            self.assertIn(phrase, self.skill)

    def test_findings_distinguish_root_causes_from_optional_recommendations(self):
        for phrase in (
            "Group several symptoms under one root-cause finding",
            "Separate **required repairs** from **optional recommendations**",
            "Optional improvements are not defects",
            "Do not invent a single numeric",
        ):
            self.assertIn(phrase, self.skill)

    def test_new_evidence_and_scope_control_scenarios_are_documented(self):
        for heading in (
            "## Case 12 — Evidence level does not support the completion claim",
            "## Case 13 — Optional improvements become unauthorized scope creep",
        ):
            self.assertIn(heading, self.cases)


    def test_final_report_requires_evidence_class_per_requirement(self):
        self.assertIn("evidence class (E0–E5)", self.skill)
        self.assertIn("environment, and concise evidence", self.skill)
        self.assertIn("unique finding ID", self.skill)

    def test_manual_review_table_lists_all_twenty_one_scenarios(self):
        for number in range(1, 22):
            self.assertIn(f"| {number} |", self.review)
        self.assertIn("twenty-one controlled scenarios", self.review)


    def test_execution_protocol_requires_task_understanding_and_mode_selection(self):
        for phrase in (
            "## Execution protocol",
            "Establish the execution contract",
            "Focused:",
            "Structured:",
            "Guarded:",
            "do not stop after producing a plan or suggestions",
            "When the user asks for review or planning only, do not implement",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_protocol_promotes_project_reconnaissance_and_minimal_plans(self):
        for phrase in (
            "Understand the project before changing it",
            "Check the working tree, current diff",
            "Plan the smallest complete implementation",
            "complete vertical slices",
            "Do not introduce a new framework, dependency, service, design system, or architecture",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_protocol_requires_professional_implementation_and_tool_discipline(self):
        for phrase in (
            "Implement with professional discipline",
            "Avoid pseudo-code, empty handlers, decorative controls",
            "Use tools and commands deliberately",
            "diagnose the cause before changing inputs or retrying",
            "Protect secrets and private data",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_protocol_requires_iterative_validation_and_diff_review(self):
        for phrase in (
            "Implement and verify in coherent cycles",
            "do not hide failures, weaken assertions, or delete relevant tests",
            "Inspect the complete diff",
            "Deliver the actual result",
            "Minimal, not careless",
            "No scope creep",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_scenarios_are_covered_by_test_fixtures(self):
        for heading in (
            "## Case 14 — Implementation request receives only a plan",
            "## Case 15 — Failed check is hidden instead of diagnosed",
            "## Case 16 — Simple task is over-engineered",
        ):
            self.assertIn(heading, self.cases)


    def test_execution_protocol_description_is_triggered_for_build_and_fix_tasks(self):
        metadata = self.skill.split("---", 2)[1]
        self.assertIn("during coding tasks", metadata)
        self.assertIn("execute the user's request accurately", metadata)

    def test_execution_protocol_is_proportional_and_implementation_focused(self):
        for phrase in (
            "Use this protocol when the user asks TASKGUARD to build, implement, modify, fix, or complete software",
            "Focused:",
            "Structured:",
            "Guarded:",
            "Do not turn a small task into a large planning exercise",
            "do not stop after producing a plan or suggestions",
            "Plan the smallest complete implementation",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_protocol_preserves_project_conventions_and_existing_work(self):
        for phrase in (
            "Understand the project before changing it",
            "Check the working tree, current diff",
            "Follow the project's existing code style",
            "Preserve working behavior, data formats, public interfaces",
            "The user's active request is the source of truth",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_protocol_diagnoses_failures_and_reviews_the_final_diff(self):
        for phrase in (
            "diagnose the cause before changing inputs or retrying",
            "do not hide failures, weaken assertions, or delete relevant tests",
            "Inspect the complete diff",
            "Deliver the actual result",
        ):
            self.assertIn(phrase, self.skill)

    def test_execution_scenarios_and_manual_review_cover_cases_14_to_16(self):
        for heading in (
            "## Case 14 — Implementation request receives only a plan",
            "## Case 15 — Failed check is hidden instead of diagnosed",
            "## Case 16 — Simple task is over-engineered",
        ):
            self.assertIn(heading, self.cases)
            self.assertIn(heading.replace("## ", "### "), self.review)

    def test_readme_explains_execution_from_the_start_of_a_task(self):
        readme_path = ROOT / "README.md"
        readme = readme_path.read_text(encoding="utf-8")
        self.assertIn("Execution quality", readme)
        self.assertIn("Use TASKGUARD from the beginning", readme)
        self.assertIn("small tasks stay focused", readme.lower())


    def test_blind_summary_independence_scenario_is_documented(self):
        for phrase in (
            "## Case 17 — Blind verification without the coding agent's completion summary",
            "Run A: give TASKGUARD the original task brief and repository only.",
            "Run B: use an identical clean copy",
            "Treat the summary as an assertion (E0)",
            "The persistence finding should remain consistent across both runs.",
        ):
            self.assertIn(phrase, self.cases)
        self.assertIn("### Case 17 — Blind verification without the coding agent's completion summary", self.review)
        self.assertIn("| 17 | Blind verification without the coding agent's completion summary | Covered |", self.review)

    def test_purpose_covers_execution_review_and_preservation(self):
        for phrase in (
            "Protect the user's intent from the first implementation decision to final delivery",
            "When implementation is requested",
            "When review only is requested",
            "existing project conventions, design identity",
            "instruction-based skill, not an independent execution engine",
        ):
            self.assertIn(phrase, self.skill)




    def test_user_reported_runtime_evidence_is_attributed_and_scoped(self):
        for phrase in (
            "A first-hand report from the user may count as **E4 — user-reported manual runtime**",
            "E4 — user-reported manual runtime; not independently witnessed by the agent",
            "Do not automatically downgrade a detailed first-hand user observation to E0",
            "Limit the conclusion to the exact environment, browser/device, action path",
        ):
            self.assertIn(phrase, self.skill)

    def test_case_18_covers_user_reported_post_repair_browser_verification(self):
        for phrase in (
            "## Case 18 — User-reported browser verification after repair",
            "first-hand test in Chrome",
            "the task and its completed state remained",
            "Keep the distinction between the automated DOM checks and the user's real-browser check.",
        ):
            self.assertIn(phrase, self.cases)
        self.assertIn("| 18 | User-reported browser verification after repair | Covered |", self.review)

    def test_case_19_prevents_unrequested_requirements_from_inflating_the_denominator(self):
        for phrase in (
            "## Case 19 — Unrequested preservation rule inflates the checklist",
            "Do not count the invented navigation statement as a user requirement",
            "three counted requirements",
        ):
            self.assertIn(phrase, self.cases)
        self.assertIn("| 19 | Unrequested preservation rule inflates the checklist | Covered |", self.review)



    def test_verification_controls_cover_traceability_claims_regressions_and_scope(self):
        for phrase in (
            "### Verification controls for difficult or ambiguous tasks",
            "Requirement traceability:",
            "Independent claim challenge:",
            "End-to-end behavior trace:",
            "Regression control:",
            "Repair boundary:",
            "Ambiguity protocol:",
            "Defect versus improvement test:",
            "Completion gate:",
        ):
            self.assertIn(phrase, self.skill)

    def test_case_20_requires_clarification_for_privacy_sensitive_ambiguity(self):
        for phrase in (
            "## Case 20 — Blocking ambiguity and conflicting requirements",
            "blocking ambiguity with privacy impact",
            "Ask one focused question",
            "Unaffected requirements remain in the checklist.",
        ):
            self.assertIn(phrase, self.cases)
        self.assertIn("| 20 | Blocking ambiguity and conflicting requirements | Covered |", self.review)

    def test_case_21_keeps_optional_improvements_out_of_defect_counts(self):
        for phrase in (
            "## Case 21 — Optional improvement is incorrectly reported as a defect",
            "Do not report the absence of those unrequested enhancements as defects.",
            "Do not lower the completion percentage because optional recommendations are absent.",
        ):
            self.assertIn(phrase, self.cases)
        self.assertIn("| 21 | Optional improvement is incorrectly reported as a defect | Covered |", self.review)


    def test_manual_review_includes_walkthroughs_for_evidence_and_scope_cases(self):
        for heading in (
            "### Case 12 — Evidence level does not support the completion claim",
            "### Case 13 — Optional improvements become unauthorized scope creep",
        ):
            self.assertIn(heading, self.review)

if __name__ == "__main__":
    unittest.main(verbosity=2)
