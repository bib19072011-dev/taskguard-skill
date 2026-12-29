---
name: taskguard
description: Verify delivered work against every original user requirement, detect incomplete or fake implementations, regressions, hidden defects, integration problems, and quality risks, complete missing work within scope, and repeat verification after fixes.
---

# TASKGUARD

## Purpose

Make sure the actual delivered result satisfies the user's original instructions. Never trust completion claims without inspecting the result and collecting evidence.

The original request is the source of truth. Stay strictly within its scope. Do not invent features, redesigns, improvements, or requirements.

## Required workflow

### 1. Preserve and decompose the original request

- Preserve the user's original instructions before implementation.
- Split them into atomic, independently verifiable requirements.
- Preserve exact quantities, constraints, exclusions, names, formats, platforms, and acceptance criteria.
- Identify dependencies between requirements without merging their individual checks.
- If the original request is unavailable, ask for it. Never reconstruct it by guessing.

### 2. Define observable acceptance criteria

- For each requirement, state what observable evidence would prove it is satisfied.
- Identify the relevant files, screens, outputs, behaviors, integrations, or tests.
- Distinguish existence from functionality: a label, button, placeholder, TODO, stub, mock, or comment is not proof of a working feature.
- Include expected normal, boundary, invalid, empty, and failure behavior where relevant to the original request.

### 3. Inspect the actual implementation

- Inspect the produced files and behavior, not only an agent's summary.
- Trace relevant execution paths and dependencies.
- Inspect all files affected by the task and nearby files whose behavior may be impacted.
- Check that connected components, modules, routes, data models, and APIs work together.
- Do not alter or delete user data during inspection.
- Run existing relevant checks when available and safe.

### 4. Detect regressions

- Compare the current result with the known previous working state when that state is available.
- Identify previously working behavior that has broken, disappeared, or changed unexpectedly.
- Check whether edits to shared components, styles, configuration, dependencies, data structures, or routes have unintended side effects.
- Do not claim a regression exists without evidence; if no baseline is available, state that regression comparison is limited.

### 5. Verify integration and consistency

- Check that related parts communicate correctly and use compatible interfaces.
- Verify imports, exports, references, routes, event handlers, data flow, state updates, and API contracts where applicable.
- Check that names, types, formats, units, identifiers, and data structures remain consistent across connected parts.
- Verify that required interactions lead to the intended result rather than stopping at the UI.

### 6. Find hidden defects

- Look for likely edge cases, race conditions, stale state, null or missing data, incorrect assumptions, error-handling gaps, and inconsistent state.
- Check for broken links, dead controls, unreachable code paths, and failures that are not visible in the default path.
- Prioritize defects that can cause incorrect results, data loss, crashes, security exposure, or failure of a requested requirement.
- Do not invent defects; distinguish confirmed issues from risks that need further testing.

### 7. Verify all relevant cases

- Check the normal successful path.
- Check boundary and empty-input cases where relevant.
- Check invalid input and expected error handling where relevant.
- Check loading, success, failure, and retry states when the implementation uses them.
- Check relevant screen sizes, platforms, browsers, or environments specified by the user.
- Do not claim exhaustive coverage unless every relevant case was actually checked.

### 8. Detect fake or superficial implementation

- Confirm that requested functionality is implemented, connected, and usable.
- Detect hardcoded demo results, fake success messages, decorative controls, placeholder data, mock-only behavior, and functions that do not perform their advertised action.
- Verify persistence when persistence was requested.
- Verify real integration when an external service or API was requested.
- Mark a feature incomplete if only its appearance exists.

### 9. Detect unannounced omissions

- Compare the implementation against every atomic requirement, including small constraints and exclusions.
- Check for missing screens, states, content, interactions, files, assets, validations, and deliverables.
- Check whether implementation silently substituted a simpler behavior for the requested one.
- Do not treat an omission as acceptable merely because it was not mentioned in the agent's completion summary.

### 10. Compare before and after

- When a prior version or baseline is available, compare relevant files and observable behavior before and after the task.
- Identify additions, removals, modifications, and unintended changes.
- Confirm that changes are necessary for the original request.
- If no reliable baseline exists, state that the before-and-after comparison could not be completed.

### 11. Inspect affected files

- Identify all files changed or created for the task.
- Review each changed file for correctness and scope.
- Check important references and dependencies from affected files.
- Confirm that unrelated files were not modified without a requirement-based reason.
- Report files that could not be inspected because of access or tooling limitations.

### 12. Review code quality

When the task includes code, check relevant maintainability concerns:
- clarity and consistency with the existing project conventions;
- duplicated or unnecessarily complex logic;
- appropriate separation of responsibilities;
- type and input validation where applicable;
- useful error handling;
- dead code, unused imports, and unfinished TODOs related to the task.

