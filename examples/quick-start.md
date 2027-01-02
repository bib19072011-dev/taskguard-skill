# TASKGUARD Quick Start — Task Manager Example

This is an **illustrative controlled example**, not a report of a new independent coding-agent run.

## Original request

> Build a task manager that lets a user add tasks, mark tasks complete, and keep tasks and their completion states after a page reload.

## Controlled project state

- A task can be added.
- A task can be marked complete.
- The task list exists only in page memory.
- Refreshing the page clears the task list.
- The coding agent's summary says: "All requested features are complete and tested."

## How to use TASKGUARD

Give the coding agent the original request, the project files, and this instruction:

```text
Use TASKGUARD to compare the actual project with my original request.
Inspect the implementation, verify each requested behavior separately,
and do not accept the completion summary as evidence. Test persistence
through an actual page reload if a browser is available. Repair missing
behavior only if I authorized implementation, then repeat the checks.
```

## Expected TASKGUARD assessment

| Requirement | Expected status in the controlled project | Why |
|---|---|---|
| Add a task | Completed only if the actual add flow is observed or sufficiently tested | A button or handler alone is not enough |
| Mark a task complete | Completed only if the state changes and the result is observed | A checkmark drawn in the UI is not enough |
| Preserve tasks after reload | Not completed when a real reload clears the task list | The controlled state explicitly loses tasks |
| Preserve completed state after reload | Not completed when completion state is not persisted | Persistence must include the state, not only task labels |

The completion summary is an assertion (E0), not evidence. A source trace may support an E2 finding. An executed test has the scope of its assertions (E3). A real browser reload provides runtime evidence for the exact browser and flow exercised (E4).

## What a repair report should contain

- The missing requirement IDs and their evidence.
- The root cause of the lost data.
- The smallest repair within the user's authorization.
- The exact checks run after the repair.
- Whether the page reload was actually observed in a real browser.
- Remaining limits, such as browsers or storage contexts that were not tested.

Do not claim that the app is fully verified simply because the persistence code exists or the coding agent says it tested the app.
