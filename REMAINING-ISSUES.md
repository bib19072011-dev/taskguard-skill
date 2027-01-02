# Remaining TASKGUARD Issues

This file lists only work that is still open after the repository changes recorded in the current branch. Items are ordered from lower effort to higher effort. Original numbers refer to the 120-item audit supplied by the project owner.

A documented instruction is not the same as proven agent behavior. Several controls have been added to the skill and covered by specification tests, but they remain part of the behavioral evaluation until real coding-agent runs demonstrate the expected results.

## Level 1 — Small, mostly owner-controlled tasks

1. **Choose and add a project license** (original #91). The repository owner must choose the license; this is a legal/project decision and must not be guessed by a contributor.
2. **Add repository topics** (original #82). Select accurate GitHub topics through repository settings; the current repository connector does not expose a topic-edit action.
3. **Publish the first tagged release** (original #81 and #92). Prepare a version and release after the install smoke tests and minimum behavior benchmark pass. Do not call the current Unreleased state a stable release.
4. **Add genuine screenshots or a short visual walkthrough** (original #84). Capture the real workflow; do not use mockups as evidence that the skill ran successfully.
5. **Create a simple public project page** (original #83). This also requires enabling/configuring GitHub Pages or choosing another host.
6. **Set up a repeatable issue-response routine** (original #105 and #117). Templates are now present, but response ownership and a realistic response target are still needed.

## Level 2 — Medium effort and external validation

7. **Run actual agent tests beyond text-presence checks** (original #21). The current CI validates specification structure; it does not run an AI coding agent.
8. **Build reusable project fixtures for defect categories** (original #22). The scenario document exists, but a runnable fixture project is still needed for each major behavior class.
9. **Test deliberately wrong completion reports** (original #23) and **false-positive findings** (original #24) with controlled repositories.
10. **Create an evaluation scorecard and calculate detection quality** (original #25). Measure missed defects, false alarms, correct statuses, unsupported claims, and scope violations.
11. **Run repair-and-recheck evaluations** (original #26) and **preservation tests** for existing working features (original #27).
12. **Test small, medium, and large projects** (original #28), and **repeat identical scenarios** to measure consistency (original #29).
13. **Test resistance to misleading or manipulated evidence** (original #30).
14. **Smoke-test each installation path** (original #31, #32, and #40). The package layouts and instructions are now present, but actual Claude Code, Claude.ai/Cowork, and Codex activation still require platform runs.
15. **Measure agent-to-agent differences** (original #38). Record each model and version separately; do not generalize from one agent.
16. **Publish genuine before/after examples and independent user reviews** (original #71, #97, and #98). The quick-start example is illustrative, not a real external evaluation.
17. **Submit to relevant skill directories and publish through more than one channel** (original #99 and #104) after install and behavior evidence is ready.
18. **Create an explainer video and technical articles** (original #96 and #100).
19. **Measure discovery-to-install conversion and actual usage** (original #106 and #107). Do this transparently and with privacy in mind; no telemetry is currently added.
20. **Validate the main audience, alternatives, and selection reasons with developers** (original #101, #102, and #103). The README now states the value proposition, but real user feedback is still needed.

## Level 3 — High effort, ongoing engineering work

21. **Benchmark real runtime and UI detection** (original #5 and #41–#56): dead controls, alert delivery, false success messages, mock data, persistence, reload behavior, design craft, identity consistency, responsiveness, usability, accessibility, loading/empty/error states, backend integration, cross-component behavior, performance, and browser compatibility.
22. **Evaluate security behavior with controlled cases and an appropriate specialist review** (original #57–#68). The skill contains safeguards and explicitly limits its security claims; this does not prove that every agent will apply them correctly or that a reviewed app is secure.
23. **Evaluate platform and model changes over time** (original #39 and #109–#110). This requires versioned reruns rather than a one-time documentation edit.
24. **Measure context overhead, runtime, and cost** across different project sizes (original #35, #111, #113, and #114). The skill is currently 450 lines; optimize only after measuring actual context and execution cost without removing critical checks.
25. **Test long-term consistency and maintainability of the scenario suite** (original #115). CI checks specification integrity, but behavioral coverage must grow with evidence.
26. **Review internal instruction overlap and contradictions** (original #112). Copy synchronization is now automated, but synchronized files can still contain logically conflicting rules.
27. **Prepare version/deprecation compatibility rules** (original #118 and #119), including migration notes for any retired instructions or packages.
28. **Reduce single-maintainer dependency** (original #120) by attracting reviewers and a backup maintainer.

## Growth indicators, not engineering defects

- Low stars and forks (original #79 and #80) are visibility/participation indicators, not bugs. They cannot be directly guaranteed by code changes.
- Competition (original #102) is a market condition; the useful response is to prove a clear advantage through independent evaluations, not to claim competitors are worse.
- Awareness and discoverability (original #93) depend on useful documentation, independent recommendations, distribution, and sustained community activity.

## Completion rule

Remove an item from this file only after a verifiable result exists. Documentation-only changes may close a documentation gap, but they do not close a behavioral or platform-test gap.
