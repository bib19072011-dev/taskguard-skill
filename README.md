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

TASKGUARD is distributed as an agent skill, not as a standalone application or command-line test runner.

1. Download or clone this repository.
2. For a tool that imports one skill file, use the root-level `SKILL.md`. For a tool that installs skill folders, use the `taskguard/` folder containing `SKILL.md`.
3. Confirm that the agent can read the skill instructions.
4. Ask the agent to use the `taskguard` skill when reviewing or completing a task.

Skill-directory conventions differ between tools and versions. Follow the documentation for your agent if it uses a different skills location.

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
├── SKILL.md                 # Single-file skill import
├── taskguard/
│   └── SKILL.md             # Skill-folder import
├── tests/
│   ├── TEST_CASES.md
│   ├── SELF_REVIEW.md
│   └── test_spec_integrity.py
└── .github/workflows/
    └── taskguard-spec-checks.yml
```

The root and nested SKILL.md files are kept identical and checked by the test suite.

## Contributing

Suggestions, reproducible issues, and improvements to the skill instructions are welcome through GitHub Issues and Pull Requests. Please include the relevant scenario and evidence, and keep changes aligned with the project's strict scope-control principle.

## العربية

**تحقّق من العمل الفعلي، لا من ادعاء اكتماله فقط.**

TASKGUARD مهارة لوكلاء الذكاء الاصطناعي تساعدهم على فهم الطلب وتنفيذه باحترافية، وفحص المشروع قبل التعديل، واختيار خطة مناسبة، وتنفيذ العمل على مراحل ثم اختبار النتيجة ومراجعة التغييرات. كما تقارن النتيجة بطلب المستخدم، وتكتشف النواقص والتنفيذ الشكلي والتراجعات، وتوجّه الوكيل لإصلاح النواقص المصرّح بها دون توسيع النطاق.

هوية المهارة هي حماية طلب المستخدم والتحقق من التنفيذ الفعلي وإصلاح النواقص المصرّح بها دون توسيع النطاق. تميّز بين وجود الكود وفحصه وتشغيل الاختبارات وتجربة التطبيق فعلياً والتحقق من الخدمات الحية. لا تضيف متطلبات أو ميزات لم يطلبها المستخدم، ولا تعمل كبرنامج اختبارات مستقل. وتعتمد قدرتها على الفحص على الملفات والأدوات والصلاحيات المتاحة للوكيل.

[Open the skill file](taskguard/SKILL.md) · [Report an issue](https://github.com/bib19072011-dev/taskguard-skill/issues)
