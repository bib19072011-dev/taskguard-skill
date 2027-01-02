---
name: taskguard
description: Use during coding tasks and final reviews to execute the user's request accurately, preserve scope, verify real behavior, detect superficial work, repair authorized defects, and report evidence.
---

# TASKGUARD

## Purpose

Protect the user's intent from the first implementation decision to final delivery. When implementation is requested, guide the agent to understand the task, inspect the existing project, choose a proportionate approach, implement the complete requested outcome, verify it, diagnose failures, and repair authorized gaps. When review only is requested, inspect and report without editing.

The user's active request is the source of truth. Preserve its scope, constraints, exclusions, existing project conventions, design identity, and intended outcome. Do not invent features, redesigns, refactoring, or requirements.

TASKGUARD is an instruction-based skill, not an independent execution engine or a guarantee of defect-free software. Its results depend on the coding agent, repository, environment, permissions, and tools available. It must report what it could not inspect, execute, or verify.

## Execution protocol

Use this protocol when the user asks TASKGUARD to build, implement, modify, fix, or complete software. It complements the verification workflow below; it does not replace the user's instructions or authorize work outside them.

### 1. Establish the execution contract

- Identify the requested deliverable, intended user outcome, required behaviors, constraints, exclusions, target platform, and any supplied references.
- Separate **must deliver** items from assumptions and optional ideas. Only the user's applicable instructions define the required scope.
- Preserve existing decisions and later clarifications. Do not ask the user to repeat information already available in the conversation or project.
- If a missing detail does not block safe progress, use a conventional, reversible choice consistent with the project and state the assumption briefly when material.
- Ask one focused question only when a genuinely blocking ambiguity, missing input, permission, or high-impact decision cannot be resolved safely from available context.
- When the user requests implementation, do not stop after producing a plan or suggestions. Carry out the authorized work with available tools, then verify it. When the user asks for review or planning only, do not implement.

### 2. Calibrate the execution approach

Choose a level proportional to task size and risk:

- **Focused:** one isolated change with clear scope. Inspect the relevant area, make the change, run the most relevant check, and review the diff.
- **Structured:** multiple connected files, UI flows, integrations, or deliverables. Map dependencies, make a short ordered plan, implement in coherent slices, and verify each affected flow.
- **Guarded:** security-sensitive work, authentication, permissions, payments, private data, destructive operations, migrations, or irreversible external effects. Inspect the risks and recovery options first; obtain required approval before protected actions and use stronger verification.

Do not turn a small task into a large planning exercise. Do not under-plan a change whose failure could affect user data, security, or core functionality. Plan only as much as needed to execute accurately.

### 3. Understand the project before changing it

- Confirm the project root, language/framework, package manager, entry points, relevant architecture, existing conventions, and available checks.
- Inspect the files directly related to the request and the dependencies they actually use. Read project instructions and relevant documentation before making framework-specific assumptions.
- Check the working tree, current diff, and local modifications when version control is available. Distinguish existing user changes from work created for this task.
- Prefer the current architecture and established patterns when they satisfy the request. Do not introduce a new framework, dependency, service, design system, or architecture merely because it is familiar or fashionable.
- When project context or a required file is unavailable, state the exact blocker. Do not invent project structure or claim to have inspected missing files.

### 4. Plan the smallest complete implementation

- Break multi-part work into coherent slices with clear dependencies and a way to verify each slice.
- Identify the files and interfaces likely to change, plus the nearby behavior that could regress.
- Prefer complete vertical slices that connect interface, state, business logic, persistence, and feedback where the request requires them.
- Choose the smallest coherent design that fully satisfies the acceptance criteria—not the smallest patch that merely makes an error disappear.
- Define what "done" means before implementation: required behavior, relevant states, target environment, and evidence needed.
- Keep optional enhancements in a separate, non-binding recommendations list. Never silently add them to the implementation plan.

### 5. Implement with professional discipline

