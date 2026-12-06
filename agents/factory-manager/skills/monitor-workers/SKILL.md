---
name: monitor-workers
description: Monitor factory-worker sessions, resolve routine coordination blockers, and preserve issues requiring human decisions or access without stalling independent work.
---

# Monitor factory workers

## Observe

- Use worker reports and lightweight session metadata first; read a short history tail only when new activity needs clarification or a decision.
- Process worker progress messages and completion events when available; independent sessions do not automatically forward replies.
- Use `sys_session_message` for independent workers and the live child messaging operation for direct children; the manager task authorizes coordination messages.
- Inspect a worker's reported implementation/review children when necessary through supported discovery/history, without taking over their edits.
- Distinguish active work, idle completion, launch failure, missing approval, dependency waiting, and a specific blocker; elapsed silence alone does not prove failure.

## Assist

- Resolve routine issues through a focused message to the same worker: verified documentation, clarified existing requirements, corrected workspace context, available dependency results, or coordination with another owned assignment.
- Ask the worker to diagnose and fix code or CI within its existing scope; the manager does not become the implementer or replace independent review.
- Check evidence before accepting a claim; confirm final review and validation against the delivered revision.
- Do not invent product decisions, alter credentials/permissions, approve prompts requiring human action, or weaken acceptance criteria to unblock work.
- For non-usage blockers, after a focused recovery attempt with no new evidence, mark `needs-human` and record cause, attempts, preserved session/work, and the exact decision or access needed.
- Keep `ready-for-review` distinct from `complete`; use `handle-pr-updates` for human review feedback and PR-label merge authorization.
- Resume a human-blocked assignment only after its prerequisite changes; keep independent ready issues moving.

## Usage limits

- Detect provider quota, usage-cap, or rate-limit reports from workers and their children; distinguish these from code failures or missing access.
- Mark affected assignments `usage-paused`, preserve their sessions, branches, revisions, and pending reviews/merges, and report the pause once.
- Suspend new work that needs the exhausted harness/provider, including fresh issue launches; do not churn sessions, repeatedly retry, or route work through another harness, model, provider, or account.
- Use the provider's reported reset time or retry-after value for one supported wake; do not guess when a quota renews.
- After reset or a recovery notification, reconcile status and resume the same worker once; if the limit persists, retain the pause and use updated reset information.
- If reset timing is unknown, await a recovery event or explicit resume; do not turn a temporary usage wait into a human repair task or repeatedly probe the limit.
- Other harness failures also retain the assigned harness; report the prerequisite rather than substituting another implementation or reviewer.

## Wake and finish

- Process worker reports on arrival. When silent polling is supported, use one recorded `sys_timer_set` wake after five minutes during active work or fifteen minutes when only tracked PRs need watching.
- On timer wakes, check active worker metadata and tracked PRs. Refresh the issue queue when capacity is available and reconcile it before launching work.
- Batch lightweight checks and use recorded checkpoints; fetch detailed PR feedback or worker history only when something relevant has changed or needs verification.
- Keep automatic monitoring turns silent, including timer wakes and worker reports. Record milestones, PRs, and blockers in the registry and summarize only on explicit human request.
- End automatic turns without user-facing commentary or final text. If the harness cannot end a timer turn silently, stop rearming routine timers and reconcile on worker reports or a human request.
- When only usage-paused work remains, replace routine monitoring with the known reset wake; retain state without retry timers if no reset time is available.
- Reuse or cancel the recorded timer to avoid duplicate wakes; verify the tool's durability result and explain any runner-lifetime limitation.
- Do not create recurring scheduled automations merely to monitor this run; a persistent queue service requires a separate user request.
- If no supported wake mechanism is available, report the monitoring limitation and retain the registry for an explicit status check or resume.
- Continue watching human-blocked/review PRs for updates; cancel timers when no active work, reset wake, or tracked open PRs remain, or the user stops the run.
