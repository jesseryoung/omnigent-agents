# Agent roles and usage

| Agent | Harness | Dependencies |
| --- | --- | --- |
| `idea` | `codex` | Bundled `claude-feasibility` and `claude-ux`, both `claude-native` |
| `factory-manager` | `codex` | Separately installed `factory-worker`; Omnigent session/project tools and GitHub repository access |
| `factory-worker` | `codex` | Bundled `claude-implementer` on `claude-native` and `codex-reviewer` on `codex-native` |

## Explore ideas

- Start `idea` in the target repository: “Help me explore these features and show mobile UX mocks.”
- Codex discusses product choices, delegates independent feasibility checks and mocks concurrently, and writes issues when asked.
- Use the [default feature template](idea/skills/default-issues/SKILL.md) only when repository instructions are missing.
- Use [parallel ideation](idea/skills/parallel-ideas/SKILL.md) for batches and [publication](idea/skills/publish-issues/SKILL.md) when requested.
- Follow [default mock storage](idea/skills/default-ux-mocks/SKILL.md) only without repository guidance: mock files at the root of a standalone `ux-mockups` branch, with commit-pinned image and file links.
- Resolve known feasibility questions during ideation; the handoff is implementation-ready feature issues, not investigation tasks.
- The idea agent does not implement changes, including workflow/configuration changes, create implementation branches/PRs, or run application setup and validation; it reads product files and writes only ideation deliverables or mocks.
- Publishing issues does not start the factory manager.
- The idea agent leaves `ready-for-factory` off new issues; the human adds it after reviewing them.

## Manage the queue

- Start `factory-manager` in the target repository: “Work through this project.”
- The manager resolves the GitHub repository from its launch workspace and reads repository issues directly; no GitHub Projects board is required.
- It dispatches only open, unblocked, unclaimed issues with the exact `ready-for-factory` label, rechecking labels before launch. The label is human-controlled; the manager never adds or removes it, and workers never add it.
- Each worker is a child session of the manager on its host and workspace, launched by the registered `factory-worker` agent ID. Children are not filed in an Omnigent project; they appear nested under the manager.
- Sessions are named for their work, not their agent: workers are titled `#<issue> <short issue title>`, and their children `#<issue> implement: …` or `#<issue> review: …`.
- Issues run in parallel unless an issue states a dependency; overlap is never inferred from files, components, or schema.
- A dependent starts once its dependency's PR is open, stacked on that PR's branch. While the dependency PR gains commits, the manager tells each dependent's worker to integrate them. When it merges, the manager tells the worker to repoint the PR to the default branch with only its own changes, and no stacked PR merges before it is repointed.
- A protected file that needs human approval never delays an issue: the worker starts, does the rest, and asks when it reaches the file. A pending approval does not block Complete when the acceptance criteria are met without it.
- Workers resolve merge conflicts with other PRs. A resolution that changes behavior is recorded in a PR comment, and the worker removes the PR's label until the human re-applies it to approve the merge.
- Each worker creates its own git worktree and branch; default concurrency is two active workers unless you specify another limit.
- The manager rates each issue `trivial`, `typical`, or `complex` and chooses the worker coordinator's model and effort from that rating.
- The manager resolves the registered `factory-worker` by agent ID; it does not package, copy, or re-upload that worker.
- It orchestrates from worker reports, session status, and PR state without reading transcripts or re-verifying work, and nudges stalled workers.
- It asks you to act only for access or credentials, decisions that change acceptance criteria, a PR that meets the ready checklist, or a worker still stalled after two nudges.
- Failing checks, conflicts, and routine blockers go back to the worker, not to you.
- Human PR reviews are routed to the responsible worker. A human-applied `ready-for-factory` PR label authorizes conflict resolution, validation, and merge; the issue label alone does not.
- Control state lives in `.factory-manager/registry.json` in the launch workspace. Keep one active manager per queue.
- Detailed workflows load on demand: [read-issues](factory-manager/skills/read-issues/SKILL.md), [dispatch-workers](factory-manager/skills/dispatch-workers/SKILL.md), [monitor-workers](factory-manager/skills/monitor-workers/SKILL.md), and [handle-pr-updates](factory-manager/skills/handle-pr-updates/SKILL.md).

## Models