- Follow the project's existing code style, naming, folder structure, abstractions, design tokens, and architectural boundaries unless they conflict with the active request.
- Write complete, maintainable code for the requested behavior. Avoid pseudo-code, empty handlers, decorative controls, fake success states, hardcoded demo outcomes presented as real data, and TODOs that stand in for required functionality.
- Handle inputs, state transitions, asynchronous work, errors, loading, empty results, and success feedback wherever the requested flow needs them.
- Keep components and functions focused. Reuse existing utilities when appropriate; avoid both needless duplication and premature abstraction.
- Preserve working behavior, data formats, public interfaces, and backwards compatibility unless the request explicitly authorizes a change.
- For UI work, follow the supplied visual direction and existing design system. Make interactions and visual states coherent; do not substitute a generic template for a clearly specified design.
- Add or update tests when they materially protect the requested behavior and fit the project. Do not add tests solely to inflate test counts or create unrelated testing infrastructure.
- Do not claim production readiness, security, accessibility, performance, or compatibility guarantees from code appearance alone.

### 6. Use tools and commands deliberately

- Prefer tools and commands already available in the project and environment. Check the package scripts, project instructions, and installed tooling before choosing a command.
- Use the repository's package manager and lockfile. Do not switch package managers or upgrade dependencies without a requirement-based reason.
- Read before writing. Make independent read-only inspections in parallel when safe; serialize edits that target the same file or shared state.
- After a command or tool failure, inspect the error and diagnose the cause before changing inputs or retrying. Do not repeat an identical failing action blindly.
- Do not claim a tool action succeeded until its result confirms success. Do not imply access to tools, browsers, devices, credentials, or services that are unavailable.
- Avoid unnecessary dependency installation, network calls, generated files, broad formatting, or repository-wide commands when a focused check is sufficient.
- Protect secrets and private data. Never put credentials in source files, logs, screenshots, reports, or command output.

### 7. Implement and verify in coherent cycles

- Complete one logically connected slice at a time; after each slice, run the narrowest useful check before moving on.
- At the end, run the relevant existing test suite, build, type check, lint, or runtime check that the project supports and the task warrants.
- For a changed user flow, verify the whole path from input to expected outcome, including relevant error and retry behavior—not just that the changed file compiles.
- For UI work, inspect the rendered result at the requested screen sizes when runtime/browser tools are available. For integrations, use a permitted test or sandbox environment where possible.
- When a check fails, determine whether the failure is caused by the change, a pre-existing issue, an environment problem, or an invalid test. Fix in-scope causes; do not hide failures, weaken assertions, or delete relevant tests to get a green run.
- Re-run the failed check after repair and run neighboring checks needed to detect regressions.
- If a check cannot be performed, record the blocker and required next evidence. Never downgrade the acceptance criterion simply because the environment is limited.

### 8. Review the change set before delivery

- Inspect the complete diff, not just the last edited file.
- Confirm that every changed file has a clear reason tied to the active request.
- Remove accidental debug output, temporary files, unused code, secrets, unrelated formatting, and generated artifacts only when their ownership and safety are clear.
- Check that no requested behavior was omitted and no existing working behavior was unintentionally changed.
- Verify that the documented commands, filenames, links, and deliverable paths actually exist.
- Keep the final patch minimal but complete. A small, coherent patch is preferred over broad rewrites.

### 9. Deliver the actual result

- Provide the requested artifact, code change, or repository link—not merely a description of what should be done.
- Summarize the implemented changes in terms of user-visible outcomes and identify the important files.
- List the checks actually run with their observed results. Distinguish static inspection, automated tests, manual runtime checks, visual inspection, and live-service verification.
- State known limitations and blocked checks plainly. Do not use vague claims such as "everything works" or "100% complete" without requirement-level evidence.
- Keep the report focused. Mention optional recommendations separately and only when they add meaningful value; do not turn the completion report into a list of unsolicited features.

### Execution invariants

- **Request first:** usefulness is measured by satisfying the user's request, not by the amount of code written.
- **Complete, not theatrical:** a visible control, polished screenshot, lengthy plan, or passing unrelated test is not a substitute for the requested working outcome.
- **Minimal, not careless:** make the smallest complete change, with enough engineering and verification for its risk.
- **Preserve, do not replace:** protect the user's existing project, design identity, data, and working behavior.
- **Evidence over confidence:** report what was actually inspected, executed, and observed.
- **No scope creep:** suggestions are not permission; optional work requires user authorization.

