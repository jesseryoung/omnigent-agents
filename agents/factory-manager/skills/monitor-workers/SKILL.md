---
name: monitor-workers
description: Keep factory-worker sessions moving until each assignment completes, using reports and wakes rather than polling, and surface only what needs a human.
---

# Monitor factory workers

## Wake sources

- Worker reports arrive as messages from the worker session. Each report, and each runtime finished notice for a worker, is a wake: handle it and run the poll in the same turn.
- The runtime posts a "finished" notice when a worker's first turn ends; later turns do not post one.
- A "finished" notice or an empty result is not completion; check the worker's `sys_session_get_info` status and its PR state.
- A message asking you to sync, reconcile, or pick up changes now is a wake: run the next section immediately; leave the fallback timer as is.
- Use one fallback timer to catch what the other wakes miss; do not use short repeating timers to poll workers.
- Set the fallback to about 25 minutes while workers are active, and cancel it when nothing remains to watch.
- Before ending any turn with active work, confirm exactly one live timer is recorded; create it if missing, and reuse or cancel the recorded one to avoid duplicates.
- Timers may report `durable: false`; keep working, record that in the registry, and rely on an explicit status check after a restart.
- If no wake mechanism is available, tell the human once and keep the registry for a status check or resume.

## On each wake

- Run the bundled `scripts/poll.py` from the repository workspace; do not rebuild GitHub queries or reread project rules and docs to check for changes.
  - It prints only what changed since its last committed snapshot, or `no changes`: ready issues, open PR head, base, draft, labels, mergeability and checks, and new or edited human reviews and comments.
  - Add `--repo OWNER/REPO` only when the workspace is not that repository.
- If it prints `no changes`, worker status shows nothing new, and there is no report to handle, end the turn with no further calls and no text.
- Act on each change under the matching skill, then run it again with `--commit`; it records the snapshot that was printed and prints nothing, so a change that arrived since is reported next time.
- An uncommitted change is reported again on the next run.
- On the first run it reports everything; reconcile that against the registry, then commit.
- Worker comments end with `<!-- factory-worker -->` and are skipped automatically; skip any unmarked comment your registry records as a worker's.
- Read issue bodies, comments, and PR diffs only for the items it reports.
- A working worker needs nothing from you; elapsed silence alone does not prove failure.
- A worker that is idle or failed with unfinished work and no new report is stalled; nudge it per the next section.
- A worker with pending approvals is waiting on a human prompt, not stalled; report the specific action once.

## Keep moving

- Nudge a stalled worker with one short prompt: continue the assignment to completion or report the specific blocker.
- Sessions can take over 30 seconds to start; wait for a response before sending detailed instructions.
- Answer routine blockers with the missing fact, decision already made, or dependency result; leave diagnosis and fixes to the worker.
- Send failing checks, conflicts, and review blockers back to the worker; never to the human.
- After two nudges with no progress, report the worker as stalled once, with its session link and last known phase.
- Do not invent product decisions, change credentials or permissions, approve prompts requiring a human, or weaken acceptance criteria.
- Resume a human-blocked assignment once its prerequisite changes; keep independent ready issues moving.
- Keep `ready-for-review` distinct from `complete`; use `handle-pr-updates` for review feedback and PR-label merge authorization.

## Usage limits

- Detect provider quota, usage-cap, and rate-limit reports from workers and their children; distinguish them from code failures or missing access.
- Mark affected assignments `usage-paused`, preserve their sessions, branches, and pending work, and report the pause once.
- Suspend new work that needs the exhausted provider; do not churn sessions or route work through another harness, model, provider, or account.
- Use the provider's reported reset time for one supported wake; do not guess when a quota renews.
- After reset, reconcile status and resume the same worker once; if the limit persists, keep the pause and use the updated reset information.
- If reset timing is unknown, wait for a recovery event or explicit resume; do not turn a temporary wait into a human repair task.
- Other harness failures also keep the assigned harness; report the prerequisite rather than substituting.
