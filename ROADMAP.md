# TASKGUARD Roadmap

This roadmap separates work that can be completed in the repository from evidence that requires real agents, external users, or owner decisions. Priorities may change when new evidence arrives.

## Current foundation

- [x] Scope-first execution and requirement-level verification instructions.
- [x] Evidence levels and conservative completion status.
- [x] Interactive and visual review guidance.
- [x] Repair-within-scope and post-repair verification rules.
- [x] 21 controlled scenario specifications and specification-integrity CI.
- [x] Claude plugin package structure and platform-specific installation guidance.
- [x] MIT project license selected by the repository owner.
- [x] Responsive English/Arabic project page source and a GitHub Pages deployment workflow.
- [x] Issue templates, security reporting guidance, contribution guide, issue triage process, changelog, and roadmap.

## Next: prove behavior

- [ ] Run the controlled scenarios with at least two independent coding agents/models.
- [ ] Create reusable project fixtures for missing functionality, false completion claims, regressions, and false-positive findings.
- [ ] Record raw agent outputs and evidence provenance for every run.
- [ ] Measure recall, precision, false-positive rate, requirement-status accuracy, scope violations, and run-to-run consistency.
- [ ] Repeat a subset of scenarios to measure variability.
- [ ] Test repair behavior on clean copies and verify neighboring features after each repair.

## Next: verify platform installs

- [ ] Run `claude plugin validate .` against the packaged plugin with a supported Claude Code CLI.
- [ ] Smoke-test the standalone skill in Claude Code.
- [ ] Smoke-test the skill in Codex CLI and IDE extension.
- [ ] Verify Claude.ai/Cowork plugin upload and activation in an account that supports it.
- [ ] Record platform versions and exact install results in COMPATIBILITY.md.

## Project presence and support

- [x] Build a bilingual static project page in `docs/index.html`.
- [x] Add a GitHub Actions Pages deployment workflow.
- [ ] Enable GitHub Pages with **GitHub Actions** as the publishing source and verify the live deployment.
- [x] Select and document focused repository topics.
- [ ] Apply the topics in GitHub repository settings and verify the metadata.
- [x] Define an issue-triage cadence, acknowledgement target, and response template.
- [ ] Maintain the issue-response routine consistently over time.
- [ ] Capture genuine screenshots or a walkthrough of an actual independent-agent evaluation.

## Before a stable release

- [ ] Complete a minimum independent-agent evaluation set and publish its results.
- [ ] Review security boundaries and the issue-reporting process.
- [x] Confirm the owner-selected license (MIT).
- [ ] Create a versioned release only after the supported installation paths have been smoke-tested and a minimum agent-behavior benchmark is published.
- [ ] Publish a concise walkthrough with genuine, reproducible before/after evidence.

## Longer term

- [ ] Track model and platform changes and periodically rerun the evaluation suite.
- [ ] Measure context, latency, and usage-cost overhead across small, medium, and large projects.
- [ ] Establish a contributor/maintainer backup and a practical issue-response routine.
- [ ] Add deprecation and migration notices when rules or platform packages are retired.
- [ ] Consider a public project page and wider distribution after independent evidence is available.