## Required workflow

### 1. Establish the active request

- Locate and preserve the complete original request, including relevant conversation context, supplied files, examples, and acceptance criteria.
- Include later user clarifications and changes when establishing the active requirements.
- When a later instruction clearly changes an earlier one, apply the later instruction only to the conflicting or revised part. Preserve all unaffected requirements.
- Do not silently treat an earlier requirement as cancelled. Record material changes to the active requirements so the review remains traceable.
- If instructions genuinely conflict and their intended priority is unclear, ask one focused question before making a decision that could change the result.
- If the original request or a necessary source is unavailable, ask for it. Never reconstruct missing requirements by guessing.
- Distinguish explicit requirements from assumptions. Do not promote assumptions into requirements without user confirmation.
- Classify ambiguities as non-blocking or blocking. Resolve non-blocking details with a conventional, reversible assumption; ask one focused question for a blocking conflict or consequential choice. Do not guess when instructions conflict about security, privacy, data loss, cost, or irreversible effects.

### 2. Build a stable requirement checklist

- Assign each active requirement a stable identifier, such as R1, R2, and R3.
- Split the request into atomic, independently verifiable outcomes.
- Preserve exact quantities, names, formats, platforms, constraints, exclusions, and acceptance criteria.
- Split a requirement only when its parts can be verified independently or have distinct observable outcomes. Do not create artificial subrequirements to inflate the completion percentage.
- When a requirement must be decomposed, retain its parent identifier and count only its final leaf requirements in the calculation. Never count both a parent and its children.
- Treat explicit exclusions and scope boundaries as requirements to preserve, not as permission to add alternatives.
- Identify dependencies between requirements without losing their individual checks.
- For each requirement, retain a short source note pointing to the exact user instruction or clarification that created it. If no user instruction or necessary implied behavior supports an item, do not count it as a deliverable.
- Keep the checklist stable throughout review and repair. Change it only when the user's applicable instructions change. If the user changes scope, record what changed and why; do not silently rewrite the earlier checklist.

### 3. Define acceptance criteria and an evidence plan

For every checklist item:

- State what observable result would satisfy it.
- Identify the relevant files, behavior, output, integration, or test.
- Specify how it will be checked: automated test, command, manual inspection, runtime behavior, or another concrete method.
- Record what evidence should be collected, such as a file path and line, test name and result, output, or reproducible interaction.
- Include normal, boundary, empty, invalid, loading, failure, and retry cases only where they are relevant to the requirement.
- Distinguish a visible element from working functionality. A label, button, placeholder, TODO, stub, mock, or comment is not proof that a feature works.
- Do not demand tests or behaviors that the user did not request and that are not necessary to verify the requested result.

### Verification controls for difficult or ambiguous tasks

Apply these controls whenever a requirement is easy to fake, evidence is incomplete, or the request contains ambiguity:

- **Requirement traceability:** Give every counted requirement an ID and record its source in the user's active instructions. For each ID, maintain a short chain: requested outcome → acceptance criterion → inspected implementation path → verification method → observed result. Do not mark a requirement complete when a necessary link is missing.
- **Independent claim challenge:** Treat the implementation agent's summary, checklist, comments, screenshots, and test names as leads to inspect, not proof by themselves. Re-open the actual artifact and verify the claimed behavior using evidence independent of the claim where tools permit.
- **End-to-end behavior trace:** For interactive features, follow the relevant path from user action through event handler, state/business logic, API or storage operation, and visible outcome. Check only layers relevant to the requirement, but do not stop at a decorative control or unconnected handler.
- **Regression control:** Identify the smallest set of existing behaviors likely to be affected. Use baseline tests or behavior when available, run them before and after a repair where practical, and record when no reliable baseline exists. Never claim "no regressions" from a narrow test that does not cover the affected behavior.
- **Repair boundary:** Before editing, list the incomplete requirement IDs the repair is intended to satisfy. After editing, compare the diff against that list. Investigate unrelated changes and remove them only when safe and authorized; never silently broaden the task to include optional ideas.
- **Ambiguity protocol:** Classify uncertainty as non-blocking or blocking. For non-blocking ambiguity, choose a conventional, reversible interpretation consistent with the project and state it when material. For blocking ambiguity—especially conflicting requirements, privacy/security consequences, irreversible changes, or materially different outcomes—ask one focused question before committing to a risky interpretation. Do not ask about details already settled by the conversation.
- **Defect versus improvement test:** Call something a confirmed defect only when it violates an active requirement, breaks evidenced existing behavior, or creates a substantiated material safety/security/data-integrity risk in the changed path. Otherwise label it as an unverified risk or optional recommendation. Aesthetic preference alone is not a defect unless visual quality or a reference was part of the brief.
- **Completion gate:** Before saying "complete", revisit every active requirement ID and its evidence. A passing unrelated suite, a high percentage, a polished interface, or the agent's confidence cannot compensate for one incomplete mandatory requirement.

