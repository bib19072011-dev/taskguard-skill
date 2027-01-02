# Remaining TASKGUARD Issues

This file lists work that is still open after the repository changes recorded in the current branch. Original numbers refer to the 120-item audit supplied by the project owner.

A documented instruction is not the same as proven agent behavior. Specification tests do not establish that independent coding agents consistently follow the skill.

## Level 1 — Small, mostly owner-controlled tasks

1. **Apply repository topics in GitHub settings** (original #82). A focused set of eight topics is selected and documented in `docs/REPOSITORY-TOPICS.md`; the connected GitHub actions do not expose a topic-edit operation, so the metadata itself has not yet been changed.
2. **Publish the first tagged stable release** (original #81 and #92). Do this only after installation smoke tests and a minimum independent-agent behavior benchmark pass. No release is claimed yet.
3. **Capture genuine screenshots or a short visual walkthrough** (original #84). The project page includes a clearly labeled conceptual workflow diagram, not proof of an actual skill run. Capture real before/after evidence after a reproducible agent evaluation.
4. **Activate and verify the public project page** (original #83). The bilingual static page and Actions deployment workflow are present. The repository owner still needs to select **Settings → Pages → GitHub Actions**, then verify a successful deployment and its public URL.

## Level 2 — Medium effort and external validation

5. **Run actual agent tests beyond text-presence checks** (original #21). The current CI validates specification structure; it does not run an AI coding agent.
6. **Build reusable project fixtures for defect categories** (original #22). The scenario document exists, but a runnable fixture project is still needed for each major behavior class.
7. **Test deliberately wrong completion reports** (original #23) and **false-positive findings** (original #24) with controlled repositories.
8. **Create an evaluation scorecard and calculate detection quality** (original #25). Measure missed defects, false alarms, correct statuses, unsupported claims, and scope violations.
9. **Run repair-and-recheck evaluations** (original #26) and **preservation tests** for existing working features (original #27).
10. **Test small, medium, and large projects** (original #28), and **repeat identical scenarios** to measure consistency (original #29).
11. **Test resistance to misleading or manipulated evidence** (original #30).
12. **Smoke-test each installation path** (original #31, #32, and #40). Package layouts and instructions are present, but actual Claude Code, Claude.ai/Cowork, and Codex activation still require platform runs.
13. **Measure agent-to-agent differences** (original #38). Record each model and version separately; do not generalize from one agent.
14. **Publish genuine before/after examples and independent user reviews** (original #71, #97, and #98). The quick-start example is illustrative, not a real external evaluation.
15. **Submit to relevant skill directories and publish through more than one channel** (original #99 and #104) after install and behavior evidence is ready.
16. **Create an explainer video and technical articles** (original #96 and #100).
17. **Measure discovery-to-install conversion and actual usage** (original #106 and #107). Do this transparently and with privacy in mind; no telemetry is currently added.
18. **Validate the main audience, alternatives, and selection reasons with developers** (original #101, #102, and #103). The README now states the value proposition, but real user feedback is still needed.

## Level 3 — High effort, ongoing engineering work

19. **Benchmark real runtime and UI detection** (original #5 and #41–#56): dead controls, alert delivery, false success messages, mock data, persistence, reload behavior, design craft, identity consistency, responsiveness, usability, accessibility, loading/empty/error states, backend integration, cross-component behavior, performance, and browser compatibility.
20. **Evaluate security behavior with controlled cases and an appropriate specialist review** (original #57–#68). Safeguards in the skill do not prove that every agent will apply them correctly or that a reviewed app is secure.
21. **Evaluate platform and model changes over time** (original #39 and #109–#110). This requires versioned reruns rather than a one-time documentation edit.
22. **Measure context overhead, runtime, and cost** across different project sizes (original #35, #111, #113, and #114). Optimize only after measuring actual context and execution cost without removing critical checks.
23. **Test long-term consistency and maintainability of the scenario suite** (original #115). CI checks specification integrity, but behavioral coverage must grow with evidence.
24. **Review internal instruction overlap and contradictions** (original #112). Copy synchronization is automated, but synchronized files can still contain logically conflicting rules.
25. **Prepare version/deprecation compatibility rules** (original #118 and #119), including migration notes for any retired instructions or packages.
26. **Reduce single-maintainer dependency** (original #120) by attracting reviewers and a backup maintainer.

## Operational follow-through

The issue-response routine requested in original #105 and #117 is now documented in `ISSUE-TRIAGE.md` and linked from the contribution guide. It defines a weekly review cadence, a 7-day acknowledgement target, classification steps, and an honest response template. Consistently carrying out the routine remains an ongoing maintainer responsibility.

## Growth indicators, not engineering defects

- Low stars and forks (original #79 and #80) are visibility/participation indicators, not bugs. They cannot be directly guaranteed by code changes.
- Competition (original #102) is a market condition; the useful response is to prove a clear advantage through independent evaluations, not to claim competitors are worse.
- Awareness and discoverability (original #93) depend on useful documentation, independent recommendations, distribution, and sustained community activity.

## Completion rule

Remove an item only after a verifiable result exists. Documentation-only changes may close a documentation gap, but they do not close a behavioral, platform-installation, or public-deployment gap.
