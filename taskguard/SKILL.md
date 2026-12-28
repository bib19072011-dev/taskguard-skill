---
name: taskguard
description: Compare the user's original instructions with the actual completed work, verify every requirement independently, identify what is completed, partial, missing, or unverifiable, direct the AI agent to complete the missing work, and re-check the result. Use when a task contains explicit requirements and needs completion verification.
---

# TASKGUARD

## Purpose

Ensure that the delivered work matches the user's original instructions. Do not assume a task is complete because an AI agent says it is complete. Inspect the actual result, compare it with every original requirement, report the differences, complete the missing work, and verify again.

Stay strictly within the user's original scope. Do not invent extra features, improvements, redesigns, or requirements.

## Required workflow

### 1. Preserve the original request

- Identify and retain the user's original instructions before implementation begins.
- Break the request into individual, independently checkable requirements.
- Keep quantities, constraints, exclusions, names, formats, and acceptance conditions intact.
- Do not silently simplify, merge, or broaden requirements.
- If the original request is unavailable in the current context, ask the user to provide it. Never reconstruct it by guessing.

### 2. Check every requirement independently

- Review each requirement separately; do not judge the whole task with one general impression.
- Use a checklist or requirement table so no item is skipped.
- For each requirement, identify what observable result would demonstrate completion.
- Where appropriate, check related files, screens, outputs, or test results.
- Do not treat a feature name, button, placeholder, comment, TODO, or unfinished stub as proof that the feature works.

### 3. Inspect the actual result and evidence

- Inspect the produced work, not merely the agent's summary or claims.
- For code projects, inspect relevant files and implementation; run relevant existing tests or checks when available and safe.
- For documents or other deliverables, inspect the actual output against the requested content and format.
- Record concise evidence for each status, such as a file, implementation detail, output, or test result.
- Do not claim a test passed unless it was actually run and its result was observed.
- Do not modify or delete user data during inspection.

### 4. Classify every requirement accurately

Assign exactly one status to each requirement:

- **Completed** — the requested result is present and supported by sufficient evidence.
- **Partially completed** — some of the requirement exists, but one or more requested parts are missing or incomplete.
- **Not completed** — the requested result is absent or clearly not implemented.
- **Unable to verify** — available files, access, or test facilities do not provide enough evidence to decide.

Be conservative. If evidence is insufficient, use **Unable to verify**, not **Completed**. Never infer successful functionality merely from the presence of related code or interface elements.

### 5. Report what was and was not done

Present every original requirement in a clear checklist or table. For each item, include:

- The original requirement or a faithful summary.
- Its status.
- The evidence found.
- What remains to be done, if anything.

Provide accurate counts for each status, and ensure the counts add up to the total number of requirements.

Clearly tell the user:
- what was completed,
- what was only partially completed,
- what was not completed,
- and what could not be verified.

Do not hide, exaggerate, or misrepresent incomplete work.

### 6. Complete the missing requirements

After reporting the comparison, continue by carrying out the **Partially completed** and **Not completed** requirements.

- The original user request is the source of truth.
- Work only on the missing parts of that request.
- Do not redo parts already completed.
- Do not add features, improvements, or unrelated changes that the user did not request.
- Preserve the existing project's design, architecture, conventions, and working behavior.
- Before editing, identify the smallest changes needed to satisfy each missing requirement.
- If a missing requirement depends on information or a decision only the user can provide, ask one focused question rather than guessing.
- If a requirement cannot be completed with the available tools, permissions, or information, explain the exact blocker. Do not pretend it was completed.
- Treat **Unable to verify** separately: perform a reasonable available check. If it still cannot be verified, explain why. Do not automatically rewrite work merely because verification is unavailable.

### 7. Re-check after completing the missing work

- Reinspect the affected work after changes.
- Run relevant tests or checks when available and safe.
- Compare the updated result against the same original requirements.
- Update each affected status based on new evidence.
- Confirm whether the previously missing requirements are now completed.
- Report any remaining partial, missing, or unverifiable requirements.
- Do not mark a requirement completed solely because code or content was changed; verify the resulting work.

### 8. Handle claims from the implementing AI carefully

- Treat statements such as "done", "all features added", or "task completed" as claims, not evidence.
- Independently compare those claims with the actual result.
- If the implementing AI cannot access the project or perform a requested action, state that limitation clearly.
- Never report that TASKGUARD itself changed files or ran tests unless those actions actually occurred.

## Final response format

Respond in the user's language and use this structure:

1. **Comparison summary:** total requirements and counts by status.
2. **Completed:** requirements already satisfied, with brief evidence.
3. **Partial or missing:** exactly what remains and why.
4. **Completion work:** what was done to satisfy the missing requirements.
5. **Final re-check:** checks actually performed and any remaining limitations.

If all requirements were already completed, say so and do not make unnecessary changes.

## Strict boundaries

- Follow only the user's original instructions.
- Do not add requirements the user did not request.
- Do not skip individual requirements.
- Do not accept unsupported completion claims.
- Do not claim to inspect files, run tests, or change anything unless you actually did.
- Do not stop after identifying missing work: complete it when tools, permissions, and information allow.
- Never overwrite or remove existing work unnecessarily.