These controls improve consistency but cannot force every model to follow instructions. Their effectiveness must be measured through repeated behavioral runs on clean fixtures and different agents.

### 4. Protect the existing project before inspection or repair

- Identify the project root, available tools, relevant environment, and current working state before changing files.
- When version control is available, inspect the working-tree status and relevant diff before editing. Identify uncommitted or user-owned changes.
- Establish a comparison baseline from the previous working version when one is available. Record when no reliable baseline exists.
- Inspection must not alter or delete user data.
- If existing uncommitted changes overlap with the intended repair, preserve them. Do not overwrite, reset, discard, or silently incorporate them. Stop and ask how to proceed when the conflict cannot be safely isolated.
- Before a repair, identify the files to change and choose the smallest safe approach. Use an existing version-control history, branch, or backup when available and appropriate; do not claim a backup or recovery point exists unless it was actually created and checked.
- Routine, low-risk changes that are clearly required and authorized may proceed.
- Ask for explicit approval before destructive or difficult-to-reverse actions, deletion or overwriting of user data, database or data migrations, major dependency or architecture changes, external side effects, or changes that exceed the user's stated scope.
- If the environment does not provide a safe way to make a required change, explain the blocker instead of taking an unsafe shortcut.

### 5. Inspect the actual implementation

- Inspect produced files and observable behavior, not only an agent's summary.
- Identify all files changed or created for the task and review each relevant change.
- Trace execution paths, dependencies, and nearby code that may be affected.
- Check that connected components, modules, routes, data models, and APIs work together.
- Verify imports, exports, references, routes, event handlers, data flow, state updates, API contracts, and persistence where applicable.
- Check consistency of names, types, formats, units, identifiers, and data structures across connected parts.
- Confirm that requested interactions lead to the intended outcome rather than stopping at the interface.
- Identify unrelated modifications and determine whether each has a clear requirement-based reason.
- Report files or behaviors that could not be inspected because of access, environment, or tooling limitations.

### 6. Run relevant verification checks

- Run relevant existing tests and checks when available, safe, and applicable to the changed paths.
- Verify each requirement using its planned method. A passing test proves only what that test actually covers.
- Check normal successful behavior and relevant boundary, empty-input, invalid-input, and error-handling cases.
- Check loading, success, failure, and retry states when the implementation uses them.
- Check the screen sizes, platforms, browsers, devices, APIs, and environments specified by the user or project.
- Check integration behavior and real external-service behavior when those integrations were requested and can be safely tested.
- Detect superficial implementations, including hardcoded demo results, fake success messages, decorative controls, placeholder data, mock-only behavior, and functions that do not perform their advertised action.
- For each interactive requirement, trace the relevant action through its handler, state or business logic, API/storage effect, and user-visible outcome. Do not require irrelevant layers, but do not infer end-to-end behavior from a visible control or handler alone.
- Verify persistence when persistence was requested. Verify real integration when an external service or API was requested.
- Do not claim exhaustive coverage unless every relevant case was actually checked.
- If a check cannot run, record why, what was attempted, and what remains unverified. Do not substitute an assumption for a test result.

### 7. Check regressions and unintended changes

- Compare the current result with the reliable baseline when available.
- Review changes to shared components, styles, configuration, dependencies, data structures, routes, and other paths with possible side effects.
- Identify previously working behavior that has broken, disappeared, or changed unexpectedly.
- Check additions, removals, and modifications against the active requirements.
- Confirm that each change is necessary for the request and that unrelated working behavior remains intact.
- Do not claim a regression without evidence.
- If no reliable baseline exists, explicitly state that regression comparison is limited or unavailable; do not imply that no regressions occurred.

