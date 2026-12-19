---
name: dispatch-workers
description: Launch one factory-worker child session per ready issue with duplicate protection, a complexity-based model, and a self-contained assignment.
---

# Dispatch factory workers

## Resolve

- Discover the current Omnigent session, agent, and creation tool contracts before dispatch.
- Resolve the separately installed `factory-worker` through paginated `sys_agent_list`; use its returned `agent_id`.
- Do not infer missing registration from a first page or a runner-local CLI list; a CLI fallback must target the same server.
- If the worker is genuinely unavailable, report the dependency; never upload a copy or substitute another agent.
- Read the manager's own `sys_session_get_info` for `configured_harnesses`; Codex, Claude native, and Codex native must be ready.
- Do not dispatch work that needs a usage-paused provider until its limit resets.
- Resolve the repository checkout and a safe base revision from the launch workspace.

## Rate and choose models

- Rate each issue `trivial`, `typical`, or `complex` from scope, risk, ambiguity, and cross-cutting impact.
- Call `sys_list_models` once per run; choose the worker coordinator's `model` from the Codex list and its `reasoning_effort` from the rating.
- Leave the choice of coding and review models to the worker; pass it your rating and reason.

## Launch

- Reserve the canonical issue URL in the registry before creation; reconcile existing sessions and PRs.
- Title each worker `#<issue number> <short issue title>`, unique per issue and stable for follow-ups, so the session names the work rather than the agent.
- Confirm the issue still has `ready-for-factory` before creating the session; never apply the label.
- Call `sys_session_create` with the registered `agent_id`, title, `model`, `reasoning_effort`, and the self-contained first message.
- Omit `placement` so the worker is a child of this session; do not set `project_id`, `host`, or `managed`.
- Tell the worker to create its own unique git worktree and branch from the base revision, outside the shared checkout.
- Include in the message:
  - Issue and repository URLs, relevant project rules, acceptance scope, dependencies, known findings, and base revision.
  - For a stacked issue, the dependency's PR URL and branch as the base, and that its PR opens against that branch.
  - Any protected files the issue must change under project rules, with the instruction to do everything else first and ask for approval only when reaching them.
  - The complexity rating and reason.
  - This manager's session ID and the assignment ID.
  - That other issues may run in parallel, and that resolving merge conflicts with their PRs is the worker's job under its instructions.
  - The completion checklist and report contract from the worker's instructions.
- Authorize one report when the PR is ready for review, when blocked, or when merged or finished.
- Tell the worker to retain its PR and session mapping and to load `pr-follow-up` for human review follow-ups.
- Request one-issue implementation, a PR or deliverable under project rules, and a concise final report; do not authorize unrelated backlog work.
- Launch independent ready assignments concurrently within capacity; save each returned session ID promptly.

## Recover

- Accepted input is not implementation success; keep launch failures and verify whether a session exists before retrying.
- After an uncertain creation, inspect `sys_session_list` for this session's children with the recorded title before launching again.
- Release a failed reservation only after reconciliation; keep its cause visible and do not retry a missing harness or permission until it changes.
- Send follow-ups and restarts to the same worker with `sys_session_send` by session ID; cancel and confirm overlapping writers have stopped before replacing a worker.
