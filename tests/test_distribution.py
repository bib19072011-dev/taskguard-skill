from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "taskguard" / "SKILL.md"
GENERATED = (
    ROOT / "SKILL.md",
    ROOT / "skills" / "taskguard" / "SKILL.md",
)


class DistributionTests(unittest.TestCase):
    def test_generated_skill_copies_match_the_canonical_source(self):
        source = CANONICAL.read_text(encoding="utf-8")
        for path in GENERATED:
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertTrue(path.is_file(), f"Missing generated copy: {path}")
                self.assertEqual(source, path.read_text(encoding="utf-8"))

    def test_sync_script_check_mode_passes(self):
        result = subprocess.run(
            [sys.executable, "scripts/sync_skill.py", "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("All generated TASKGUARD skill copies match", result.stdout)

    def test_claude_plugin_manifest_is_valid_and_points_to_skill(self):
        manifest_path = ROOT / ".claude-plugin" / "plugin.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("name"), "taskguard")
        self.assertTrue(manifest.get("description"))
        version_parts = manifest.get("version", "").split(".")
        self.assertEqual(len(version_parts), 3)
        self.assertTrue(all(part.isdigit() for part in version_parts))
        self.assertTrue((ROOT / "skills" / "taskguard" / "SKILL.md").is_file())

    def test_openai_metadata_is_present_for_chatgpt_desktop(self):
        metadata = (ROOT / "taskguard" / "agents" / "openai.yaml").read_text(encoding="utf-8")
        for line in (
            'display_name: "TASKGUARD"',
            'short_description:',
            'default_prompt:',
        ):
            self.assertIn(line, metadata)

    def test_all_skill_entrypoints_have_valid_frontmatter(self):
        for path in (CANONICAL, *GENERATED):
            with self.subTest(path=str(path.relative_to(ROOT))):
                content = path.read_text(encoding="utf-8")
                lines = content.splitlines()
                self.assertGreaterEqual(len(lines), 4)
                self.assertEqual(lines[0], "---")
                self.assertRegex(lines[1], r"^name:\s*taskguard$")
                self.assertTrue(lines[2].startswith("description: "))
                self.assertEqual(lines[3], "---")

    def test_skill_file_stays_within_documented_claude_line_guidance(self):
        content = CANONICAL.read_text(encoding="utf-8")
        self.assertLess(len(content.splitlines()), 500)

    def test_platform_install_documentation_covers_supported_locations(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        compatibility = (ROOT / "COMPATIBILITY.md").read_text(encoding="utf-8")
        for token in (".agents/skills", ".claude/skills", "claude --plugin-dir ."):
            self.assertIn(token, readme)
        for token in ("Codex CLI", "Claude Code", "Claude.ai / Cowork", "Not yet independently tested"):
            self.assertIn(token, compatibility)

    def test_project_maintenance_documents_exist(self):
        for relative in (
            "LICENSE",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "CHANGELOG.md",
            "ROADMAP.md",
            "REMAINING-ISSUES.md",
            "examples/quick-start.md",
            "ISSUE-TRIAGE.md",
            "docs/index.html",
            "docs/REPOSITORY-TOPICS.md",
            ".github/workflows/pages.yml",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_mit_license_is_present_and_linked_from_readme(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("MIT License", license_text)
        self.assertIn("Copyright (c) 2027 bib19072011-dev", license_text)
        self.assertIn("THE SOFTWARE IS PROVIDED \"AS IS\"", license_text)
        self.assertIn("[MIT License](LICENSE)", readme)

    def test_project_page_and_deploy_workflow_exist(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("Verify the work.", page)
        self.assertIn('lang="ar"', page)
        self.assertIn("actions/upload-pages-artifact@v4", workflow)
        self.assertIn("actions/deploy-pages@v4", workflow)
        self.assertIn("pages: write", workflow)

    def test_issue_triage_process_and_topics_are_documented(self):
        triage = (ROOT / "ISSUE-TRIAGE.md").read_text(encoding="utf-8")
        topics = (ROOT / "docs" / "REPOSITORY-TOPICS.md").read_text(encoding="utf-8")
        self.assertIn("once a week", triage)
        self.assertIn("7 calendar days", triage)
        self.assertIn("agent-skills", topics)
        self.assertIn("remains pending", topics)

    def test_issue_forms_capture_reproduction_and_evidence(self):
        bug = (ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.yml").read_text(encoding="utf-8")
        feature = (ROOT / ".github" / "ISSUE_TEMPLATE" / "feature_request.yml").read_text(encoding="utf-8")
        config = (ROOT / ".github" / "ISSUE_TEMPLATE" / "config.yml").read_text(encoding="utf-8")
        self.assertIn("Reproduction steps", bug)
        self.assertIn("Observed result and evidence", bug)
        self.assertIn("Scope check", feature)
        self.assertIn("blank_issues_enabled: false", config)

    def test_remaining_list_does_not_label_illustrative_example_as_agent_run(self):
        remaining = (ROOT / "REMAINING-ISSUES.md").read_text(encoding="utf-8")
        example = (ROOT / "examples" / "quick-start.md").read_text(encoding="utf-8")
        self.assertIn("work that is still open after the repository changes", remaining)
        self.assertIn("illustrative, not a real external evaluation", remaining)
        self.assertIn("illustrative controlled example", example)

    def test_update_troubleshooting_and_code_review_guidance_exist(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        compatibility = (ROOT / "COMPATIBILITY.md").read_text(encoding="utf-8")
        for phrase in (
            "## Update TASKGUARD",
            "## Troubleshooting installation",
            "## How TASKGUARD differs from an ordinary code review",
            "claude plugin update <plugin>@<marketplace>",
            "git pull",
        ):
            self.assertIn(phrase, readme)
        for phrase in ("## Updating an installation", "## Troubleshooting", "Claude Code v2.1.339"):
            self.assertIn(phrase, compatibility)


if __name__ == "__main__":
    unittest.main(verbosity=2)