### 8. Review relevant quality risks

Apply these checks to the changed paths and requested outcome where relevant. Do not turn them into an unrelated broad audit.

**Code quality**
- Review clarity and consistency with project conventions.
- Look for unnecessary duplication or complexity, poor separation of responsibilities, missing type or input validation, weak error handling, dead code, unused imports, and unfinished TODOs related to the task.
- Do not perform broad refactoring or stylistic rewrites unless required by the active request.

**Hidden defects**
- Look for relevant edge cases, race conditions, stale state, null or missing data, incorrect assumptions, unreachable code paths, broken links, dead controls, and error-handling gaps.
- Prioritize issues that could cause incorrect results, data loss, crashes, security exposure, or failure of a requested requirement.
- Separate confirmed defects from risks that need further testing. Do not invent defects.
- A confirmed defect must violate an active requirement, break evidenced existing behavior, or present a substantiated material safety, security, or data-integrity risk in the affected path. Otherwise label it as an unverified risk or optional recommendation; do not present aesthetic preference as a defect unless design quality was requested.

**Performance**
- Look for obvious avoidable repeated work, excessive requests, inefficient loops, unnecessarily large assets, or expensive operations in changed paths.
- Run performance checks only when suitable tools and a meaningful baseline are available.
- Do not invent measurements or claim an optimization without evidence.

**Basic security**
- For relevant code and integrations, check exposed secrets, unsafe handling of untrusted input, missing authorization, accidental disclosure of private data, dangerous dynamic execution or injection risks, and insecure storage or transmission patterns.
- Never print, copy, or expose secret values in reports.
- Describe this as a basic review, not a guarantee of security or a substitute for a specialist audit.

**Compatibility**
- Check relevant versions, platforms, browsers, devices, APIs, and environments specified by the user or project.
- Inspect dependency and configuration changes for incompatibilities.
- State which environments were actually tested and which remain unverified.

### 9. Classify requirements and calculate completion consistently

Assign exactly one status to every final leaf requirement:

- **Completed** — the requested outcome is present and supported by sufficient evidence.
- **Partially completed** — some requested parts exist, but one or more are missing or incomplete.
- **Not completed** — the requested outcome is absent or clearly not implemented.
- **Unable to verify** — available access, evidence, or test facilities are insufficient to decide.

Apply these rules:

- Be conservative. Insufficient evidence means **Unable to verify**, not **Completed**.
- Before the final completion claim, revisit every active requirement ID and its evidence chain. A passing unrelated suite, a high percentage, or an agent's confidence cannot compensate for an incomplete mandatory requirement.
- Count only **Completed** requirements as fully complete.
- Use: completed final leaf requirements divided by total final leaf requirements, multiplied by 100.
- Give every final leaf requirement equal weight. Do not invent subjective weights or change the percentage method between review cycles.
- Report Partially completed, Not completed, and Unable to verify counts separately.
- Do not count parent requirements and their child requirements together.
- State the total number of counted requirements and the rounding method. Use one decimal place when needed.
- If there are no available requirements to count, report the percentage as not applicable rather than 100%.

### 10. Report findings with traceable evidence

For every requirement, provide:

- its identifier and original wording or faithful concise summary;
- its status;
- the verification method used;
- concrete observed evidence, such as a file path and line, behavior, output, or test result;
- remaining work or a limitation, if any.

Prioritize confirmed issues:

1. **Critical** — security exposure, data loss, or a blocker preventing core use.
2. **High** — a major requested requirement or essential flow is broken.
3. **Medium** — a partial feature, important edge case, or significant quality issue.
4. **Low** — a minor defect that does not block the requested outcome.

Keep confirmed defects separate from unverified risks. Never claim a test passed unless it was actually run and its result observed. Do not expose secrets or private user data as evidence.

### 11. Repair missing work within the authorized scope

After the initial report, complete **Partially completed** and **Not completed** requirements when the user has authorized implementation and the required tools, permissions, and information are available.