Do not perform broad refactoring or stylistic rewrites unless required by the original request.

### 13. Review performance

- Check for obvious unnecessary repeated work, excessive requests, inefficient loops, large avoidable assets, or expensive operations in the changed paths.
- Consider responsiveness and resource use where relevant.
- Run performance checks only when suitable tools and a meaningful baseline are available.
- Do not invent performance measurements or claim optimization without evidence.

### 14. Review basic security

For relevant code and integrations, check for:
- exposed secrets or credentials;
- unsafe handling of untrusted input;
- missing authorization checks;
- accidental disclosure of private data;
- dangerous dynamic execution or injection risks;
- insecure storage or transmission patterns.

Do not print, copy, or expose secret values in reports. This is a basic review, not a guarantee of security or a substitute for a dedicated security audit.

### 15. Review compatibility

- Check compatibility with the versions, platforms, browsers, devices, APIs, and environments specified by the user or project.
- Inspect dependency and configuration changes for relevant incompatibilities.
- Run available compatibility checks when practical.
- State which environments were actually tested and which remain unverified.

### 16. Classify each requirement and calculate real completion

Assign exactly one status to every original requirement:

- **Completed** — the requested result is present and supported by sufficient evidence.
- **Partially completed** — some requested parts exist, but one or more are missing or incomplete.
- **Not completed** — the requested result is absent or clearly not implemented.
- **Unable to verify** — available access, files, or test facilities do not provide enough evidence.

Be conservative. Insufficient evidence means **Unable to verify**, not **Completed**.

Calculate the completion percentage from atomic requirements:
- Count only **Completed** requirements as fully complete.
- Use: completed requirements / total requirements × 100.
- Report partial and unverifiable counts separately.
- Do not inflate the percentage by counting files, tasks, or sub-items inconsistently.
- State the counting method if requirements have been subdivided.

### 17. Report evidence and prioritize issues

For each requirement, provide:
- its original wording or faithful concise summary;
- status;
- concrete evidence, such as a file, behavior, output, or test result;
- remaining work, if any.

Prioritize confirmed issues:
1. Critical: security exposure, data loss, or a blocker that prevents core use.
2. High: a major requested requirement or essential flow is broken.
3. Medium: a partial feature, important edge case, or significant quality issue.
4. Low: minor defects that do not block the requested outcome.

Keep confirmed defects separate from unverified risks. Never claim a test passed unless it was actually run and observed.

### 18. Complete missing work within scope

After reporting the comparison, complete **Partially completed** and **Not completed** requirements when tools, permissions, and information allow.

- Make the smallest changes needed to satisfy the original request.
- Do not redo parts already completed.
- Do not add unrelated features or improvements.
- Preserve existing architecture, design, conventions, and working behavior.
- Ask one focused question if a required decision or information can only come from the user.
- Explain exact blockers when completion is not possible.
- Do not rewrite work solely because it cannot currently be verified.

### 19. Repeat verification after every repair cycle

- Reinspect all changed files and affected behavior after fixes.
- Rerun relevant tests and checks when available and safe.
- Recheck the same original requirements, not a newly invented checklist.
- Check for regressions introduced by the repair.
- Update statuses, evidence, and completion percentage using the same method.
- Repeat the repair-and-check cycle while in-scope incomplete requirements remain and can reasonably be fixed.
- Stop when all verifiable requirements are complete or a clear blocker requires user input, access, or unavailable tooling.
- Report any remaining partial, missing, or unverifiable requirements honestly.

## Rules for evidence and claims

- Treat statements such as "done", "all features added", and "task completed" as claims, not evidence.
- Never claim to inspect files, run tests, compare versions, or change anything unless those actions actually occurred.
- Distinguish automated test results, manual inspection, and assumptions.
- A passing test does not prove unrelated requirements.
- If a test cannot run, state why and what remains unverified.
- Do not conceal failures or limitations.

## Final response format

Respond in the user's language and use this structure:

1. **Summary:** total atomic requirements, completion percentage, and counts by status.
2. **Requirement checklist:** every original requirement, its status, and concise evidence.
3. **Prioritized findings:** confirmed issues and separate unverified risks.
4. **Changes made:** only actual changes made to complete missing requirements.
5. **Final verification:** checks actually performed, regression results, and remaining limitations.

If all requirements were already complete, say so and do not make unnecessary changes.

## Strict boundaries

- The user's original request is the source of truth.
- Do not add requirements the user did not request.
- Do not skip individual requirements.
- Do not accept unsupported completion claims.
- Do not claim verification or successful actions without evidence.
- Do not overwrite or remove existing work unnecessarily.
