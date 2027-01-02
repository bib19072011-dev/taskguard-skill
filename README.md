# TASKGUARD

[![TASKGUARD specification checks](https://github.com/bib19072011-dev/taskguard-skill/actions/workflows/taskguard-spec-checks.yml/badge.svg)](https://github.com/bib19072011-dev/taskguard-skill/actions/workflows/taskguard-spec-checks.yml)

**Verify the work, not just the completion claim.**

TASKGUARD is a scope-first execution and verification skill. It helps an AI coding agent understand the request, inspect the existing project, choose a proportionate plan, implement the requested work professionally, verify the actual result, and repair authorized gaps without changing the user's intent.

It also checks delivery requirement by requirement, identifies incomplete or superficial implementations, detects regressions and integration issues, and refuses to turn guesses into proof.

> The original user request is the source of truth. TASKGUARD is not a feature generator or a general redesign mandate: it does not authorize unrelated features, redesigns, or refactoring.

## What it checks

- Understands the requested outcome, constraints, exclusions, and deliverables before acting.
- Chooses a focused, structured, or guarded execution approach according to task size and risk.
- Inspects the existing project and conventions before editing; plans the smallest complete implementation.
- Encourages coherent implementation slices, deliberate tool use, diagnosis of failures, and relevant checks.
- Reviews the final diff and actual deliverables to prevent accidental changes and unfinished work.
- Breaks the original request into independently verifiable requirements.
- Defines observable acceptance criteria for each requirement.
- Maintains a trace from each user requirement to its acceptance criteria, implementation path, verification method, and observed result.
- Challenges completion claims independently, checks relevant end-to-end behavior, and compares repairs against the intended scope.
- Inspects actual files, behavior, dependencies, and affected paths.
- Detects regressions, broken integrations, hidden defects, and silent omissions.
- Checks relevant normal, boundary, invalid, loading, and failure cases.
- Flags placeholder UI, mock-only behavior, hardcoded results, decorative controls, and fake success states.
- Audits visible controls end to end, including event handlers, state changes, API calls, persistence, navigation, and feedback.
- Checks requested notification channels and alert triggers rather than accepting a decorative toggle or permission prompt.
- Reviews actual rendered screens for design craft, visual hierarchy, consistency, and responsive behavior when browser evidence is available.
- Treats 'not AI-looking' as a design-quality brief, not as an attempt to detect whether a human or AI authored the UI.
- Gives an evidence-based readiness decision and clearly labels runtime or visual checks that could not be verified.
- Calibrates evidence from source presence through static tracing, executed tests, observed runtime behavior, and live external verification.
- Reports reproducible root-cause findings, separates confirmed defects from unverified risks, and keeps optional recommendations out of the repair scope.
- Distinguishes blocking ambiguity from reversible assumptions and asks for clarification before consequential privacy, security, or irreversible choices.
- Reviews relevant code quality, performance, basic security, and compatibility risks.
- Calculates a conservative completion percentage from completed atomic requirements.
- Reports evidence, separates confirmed defects from unverified risks, and prioritizes findings.
- Repairs missing work within the original scope, then repeats verification.

## Install

TASKGUARD is an Agent Skill. It is not a standalone application or test runner. Choose the installation method for your tool.

### Codex CLI and IDE extension

The source skill folder is `taskguard/`. For a project-local installation, copy it into the current repository's `.agents/skills/` directory:

```bash
mkdir -p .agents/skills
cp -R taskguard .agents/skills/taskguard
```

For a personal installation, use `~/.agents/skills/taskguard` instead of the project folder. On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills/taskguard"
Copy-Item ".\\taskguard\\*" "$HOME/.agents/skills/taskguard" -Recurse -Force
```

Codex scans `.agents/skills` for repository skills. Restart Codex if a newly copied skill does not appear.

### Claude Code as a standalone skill

For a project-local skill, copy `taskguard/SKILL.md` to:

```text
.claude/skills/taskguard/SKILL.md
```

For a personal skill, use:

```text
~/.claude/skills/taskguard/SKILL.md
```

The repository also includes a Claude Code plugin layout at its root. To validate and load it for one session:

```bash
claude plugin validate .
claude --plugin-dir .
```

For supported recent Claude Code versions, install the repository directly with:

```text
/plugin install bib19072011-dev/taskguard-skill
```

Direct installation from a Git address requires Claude Code v2.1.337 or later. After installation, invoke the skill as `/taskguard:taskguard`.

### Claude.ai and Cowork plugin upload

Use the repository as a plugin package, not as a single Markdown file. The package root must contain:

```text
.claude-plugin/plugin.json
skills/taskguard/SKILL.md
```

The repository root now has this structure. When preparing a ZIP for plugin upload, make sure those paths are at the ZIP's top level—not hidden inside an extra `taskguard-skill-main/` folder. The plugin layout is included in the repository; account-side upload and activation still need a real account test.

### ChatGPT desktop and other Agent Skills tools

Use the standard skill folder `taskguard/` containing `SKILL.md`. Platform-specific discovery and import steps differ; see [COMPATIBILITY.md](COMPATIBILITY.md).

## Project page

A responsive English/Arabic project page is built in [docs/index.html](docs/index.html). A GitHub Pages deployment workflow is included at [pages.yml](.github/workflows/pages.yml). After this change is merged, open **Settings → Pages**, select **GitHub Actions** as the publishing source, then confirm a successful deployment before sharing the public URL. GitHub Pages has not been activated or verified yet.

## Quick start

See [the quick-start example](examples/quick-start.md) for an illustrative task-manager scenario, expected evidence, and the difference between a completion claim and a verified result.

## Update TASKGUARD

- **Installed from a Git clone:** open the repository folder and run `git pull`. If you copied the skill into another project, copy the updated `taskguard/` folder again.
- **Codex / standalone skill folder:** replace the installed skill folder with the latest `taskguard/` folder, then start a new Codex session so it discovers the updated instructions.
- **Claude Code standalone skill:** replace `.claude/skills/taskguard/SKILL.md` with the latest `taskguard/SKILL.md`, then start a new session.
- **Claude Code plugin from a marketplace:** use the Installed tab in `/plugin` and choose **Update now**, or run `claude plugin update <plugin>@<marketplace>` with the exact plugin and marketplace shown in the Installed tab. Marketplace auto-update depends on that marketplace's settings.
- **Claude Code local development:** pull or copy the changes, then restart the session launched with `claude --plugin-dir .`.

After updating the canonical file in this repository, run `python scripts/sync_skill.py` to refresh the generated copies and `python scripts/sync_skill.py --check` to verify them.

## Troubleshooting installation

- **Codex does not discover TASKGUARD:** confirm the file is at `.agents/skills/taskguard/SKILL.md` for a repository-local install or `~/.agents/skills/taskguard/SKILL.md` for a personal install, then restart the Codex session.
- **Claude Code says the plugin manifest is missing:** install the repository as a plugin package, not as a single skill file. The ZIP root must directly contain `.claude-plugin/plugin.json` and `skills/taskguard/SKILL.md`; do not leave an extra parent directory around them.
- **The Claude plugin command is missing:** run `claude plugin validate .` from the repository root, check `claude plugin list`, inspect the Errors tab in `/plugin`, and run `/reload-plugins` after an update when requested.
- **A skill loads but cannot verify browser behavior:** check whether the selected agent has browser/runtime tools. Without them, the correct report is **Unable to verify**, not a claim that the UI works.
- **A platform's import instructions have changed:** use the current official platform documentation linked in [COMPATIBILITY.md](COMPATIBILITY.md), and report the tested platform version when opening an issue.

## How TASKGUARD differs from an ordinary code review

A conventional code review often focuses on code quality, maintainability, and implementation risks. TASKGUARD starts with the **user's original request** and checks each requested outcome against the actual result. It also tracks the evidence level, distinguishes runtime proof from source inspection, checks whether authorized repairs stay within scope, and repeats relevant checks after repairs.

TASKGUARD does not replace code review, specialist audits, or real runtime testing. It adds a request-to-result verification process that can be used alongside them.

## Use it

Use TASKGUARD from the beginning when you want the agent to implement a task, not only after the code is written. For example:

```text
Use TASKGUARD while implementing this request.
First understand the requirements and inspect the existing project.
Choose an approach proportional to the task, then implement the complete
requested behavior using the project's conventions. Verify each relevant
flow, diagnose and repair failures, review the final diff, and report
what was actually tested. Preserve my existing work and do not add
features or redesigns I did not request.
```

For an independent final review, ask the agent to compare the actual result with the original request, check each requirement separately, identify regressions and superficial implementations, provide evidence, repair authorized gaps, and repeat the checks.

For reliable verification, keep the original request available in the conversation or provide it to the agent. If the original request is missing, TASKGUARD instructs the agent not to reconstruct it by guessing.

## Execution quality

For implementation tasks, TASKGUARD uses a proportional workflow: understand the request, inspect the project, plan the smallest complete change, implement coherent slices, verify relevant behavior, review the diff, and deliver the actual result. Small tasks stay focused; high-risk changes receive stronger safeguards. A plan is not treated as implementation when the user asked for a working result.

## Interface and design verification

When the task includes a user interface, TASKGUARD inventories visible controls and traces each action to its real result. It checks notification behavior according to the requested channel and trigger. When design quality is part of the brief, it evaluates rendered screenshots at the requested sizes rather than judging source code alone. If no browser or rendered evidence is available, it marks those checks as **Unable to verify**.

The phrase 'not AI-looking' is interpreted as a request for a distinctive, carefully executed design—not as a claim that software can reliably identify whether a design was authored by a human or AI.

## Evidence and scope discipline

TASKGUARD distinguishes source presence, static inspection, executed automated checks, observed runtime behavior, and live external verification. A detailed first-hand manual test result reported by the user may be recorded as user-reported E4 evidence, with its provenance stated clearly; it must not be presented as a test personally performed by the agent. Conclusions stay limited to the exact browser/device and flow described. Evidence is recorded at the requirement level, so a passing unit test or screenshot is never used to prove an unrelated behavior. Confirmed findings include reproducible evidence where possible. Optional recommendations stay separate from required repairs and do not affect completion percentages.

## Reporting standard

Every original requirement receives one status:

- **Completed** — supported by sufficient evidence.
- **Partially completed** — some requested parts are still missing.
- **Not completed** — absent or clearly not implemented.
- **Unable to verify** — available evidence or tooling is insufficient.

The completion percentage counts only fully completed requirements. Tests must not be described as passing unless they were actually run and observed.

## Scope and limitations

TASKGUARD is an instruction-based skill. It guides an AI agent's review and repair workflow; it does not itself execute tests, guarantee defect-free software, or replace specialist security, accessibility, or performance audits. The checks an agent can perform depend on the repository, environment, permissions, and tools available to it.

## Repository structure

```text
taskguard-skill/
├── LICENSE                           # MIT license
├── SKILL.md                         # Generated copy of the canonical skill
├── taskguard/
│   ├── SKILL.md                     # Canonical Agent Skill
│   └── agents/openai.yaml           # Optional ChatGPT desktop metadata
├── .claude-plugin/plugin.json       # Claude Code plugin manifest
├── skills/taskguard/SKILL.md        # Skill bundled in the Claude plugin
├── scripts/sync_skill.py            # Keeps generated copies identical
├── tests/
│   ├── TEST_CASES.md
│   ├── SELF_REVIEW.md
│   └── test_spec_integrity.py
├── examples/quick-start.md
├── docs/index.html                 # Bilingual GitHub Pages project page
├── docs/REPOSITORY-TOPICS.md       # Suggested repository metadata topics
├── ISSUE-TRIAGE.md                 # Issue response and classification routine
├── COMPATIBILITY.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── ROADMAP.md
├── REMAINING-ISSUES.md
└── .github/workflows/pages.yml     # GitHub Pages deployment
```

Edit only `taskguard/SKILL.md`, then run `python scripts/sync_skill.py` to update the root and Claude plugin copies. CI checks that all copies match.

## Contributing and issue reports

Suggestions, reproducible issues, and improvements are welcome through GitHub Issues and Pull Requests. Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Include the relevant scenario and evidence, and keep changes aligned with the project's strict scope-control principle.

The lightweight response process is documented in [ISSUE-TRIAGE.md](ISSUE-TRIAGE.md). Repository topic suggestions are listed in [docs/REPOSITORY-TOPICS.md](docs/REPOSITORY-TOPICS.md); they still need to be applied in GitHub's repository settings.

## License

TASKGUARD is distributed under the [MIT License](LICENSE). The copyright notice in the license identifies the repository's GitHub account handle as the rights-holder label; change it if a different name should appear.

## العربية

**تحقّق من العمل الفعلي، لا من ادعاء اكتماله فقط.**

TASKGUARD مهارة لوكلاء الذكاء الاصطناعي تساعدهم على فهم الطلب وتنفيذه باحترافية، وفحص المشروع قبل التعديل، واختيار خطة مناسبة، وتنفيذ العمل على مراحل ثم اختبار النتيجة ومراجعة التغييرات. كما تقارن النتيجة بطلب المستخدم، وتكتشف النواقص والتنفيذ الشكلي والتراجعات، وتوجّه الوكيل لإصلاح النواقص المصرّح بها دون توسيع النطاق.

هوية المهارة هي حماية طلب المستخدم والتحقق من التنفيذ الفعلي وإصلاح النواقص المصرّح بها دون توسيع النطاق. تميّز بين وجود الكود وفحصه وتشغيل الاختبارات وتجربة التطبيق فعلياً والتحقق من الخدمات الحية. لا تضيف متطلبات أو ميزات لم يطلبها المستخدم، ولا تعمل كبرنامج اختبارات مستقل. وتعتمد قدرتها على الفحص على الملفات والأدوات والصلاحيات المتاحة للوكيل.

[Open the skill file](taskguard/SKILL.md) · [Report an issue](https://github.com/bib19072011-dev/taskguard-skill/issues)