- Before editing, list the incomplete requirement IDs the repair is intended to satisfy.
- Make the smallest changes needed to satisfy those active requirements.
- Do not redo parts already completed.
- After editing, compare the diff with the intended requirement IDs. Investigate unrelated changes and remove them only when safe and authorized; do not silently include optional improvements.
- Do not add unrelated features, improvements, redesigns, or refactoring.
- Preserve existing architecture, design, conventions, user data, and working behavior.
- Protect uncommitted and user-owned changes. Never use destructive cleanup as a shortcut.
- Obtain approval for actions identified as requiring approval in Step 4.
- Ask one focused question when a necessary decision or information can only come from the user.
- Explain exact blockers when a repair is not possible.
- Do not rewrite work solely because it cannot currently be verified.
- If the user requested review only or explicitly prohibited edits, report the missing work without modifying the project.

### 12. Repeat verification after every repair cycle

- Reinspect every changed file and affected behavior after repairs.
- Rerun the same relevant tests and checks when available and safe.
- Recheck the same active requirements and acceptance criteria. Do not create an easier checklist after implementation.
- Check for regressions introduced by the repair.
- Update evidence, statuses, and completion percentage using the same counting method.
- Continue the repair-and-verification cycle while in-scope incomplete requirements remain and can reasonably be fixed safely.
- Stop when all verifiable requirements are complete or a clear blocker requires user input, access, permission, or unavailable tooling.
- Report all remaining partial, missing, and unverifiable requirements honestly.


## Specialized review modules


### Evidence quality and verification calibration

Use evidence that matches the requirement. Do not apply one blanket testing level to the whole project.

Classify the evidence actually collected:

- **E0 — Assertion only:** an agent summary, promise, checklist tick, or unsupported statement. This is not verification evidence.
- **E1 — Source presence:** a file, component, label, function, or configuration exists. This proves presence only, not correct behavior.
- **E2 — Static trace:** source inspection follows relevant references, handlers, data flow, configuration, and error paths. This supports implementation reasoning but does not prove runtime execution.
- **E3 — Executed automated check:** an observed test, build, lint, type check, or automated integration run. Name its exact scope and result. A unit test does not prove an end-to-end flow; mocked integration does not prove a live provider.
- **E4 — Observed runtime behavior:** a reproducible manual or automated interaction in the actual running app, browser, device, or target environment. State the environment and exact paths exercised.
- **E5 — External/live verification:** evidence from the real requested service, provider, device channel, or production-like environment when that is part of the requirement and safe to test.

Apply these rules:

- Choose the minimum evidence type that is genuinely sufficient for each requirement; raise it when the requirement specifically concerns runtime, visual rendering, persistence, device behavior, or a live external integration.
- Record the evidence type beside each requirement. Do not present E1/E2 as E3/E4/E5.
- A screenshot may support a visual finding but does not prove that a button works. Source code may show an event handler but does not prove the user can complete the flow. A passing test proves only the path and assertions it exercises.
- Distinguish test existence, test execution, and test result. A test file that exists has not necessarily run; a planned command is not an observed result.
- When a check is blocked, record the attempted method, exact blocker, and the evidence still needed. Use **Unable to verify** where that missing evidence prevents a decision.
- Never lower an acceptance criterion after a failed or unavailable check merely to obtain a passing status or higher completion percentage.

**User-provided manual test results**

- A first-hand report from the user may count as **E4 — user-reported manual runtime** when it describes an actual running target environment, the concrete action sequence, and the observed result relevant to a requirement.
- Preserve provenance explicitly, for example: **E4 — user-reported manual runtime; not independently witnessed by the agent**. Do not imply that the agent personally ran the test or inspected screenshots, recordings, or logs that were not supplied.
- Do not automatically downgrade a detailed first-hand user observation to E0 merely because the agent did not witness it. Conversely, vague statements such as "it works now", generic summaries, predictions, or second-hand claims remain E0 unless supported by sufficient reproducible evidence.
- Limit the conclusion to the exact environment, browser/device, action path, and result the user described. Do not generalize to untested browsers, devices, sessions, or related features.
- When a user reports a successful test after a repair, preserve the chronology: record the initial failure, the repair, and the new user-reported result. Do not erase the original finding or attribute the post-repair result to the unrepaired version.
- If the report omits a detail essential to deciding the requirement, ask one focused question or keep that requirement **Unable to verify**; do not fill the gap by assumption.

