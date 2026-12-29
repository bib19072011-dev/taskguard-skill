# TASKGUARD

**Verify the work, not just the completion claim.**

TASKGUARD is an agent skill for checking whether delivered work actually satisfies the user's original request. It helps an AI coding agent inspect the result requirement by requirement, identify incomplete or superficial implementations, detect regressions and integration issues, and complete missing work without expanding the requested scope.

> The original user request is the source of truth. TASKGUARD does not authorize unrelated features, redesigns, or refactoring.

## What it checks

- Breaks the original request into independently verifiable requirements.
- Defines observable acceptance criteria for each requirement.
- Inspects actual files, behavior, dependencies, and affected paths.
- Detects regressions, broken integrations, hidden defects, and silent omissions.
- Checks relevant normal, boundary, invalid, loading, and failure cases.
- Flags placeholder UI, mock-only behavior, hardcoded results, and fake success states.
- Reviews relevant code quality, performance, basic security, and compatibility risks.
- Calculates a conservative completion percentage from completed atomic requirements.
- Reports evidence, separates confirmed defects from unverified risks, and prioritizes findings.
- Repairs missing work within the original scope, then repeats verification.

## Install

TASKGUARD is distributed as an agent skill, not as a standalone application or command-line test runner.

1. Download or clone this repository.
2. Copy the `taskguard` skill folder into the skills directory supported by your AI coding agent.
3. Confirm that the agent can read `taskguard/SKILL.md`.
4. Ask the agent to use the `taskguard` skill when reviewing or completing a task.

Skill-directory conventions differ between tools and versions. Follow the documentation for your agent if it uses a different skills location.

## Use it

After implementation, give your coding agent a request such as:

```text
Use the TASKGUARD skill to verify the implementation against my original request.

Inspect the actual result, check every original requirement separately,
identify regressions and incomplete or superficial work, and provide
evidence for each status. Fix in-scope missing requirements where possible,
then repeat the checks. Do not add features I did not request.
```

For reliable verification, keep the original request available in the conversation or provide it to the agent. If the original request is missing, TASKGUARD instructs the agent not to reconstruct it by guessing.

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
└── taskguard/
    └── SKILL.md
```

## Contributing

Suggestions, reproducible issues, and improvements to the skill instructions are welcome through GitHub Issues and Pull Requests. Please include the relevant scenario and evidence, and keep changes aligned with the project's strict scope-control principle.

## العربية

**تحقّق من العمل الفعلي، لا من ادعاء اكتماله فقط.**

TASKGUARD مهارة لوكلاء الذكاء الاصطناعي تساعد على مقارنة النتيجة المنفذة بطلب المستخدم الأصلي، وفحص المتطلبات واحدًا واحدًا، واكتشاف النواقص والتنفيذ الشكلي والتراجعات ومشكلات الترابط. ويمكنها توجيه الوكيل لإكمال النواقص ضمن النطاق الأصلي ثم إعادة التحقق.

المهارة لا تضيف متطلبات أو ميزات لم يطلبها المستخدم، ولا تعمل كبرنامج اختبارات مستقل. وتعتمد قدرتها على الفحص على الملفات والأدوات والصلاحيات المتاحة للوكيل.

[Open the skill file](taskguard/SKILL.md) · [Report an issue](https://github.com/bib19072011-dev/taskguard-skill/issues)
