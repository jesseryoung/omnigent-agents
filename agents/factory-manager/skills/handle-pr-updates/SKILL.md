---
name: handle-pr-updates
description: Route human PR review updates to their factory-worker sessions and dispatch conflict resolution and merge when a human labels a PR ready-for-factory.
---

# Handle PR updates

## Watch

- Track PRs reported by assignments or linked to managed repository issues, even when their workers are idle or awaiting human input.
- Use authenticated GitHub tools or `gh` to read PR state, head/base revisions, labels, submitted human reviews, review comments/threads, and checks; paginate all relevant results.
- Read inline feedback as well as review summaries; detect new reviews, edited comments, and thread replies using IDs and update checkpoints.
- Ignore pending or dismissed reviews, bot-generated reports, and unchanged feedback already dispatched; an approval without actionable feedback needs no fix task.
- Map each PR to its recorded factory-worker session. Recover missing mappings from issue/PR links and sessions in the selected Omnigent project; never guess from a title alone.
- If the responsible session cannot be recovered, preserve the PR and report the missing mapping for human attention rather than creating a competing implementation.

## Confirm readiness

- When a worker reports a PR ready, read its state with `gh` before notifying the human.
- Notify the human only when the PR is open and not draft, its checks are green, it has no conflicts with its base, and the worker reported a passing independent review.
- If any condition fails, send the specific failure back to the worker and keep the PR in `running`; do not ask the human.
- Notify once per head revision; do not re-notify when the head is unchanged.

## Route reviews

- Send actionable human feedback to the same worker with `sys_session_send` by its session ID, including PR URL, head SHA, review/comment IDs, exact feedback, and thread links.
- Ask the worker to address the feedback on the existing branch, validate, obtain relevant independent review, and report the resulting revision and responses.
- Do not require a new issue label to address feedback on an already-managed PR; a submitted review does not authorize merging.
- Record follow-up intent before sending and delivery afterward; queued input is not completed remediation. Reconcile uncertain delivery before retrying.
- Queue follow-ups within the same concurrency limit as implementation; route updates to active sessions without starting competing writers.

## Route merges

- Treat the exact human-applied `ready-for-factory` label on an open PR as authorization for its worker to resolve conflicts and merge under repository rules.
- Check the PR label itself; never inherit merge authorization from a linked issue or apply the label yourself.
- Re-read latest reviews, head/base revisions, checks, and labels before dispatch; route outstanding actionable feedback before merge.
- Send the existing worker a merge task with PR URL, current head SHA, outstanding feedback, and instructions to load `pr-follow-up`.
- Preserve the readiness label as human-controlled; do not require reapplication merely because authorized review fixes or conflict resolution produce a new revision.
- Record the merge request and target revision; avoid duplicate sends while the worker is already addressing it, and reconcile changed heads before retrying.
- Verify the reported merge through GitHub before marking complete or unblocking dependent issues. A queued merge or auto-merge request is not a completed merge.
- Keep watching labeled PRs blocked by checks or required reviews; escalate missing access or consequential conflict decisions and continue independent work.