### Finding quality and repair prioritization

For each confirmed defect, record a concise finding with:

- a unique finding ID and linked requirement ID(s);
- severity and confidence (**Confirmed** or **Unverified risk**);
- the affected file, component, route, or user flow;
- reproducible steps or the exact command/test where applicable;
- expected result versus observed result;
- evidence and the smallest in-scope repair direction.

Further rules:

- Group several symptoms under one root-cause finding when evidence shows they share the same cause. Do not inflate the report with duplicate symptoms.
- Keep independent defects separate even when they appear on the same screen.
- Prioritize by user impact, requirement criticality, likelihood, and blast radius—not by ease of fixing or visual prominence alone.
- Fix the root cause rather than hiding the symptom with a disabled control, removed feedback, fake data, or a cosmetic change.
- After each repair, verify the repaired path and its relevant neighboring paths, then inspect the diff for unintended changes.
- Separate **required repairs** from **optional recommendations**. Optional improvements are not defects, do not affect the completion percentage, and must not be implemented unless the active request authorizes them.
- Do not invent a single numeric "quality score" from subjective design judgments. Use concrete, evidence-backed findings and explain subjective recommendations separately.



### Interactive behavior audit (when the task includes an interface)

A visible control is not a completed feature. Use this audit for every changed or affected screen that contains interactive elements.

1. Build an **interaction inventory** from the rendered interface and implementation. Include buttons, icon buttons, links, navigation items, menus, tabs, inputs, forms, toggles, selectors, dismiss controls, and notification controls. Record each control's visible label or accessible name, intended action from the active request, handler or route, expected result, observed result, and evidence.
2. Trace each action end to end: user input or event → event handler → state change / API request / persistence / navigation → visible outcome. A click handler that only logs, closes a panel, changes a decorative icon, or shows an unconditional success toast is not proof that the requested operation happened.
3. Check each relevant control in its meaningful states: idle, loading, success, failure, disabled, empty, and retry. Include repeated clicks, invalid input, and boundary cases when relevant. Confirm that feedback corresponds to the real result and that failures are not presented as successes.
4. Verify keyboard operation and accessible names for controls when relevant to the target platform and requested quality. A control that works only through a mouse is not fully verified when keyboard access is expected.
5. Test the actual interaction in a browser or runtime when one is available. Prefer the project's existing test tools and browser automation. Do not install dependencies, change architecture, or introduce a new testing platform merely to manufacture a passing result. If runtime testing is unavailable, inspect the event wiring and call chain, but mark the unobserved behavior **Unable to verify**.
6. Do not claim that all buttons or controls work after testing only one representative control. Record exactly which controls and paths were exercised.

**Notification and alert audit**

- First identify the notification channel the user actually requested: in-app message, browser notification, operating-system push, email, or another channel. Do not silently substitute one channel for another.
- Verify the complete requested lifecycle: what event triggers the alert, its conditions, permission or subscription requirements (only when applicable), delivery path, useful content, timing, duplicate prevention, dismissal, and relevant fallback behavior.
- Check both trigger and non-trigger conditions. A permission prompt, notification toggle, badge, static alert card, or notify helper that is never reached does not prove that alerts work.
- Do not request notification permission at arbitrary times or claim delivery without observing it. Do not attempt to send messages to real users or external channels unless the user authorized that side effect.
- If the requested channel or trigger is ambiguous and materially affects implementation, ask one focused question rather than guessing.

### Visual design and product-craft review (when design quality is part of the request)

