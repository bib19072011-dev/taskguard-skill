# TASKGUARD Issue Triage Routine

This routine gives the project a repeatable, lightweight way to handle reports without promising support that a solo maintainer may not be able to provide.

## Review cadence

- Review open issues at least once a week when possible.
- Aim to acknowledge a new, actionable issue within 7 calendar days. This is a target, not a service-level guarantee.
- If a report needs more information, ask for the smallest missing detail and keep the issue open.
- If there is no time to investigate, say so rather than leaving an implied promise.
- Do not close a report solely because it is old or difficult to reproduce.

## Triage sequence

1. Check for secrets or private data. Ask the reporter to remove exposed credentials and rotate them if needed. Security vulnerabilities must follow SECURITY.md, not a public issue thread.
2. Check whether the report includes the TASKGUARD commit/version, platform, agent/model version, original request, observed result, and reproducible evidence.
3. Search for duplicates. Link a duplicate to the existing issue and close it with a clear explanation.
4. Classify the report:
   - Confirmed defect: reproducible behavior contradicts a documented requirement.
   - Compatibility issue: behavior depends on a platform or version.
   - Documentation issue: instructions are missing or misleading.
   - Feature request: proposed behavior not currently promised by the project.
   - Needs information: evidence is not yet sufficient.
5. Keep feature requests separate from defects. Evaluate them against TASKGUARD's purpose and scope boundary.
6. Record the next step: reproduce, request details, accept for work, defer, or close with a reason.

## Suggested labels

Use the repository's existing labels where available. Suggested categories are `bug`, `documentation`, `compatibility`, `needs-reproduction`, `needs-info`, `enhancement`, and `good-first-issue`. Do not claim these labels exist until they have been created in GitHub.

## Response template

> Thanks for the report. I have classified this as **[category]**.  
> Current status: **[reproduced / needs information / not yet reproduced]**.  
> Next step: **[specific action or missing evidence]**.  
> This is not a confirmed defect until the behavior can be reproduced or otherwise supported by evidence.

## Ownership and transparency

The repository owner is the initial triage owner until another maintainer is explicitly added. The weekly cadence and 7-day acknowledgement target are goals, not guarantees. Update this file if maintainers, available time, or project expectations change.