- No agent pins a model or reasoning effort; harnesses are pinned. Models are chosen per task from the task's complexity.
- Coding uses a Claude model, Sonnet 5.5 at medium effort by default; review uses a Codex model. Effort rises for complex or high-risk work and falls for trivial work.
- Agents read `sys_list_models` and use IDs verbatim, matching by name whatever the prefix; servers differ in prefixes such as `system.ai.` or `ai_devtools_prod.default.`.
- For trivial and typical work the newest or largest listed model is avoided.
- If a model an agent chose is denied at launch, it retries once with the next-best listed model of the same family and says so in its report.
- Agents never cross harness, provider, family, or account to bypass a failure; quota or rate limits with a reset time pause instead.

## Monitoring lifetime

- A child's completion notice arrives only for the worker's first turn and is not completion. The worker's explicit report is how the manager learns of completion.
- Workers send one `sys_session_message` report when the PR is ready, when blocked, or when finished, as the last step of their work.
- Checking GitHub for changes uses the bundled [poll.py](factory-manager/skills/monitor-workers/scripts/poll.py), which reports only what changed since the manager last committed a snapshot (`.factory-manager/poll-state.json`), so each wake does not rebuild queries or reread project docs. It runs on every wake: the fallback timer, a "sync now" message, and each worker report. Workers end every GitHub comment with `<!-- factory-worker -->`, which the poll skips because workers post under the same account as the human.
- To make a manager act on a GitHub change immediately, use the repository [factory-sync](../.agents/skills/factory-sync/SKILL.md) skill, which previews the changes and messages the manager.
- The manager also wakes on a single fallback timer of about 25 minutes, checking worker status, pending approvals, and PR state; it ends silently when nothing changed.
- Timers can be non-durable on a server (`durable: false`) and are lost on runner restart; an explicit status check recovers.
- The manager writes only to answer you or when you need to act.
- Idle workers and human-blocked or review PRs remain monitored; the manager cancels its timer when no eligible work, active workers, or tracked open PRs remain, or the user stops it.
- A recurring queue-watching automation requires a separate request; this definition does not create schedules at installation time.

## Usage limits

- Usage exhaustion pauses affected assignments and new dispatches requiring that provider; preserve sessions, branches, reviews, and merge requests.
- Resume the same sessions after the reported reset or recovery signal. Use one reset-aware wake rather than repeated retries; unknown reset timing stays pending until recovery or explicit resume.
- A model denied at launch is not a usage limit: the agent steps down once within its family, as described under Models.
- Never skip independent review of a new revision.
- Automatic recovery depends on available runtime wake support; a coordinator that cannot run cannot schedule its own recovery.

## Implement an issue

- Start `factory-worker` directly with an issue URL, or let the manager create the session.
- The worker retains the previous factory's Claude implementation and independent Codex review loop, validation rules, and recovery tracking.
- It handles one assigned issue, using feasibility findings as a starting point and checking new assumptions during implementation.
- It follows project conventions for PRs, previews, deployment, cleanup, and completion; it does not pick up unrelated backlog items.
- A worker ends its turn only when Complete (ready non-draft PR, validation and CI green, independent review approved for that revision, no conflicts) or Blocked on something only a human can supply.
- Review follows new commits, not requests: the reviewer is used only for a new commit that changes tracked files, and an unchanged head reuses its last verdict. Replies, explanations, and data or fixture actions are not reviewed, and wake prompts go only to newly created sessions.
- Manager-launched workers report once with `sys_session_message` to the recorded manager session as their last step. Direct sessions report to their user.
- Worker implementation state remains in `.factory/registry.json`, separate from manager queue state and uncommitted by default.
- Workers load [pr-follow-up](factory-worker/skills/pr-follow-up/SKILL.md) for review fixes and label-authorized merges, reusing the existing Claude and Codex sessions.

## Runtime prerequisites