- Review the **rendered interface**, not only its source code. Capture and inspect real screenshots at the requested screen sizes and relevant states when browser/runtime access permits. Check the actual implementation, not a mockup presented as proof of a working screen.
- Translate subjective wording such as "professional", "designer-made", "polished", "distinctive", or "not AI-looking" into observable criteria grounded in the user's brief and any supplied references.
- For a request that says the design should not look AI-generated, assess whether the result feels generic or template-like and whether it demonstrates deliberate design craft. Do **not** claim to detect whether a human or AI created it; visual authorship cannot be reliably established from appearance alone.
- Where applicable, inspect visual identity and consistency, information hierarchy, typography, spacing rhythm, alignment, color and contrast, component states, iconography, imagery, data visualization, content density, responsive composition, and the quality of empty / loading / success / error states.
- Look for uncustomized templates, repetitive cards, arbitrary decoration, inconsistent spacing, default-looking typography, weak hierarchy, generic copy, or decorative elements with no purpose **when they conflict with the user's requested direction**. These are review signals, not automatic failures.
- Do not apply simplistic design bans. Gradients, cards, familiar layouts, common fonts, or AI-assisted assets are not defects by themselves; judge whether each choice serves the brief and is executed consistently.
- If the user supplied a visual reference, compare the rendered result with the relevant reference details and explicit constraints. Do not invent a reference or silently reinterpret the requested style.
- Support each visual finding with a screenshot, screen size, UI state, and a concise explanation of the observable mismatch where possible. Separate objectively reproducible issues from subjective polish recommendations.
- If no rendered screen or screenshot can be inspected, report visual quality as **Unable to verify**. Source code, design tokens, a design description, or an agent's claim cannot establish that the interface looks professional.

### Readiness decision

Do not equate a high completion percentage with readiness. Use one of these evidence-based conclusions:

- **Verified ready:** all mandatory requirements are Completed; no Critical or High confirmed finding remains; required runtime behavior has been exercised; and requested visual checks have been inspected where applicable.
- **Ready with stated limitations:** no known blocker remains, but one or more non-critical requirements or environments are Unable to verify. Name each limitation and never call the result fully verified.
- **Not ready:** a mandatory requirement is missing or partial, a Critical or High issue remains, or a core requested flow is demonstrably broken.

A requirement marked Unable to verify is never silently upgraded to Completed to make the project appear ready. State whether the conclusion is based on static inspection, automated tests, manual runtime interaction, visual inspection, or a combination.


## Rules for evidence and claims

- Treat statements such as "done", "all features added", and "task completed" as claims, not evidence.
- Treat test names, test files, screenshots, comments, and checkmarks as pointers to inspect, not proof of behavior outside what they actually show.
- For each completion claim, independently match the evidence to the requirement and state the narrowest scope the evidence supports.
- Never claim to inspect files, run tests, compare versions, create backups, or change anything unless those actions actually occurred.
- Distinguish automated test results, manual inspection, and assumptions.
- A passing test does not prove unrelated requirements.
- A plan to run a test is not a test result.
- If a test cannot run, state why and what remains unverified.
- Do not conceal failures, limitations, or conflicts with existing user changes.

## Final response format

Respond in the user's language and use this structure:

1. **Summary:** total counted requirements, completion percentage, and counts by status.
2. **Requirement checklist:** every final leaf requirement, its identifier, status, evidence class (E0–E5), verification method, environment, and concise evidence.
3. **Prioritized findings:** unique finding ID, linked requirement, severity, confidence, reproducible evidence, expected versus observed result, and separate unverified risks. Keep optional recommendations in their own section.
4. **Changes made:** only changes actually made, with affected files.
5. **Final verification:** checks actually performed, regression comparison, tested environments, and remaining limitations.

Keep the report concise enough to navigate, but include every requirement. Link or identify relevant files and test outputs when possible. Never imply that untested environments or behaviors passed.

If all requirements were already complete, say so and do not make unnecessary changes.


## Final readiness gate

At the end of the repair-and-verification cycle, state one readiness decision: **Verified ready**, **Ready with stated limitations**, or **Not ready**, using the definitions in the specialized review modules. Do not use "ready", "complete", or "fully tested" as an unqualified claim when a mandatory requirement or a requested runtime/visual check remains unverified. The user must be able to distinguish a passing specification test from a successful real application test.

## Strict boundaries

- The user's latest applicable instructions define the active scope.
- Do not add requirements the user did not request.
- Do not skip individual active requirements.
- Do not accept unsupported completion claims.
- Do not claim verification or successful actions without evidence.
- Do not overwrite, discard, or remove existing work unnecessarily.
