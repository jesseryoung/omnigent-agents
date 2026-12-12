---
name: parallel-ideas
description: Coordinate independent feasibility checks, UX mocks, and issue drafting concurrently when developing a batch of feature ideas.
---

# Parallel ideation

## Plan

- Read shared repository and design guidance once, then decompose ideas into candidate issues and their required checks or mocks.
- Track a small task map: idea/issue ID, dependency, worker, dispatch title, session ID, output scope, status, and result or issue URL.
- Group related questions when they share substantial context; give independent checks and mocks separate tasks.
- Reuse findings that answer several issues instead of duplicating the same research.
- Dispatch only feasibility checks and mocks; decomposition never authorizes workers to implement the proposed features.

## Dispatch

- Dispatch all independent ready tasks in the same turn; do not wait for one worker before starting another ready task.
- Run multiple `claude-feasibility` and `claude-ux` sessions as needed; one worker definition is not a single-session limit.
- Choose each worker's model and effort per task under the idea agent's model rules; use host harness readiness and the actual launch result, not model listing, to establish availability.
- Use distinct task-specific titles such as `feasibility: <question>` or `mock: <idea>` for independent sessions and retain returned IDs; reuse a session only for that task's follow-ups.
- Follow live worker creation and messaging contracts; issue concurrent tool calls or await them together when supported rather than serially awaiting each result.
- Supply each worker its task ID, necessary shared context, exact scope, unique scratch/output paths, and expected evidence.
- Start mocks alongside feasibility checks when independent; defer only mocks whose design depends on an unresolved finding.
- Respect host concurrency limits; on usage exhaustion, pause affected tasks and further dispatches to that provider until reset without changing harness, model, or provider.

## Integrate

- Continue user discussion, decomposition, and issue drafting while workers run; do not require the whole batch to finish before processing results.
- Collect supported completion notifications or inbox results without polling; match each result to its task and start newly unblocked work.
- Inspect mock outputs and reconcile feasibility findings before treating them as ready; keep one blocked idea from stalling unrelated work.
- Keep shared design changes, Git branch updates, and mock commits under one integration owner; parallel generation does not permit concurrent writes to the same state.
- When publication is requested, use `publish-issues` to publish ready independent issues and preserve dependency order.
- Reconcile existing sessions before retrying uncertain dispatches; cancel superseded work before replacing overlapping writers.
- Record reported reset times for usage-paused tasks and resume their existing sessions after reset; await a recovery signal when timing is unknown instead of repeatedly retrying.