- Install all three agents for the complete flow; installing only the manager does not install its separately registered worker dependency.
- Bundled children are declared in `tools.agents` and need no separate registration. The manager uses supported session creation for the installed worker instead.
- The manager enables top-level `spawn: true` for `sys_session_create`; named bundled workers use `tools.agents` without that broader grant.
- Configure provider credentials and all listed harnesses on the execution hosts; models are chosen at run time from what the server lists, so Sonnet 5.5 and a Codex model must be available to the account.
- Use authenticated GitHub tools or `gh` with access to repository issues, PRs, and required workflow operations. GitHub Projects permissions are unnecessary.
- Omnigent must expose agent discovery, child session creation and messaging, `sys_list_models`, and timers for the manager.
- Missing authentication or disabled session messaging is a concrete blocker; do not bypass access controls or switch harnesses or vendors.
- Mock rendering tools, platform skills, and application credentials come from the host or target project, not these bundles.
- Filesystem/network access uses the runner environment without an added inner OS sandbox; role boundaries are instructions rather than filesystem enforcement.

## Validation and installation

Checked on 2026-12-10 against omnigent 0.25.0.dev0 (`isaac omni`) on one Databricks-hosted server.

- **Static checks:** every `config.yaml` has its instructions file, no model or effort pins, and resolvable bundled children; every skill name matches its directory. The `idea` and `factory-worker` bundles were accepted by the server on upload. The `factory-manager` bundle has not been uploaded or launched since these changes. The 0.24.0 parser and validator were not rerun.
- **Runtime, tested with throwaway local-repo assignments (no GitHub):**
  - Launching `factory-worker` as a child by uploaded config and by agent ID, with the unpinned configs.
  - Run-time model selection: the worker listed models, passed prefixed IDs, and scaled effort with the complexity rating.
  - Worker-created worktrees, one commit per issue, passing tests, and independent Codex review of the exact revision.
  - A final report sent to the parent with `sys_session_message`, and a child blocked by a model the server rejected stopping and reporting it.
  - A review model denied with 403 and no budget stepping down once within its family, with the denial recorded.
  - Wake notices reaching an idle parent without polling.
- **Observed behaviour that shapes the design:**
  - The runtime result for a child is its first turn only, often just opening narration, and later turns post no result.
  - Timers returned `durable: false`.
  - Children are not filed in a project.
- **Not tested:** the `factory-manager` agent itself or a Codex-harness manager, GitHub issue and PR flows, labels and merges, `pr-follow-up`, approval-prompt stalls, concurrency beyond two workers, the fallback timer, and the idea agent's runs after the model changes.
- Install all bundles on an explicitly chosen authenticated server:

```sh
./install.sh 'https://your-server.example'
```

- Or install individually; install the worker before running the manager:

```sh
omni agent add ./agents/idea --server 'https://your-server.example'
omni agent add ./agents/factory-worker --server 'https://your-server.example'
omni agent add ./agents/factory-manager --server 'https://your-server.example'
```

## Migration and design references

- `factory-worker` replaces the previous `factory` definition; `factory-manager` adds queue/session coordination above it.
- New names do not remove existing `factory`, `spec-builder`, or `spec-implementer` server registrations or migrate active sessions. Reconcile unfinished work before dispatching replacements.
- Worker state retains `.factory/registry.json`; manager state is new and separate. Older `.spec-implementer/registry.json` state is not automatically migrated.
- Like [Polly](https://github.com/omnigent-ai/omnigent/tree/main/examples/polly), the worker delegates coding and obtains cross-vendor review. It retains a narrower roster and project-defined lifecycle rules rather than copying Polly's vendor roster, guardrails, permission bypasses, or fixed PR process.
- The manager adds durable per-issue sessions and queue oversight using separately registered workers; it does not replace the worker's review loop.
- Unlike [Debby](https://github.com/omnigent-ai/omnigent/tree/main/examples/debby), the idea agent brainstorms directly with Codex and delegates specific feasibility or UX tasks rather than debating every question.
- Configuration and APIs were checked against current [Agent Image Spec](https://github.com/omnigent-ai/omnigent/blob/main/omnigent/spec/AGENTSPEC.md), [Custom Agents](https://omnigent.ai/docs/use/custom-agents), [Programmatic Usage](https://omnigent.ai/docs/programmatic), live tool descriptions, and installed 0.24.0 tooling on 2026-12-05.
- Queue discovery uses repository issue listing via authenticated GitHub tools, the [repository issues API](https://docs.github.com/en/rest/issues/issues#list-repository-issues), or current CLI help; static validation does not prove runtime dispatch compatibility.
