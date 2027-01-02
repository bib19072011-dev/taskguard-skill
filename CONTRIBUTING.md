# Contributing to TASKGUARD

Thank you for helping improve TASKGUARD. Contributions should strengthen its central purpose: compare a user's actual request with the work delivered, verify evidence, repair only authorized gaps, and preserve scope.

## Before opening an issue

- Search existing issues for the same problem.
- Include the TASKGUARD version or commit, platform, agent/model, and relevant environment.
- Provide the original task brief and a minimal reproduction or controlled scenario.
- Separate what you observed from what you infer.
- Never include API keys, passwords, private user data, or unredacted logs.

## Issue follow-up

The initial maintainer should review open issues weekly when possible and aim to acknowledge actionable reports within 7 calendar days. This is a target, not a guaranteed response time. Use the classification, evidence, privacy, and response guidance in [ISSUE-TRIAGE.md](ISSUE-TRIAGE.md). Security reports must follow [SECURITY.md](SECURITY.md), not a public issue thread.

## Before opening a pull request

1. Explain which existing requirement or scenario the change improves.
2. Keep changes focused; avoid unrelated features and broad rewrites.
3. If you change skill instructions, edit only `taskguard/SKILL.md`.
4. Run `python scripts/sync_skill.py` to update the root and Claude plugin copies.
5. Run `python scripts/sync_skill.py --check`.
6. Run `python -m unittest discover -s tests -p "test_*.py" -v`.
7. Update `tests/TEST_CASES.md` and `tests/SELF_REVIEW.md` when behavior or expected review decisions change.
8. State whether you ran an actual coding agent, and record its output. A text-presence test is not an agent-behavior test.

## Test evidence

Label every result accurately:
- Specification-integrity tests check the consistency and presence of documented rules.
- Scenario walkthroughs check that the written rules cover expected decisions.
- Independent agent runs test whether a specific agent follows the skill.
- Runtime tests verify a project in a stated environment.

Do not describe one level as proof of another. Do not report an independent run unless it actually occurred.

## Canonical skill file

`taskguard/SKILL.md` is the source of truth. Generated copies are:
- `SKILL.md`
- `skills/taskguard/SKILL.md`

Do not edit those copies independently. The sync script and CI will detect drift.

## Scope and design

- Preserve user intent and the strict scope boundary.
- Prefer concrete evidence to subjective scoring.
- Keep optional improvements separate from defects.
- Do not add capabilities or platform-support claims that have not been verified.
- Do not introduce telemetry, external services, or dependencies without a clear need and review.

## Deprecation

When a rule or file must be retired, explain the reason, affected platform/version, migration path, and removal point in the changelog. Do not silently remove documented behavior.
