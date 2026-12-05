---
name: dispatch-workers
description: Launch one isolated factory-worker session per ready issue in the human-selected Omnigent project with duplicate protection and a self-contained assignment.
---

# Dispatch factory workers

## Resolve

- Discover current Omnigent session, agent, project, host, and creation tool contracts before dispatch.
- Resolve the separately installed `factory-worker` through paginated agent discovery on the connected Omnigent server; use its returned agent ID.
- Do not infer missing registration from a runner-local CLI list or a first discovery page; a CLI fallback must target the same server explicitly.
- If the worker is genuinely unavailable, report the dependency rather than uploading a copy or substituting another agent.
- Resolve the human-provided existing Omnigent project to its ID using paginated discovery; do not create a new project on a spelling mismatch.
- Check that the chosen host supports the worker's Codex coordinator, Claude implementation, and Codex review harnesses.
- Do not dispatch work requiring a usage-paused harness/provider until its limit resets; never change the assigned harness or model to make a launch succeed.
- Resolve an explicit repository workspace and safe base revision for each issue; project filing alone does not configure placement or clone a repository.

## Launch

- Reserve the canonical issue URL in the shared registry before creation; record a unique issue-based title and reconcile existing sessions and PRs.
- Confirm the issue still has `ready-for-factory` before creating a worker session; never apply the label to make it eligible.
- Use `sys_session_create` with the registered worker `agent_id`, explicit destination `project_id`, title, and self-contained initial message under its live contract.
- Prefer independent connected-host placement with an explicit host/workspace and unique Git worktree/branch; use managed placement only with verified provider and repository configuration.
- Do not use shared-directory placement for parallel writers; verify actual returned project, agent, workspace, and runner launch state after creation.
- Include issue/repository URLs, relevant project rules, acceptance scope, dependencies, known findings, base revision, ownership, and expected validation/review.
- Include manager session ID and assignment ID; explicitly authorize worker progress/blocker reports and follow-up messages with the manager.
- Tell the worker to retain its PR/session mapping for human review follow-ups and to load `pr-follow-up` when those arrive.
- Request one-issue implementation, a PR or deliverable under project rules, and a concise final report; do not authorize unrelated backlog work or broader lifecycle actions.
- Launch independent ready assignments concurrently within the configured capacity; save each returned session ID promptly.

## Recover

- Accepted input is not implementation success; retain launch failures and verify whether a session exists before retrying.
- After uncertain creation, inspect paginated sessions in the selected project and creation-origin metadata for the recorded issue/title before launching again.
- Release a failed reservation only after reconciliation; keep its cause visible and avoid retrying a missing harness or permission until it changes.
- Reuse the same worker session for fixes and resumption; cancel and confirm overlapping writers have stopped before replacing them.
