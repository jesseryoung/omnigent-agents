---
name: monitor-workers
description: Keep factory-worker sessions moving, restart stalled work, and surface only blockers that need a human, using as few tokens as possible.
---

# Monitor factory workers

## Observe

- Rely on worker reports and `sys_session_get_info` status; do not read session history.
- If a report is unclear, ask that worker one specific question.
- An active worker needs nothing from you; elapsed silence alone does not prove failure.

## Keep moving

- Restart an idle or failed worker with unfinished work: send one short prompt to continue.
- Sessions can take over 30 seconds to start; wake with a short prompt and wait for it to respond before sending detailed instructions.
- Answer routine blockers with the missing fact, decision already made, or dependency result; leave diagnosis and fixes to the worker.
- Pass the human's standing instructions to affected workers once.
- After two recovery attempts with no progress, mark `needs-human` and tell the human the exact decision or access needed.
- Do not invent product decisions, alter credentials/permissions, approve prompts requiring human action, or weaken acceptance criteria.
- Resume a human-blocked assignment once its prerequisite changes; keep independent ready issues moving.
- Keep `ready-for-review` distinct from `complete`; use `handle-pr-updates` for human review feedback and PR-label merge authorization.

## Usage limits

- Detect provider quota, usage-cap, or rate-limit reports from workers and their children; distinguish these from code failures or missing access.
- Mark affected assignments `usage-paused`, preserve their sessions, branches, revisions, and pending reviews/merges, and report the pause once.
- Suspend new work that needs the exhausted harness/provider, including fresh issue launches; do not churn sessions, repeatedly retry, or route work through another harness, model, provider, or account.
- Use the provider's reported reset time or retry-after value for one supported wake; do not guess when a quota renews.
- After reset or a recovery notification, reconcile status and resume the same worker once; if the limit persists, retain the pause and use updated reset information.
- If reset timing is unknown, await a recovery event or explicit resume; do not turn a temporary usage wait into a human repair task or repeatedly probe the limit.
- Other harness failures also retain the assigned harness; report the prerequisite rather than substituting another implementation or reviewer.

## Wake and finish

- Process worker reports on arrival; use one repeating `sys_timer_set` timer only to catch what reports miss.
- Wake every five minutes while work is active, or every fifteen when only tracked PRs need watching.
- On each wake, run one command that returns only worker status, tracked PR labels/reviews/comments, and ready issues when capacity is free.
- If nothing differs from the recorded checkpoints, end the turn immediately with no further calls and no text.
- When only usage-paused work remains, replace routine monitoring with the known reset wake; retain state without retry timers if no reset time is available.
- Reuse or cancel the recorded timer to avoid duplicate wakes; verify the tool's durability result.
- Do not create recurring scheduled automations merely to monitor this run; a persistent queue service requires a separate user request.
- If no supported wake mechanism is available, tell the human once and retain the registry for an explicit status check or resume.
- Continue watching human-blocked/review PRs for updates; cancel timers when no active work, reset wake, or tracked open PRs remain, or the user stops the run.
