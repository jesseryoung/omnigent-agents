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

- Start `factory-manager` in the target repository: “Work through this project and create worker sessions in my existing Omnigent project Product.”
- The manager resolves the GitHub repository from its launch workspace and reads repository issues directly; no GitHub Projects board is required.
- Supply the existing Omnigent destination explicitly; it is the worker-session destination, separate from the GitHub repository.
- The manager resolves repository workspaces and execution placement; it asks for missing details rather than assuming project filing configures a host or checkout.
- It reads the repository issue queue and dispatches only open, unblocked, unclaimed issues with the exact `ready-for-factory` label, rechecking labels before launch.
- The label is human-controlled; other metadata cannot replace it, and the manager does not add or remove it.
- Default concurrency is two active workers unless you specify another limit; independent issues get isolated worktrees or sandboxes.
- The manager resolves the registered `factory-worker` by agent ID; it does not package, copy, or re-upload that worker.
- The manager monitors status/history and worker reports, sends focused assistance for routine blockers, and continues unrelated issues.
- Product decisions, unavailable access, approvals, and persistent blockers become `needs-human` items with exact requested actions.
- Human PR reviews are routed to the responsible worker for fixes. A human-applied `ready-for-factory` PR label authorizes conflict resolution, validation, and merge; the issue label alone does not.
- Control state lives in `.factory-manager/registry.json` in a stable workspace, keyed by canonical issue URL. Keep one active manager per queue and shared registry.
- Detailed workflows load on demand: [read-issues](factory-manager/skills/read-issues/SKILL.md), [dispatch-workers](factory-manager/skills/dispatch-workers/SKILL.md), [monitor-workers](factory-manager/skills/monitor-workers/SKILL.md), and [handle-pr-updates](factory-manager/skills/handle-pr-updates/SKILL.md).

## Monitoring lifetime

- Independent Omnigent sessions do not automatically forward replies; the manager checks status/history and workers report meaningful events to its session.
- The manager records automatic monitoring results in its registry and summarizes on human request. Where timer turns can finish silently, it polls after five minutes during active work or fifteen minutes when only tracked PRs need watching.
- Idle workers and human-blocked/review PRs remain monitored for updates. The manager cancels timers when no eligible work, active workers, or tracked open PRs remain, or the user stops it.
- If timer or session messaging support is unavailable, it reports the limitation and retains state for a later status check or resume.
- A recurring queue-watching automation requires a separate request; this definition does not create schedules at installation time.

## Usage limits

- Usage exhaustion pauses affected assignments and new dispatches requiring that provider; preserve sessions, branches, reviews, and merge requests.
- Resume the same sessions after the reported reset or recovery signal. Use one reset-aware wake rather than repeated retries; unknown reset timing stays pending until recovery or explicit resume.
- Never substitute another harness, model, provider, or account to bypass limits or unavailability, and never skip independent review.
- Automatic recovery depends on available runtime wake support; a coordinator that cannot run cannot schedule its own recovery. Runtime/provider recovery or an explicit resume may be needed.

## Implement an issue

- Start `factory-worker` directly with an issue URL, or let the manager create the session.
- The worker retains the previous factory's Claude implementation and independent Codex review loop, validation rules, and recovery tracking.
- It handles one assigned issue, using feasibility findings as a starting point and checking new assumptions during implementation.
- It follows project conventions for PRs, previews, deployment, cleanup, and completion; it does not pick up unrelated backlog items.
- Manager-launched workers report meaningful progress, blockers, and final evidence to the recorded manager session. Direct sessions report to their user.
- Worker implementation state remains in `.factory/registry.json`, separate from manager queue state and uncommitted by default.
- Workers load [pr-follow-up](factory-worker/skills/pr-follow-up/SKILL.md) for review fixes and label-authorized merges, reusing the existing Claude and Codex sessions.

## Runtime prerequisites

- Install all three agents for the complete flow; installing only the manager does not install its separately registered worker dependency.
- Bundled children are declared in `tools.agents` and need no separate registration. The manager uses supported session creation for the installed worker instead.
- The manager enables top-level `spawn: true` for `sys_session_create`; named bundled workers use `tools.agents` without that broader grant.
- Configure provider credentials and all listed harnesses on the execution hosts; definitions pin models: `gpt-6-luna` for the factory manager and worker, `gpt-6.1-terra` for idea, `gpt-6.1-sol` for the Codex reviewer, and `claude-sonnet-5-5` for Claude workers.
- Use authenticated GitHub tools or `gh` with access to repository issues, PRs, and required workflow operations. GitHub Projects permissions are unnecessary.
- Omnigent must expose project discovery, agent discovery, session creation/read/messaging, and supported host or sandbox placement for the manager.
- Missing authentication, disabled peer messaging, or unsupported placement is a concrete blocker; do not bypass access controls or switch harnesses or vendors.
- Mock rendering tools, platform skills, and application credentials come from the host or target project, not these bundles.
- Filesystem/network access uses the runner environment without an added inner OS sandbox; role boundaries are instructions rather than filesystem enforcement.

## Validation and installation

- Complete trees pass installed Omnigent 0.24.0 parsing and static validation, including instruction resolution, worker references, and skill discovery.
- Live labeled-issue enumeration was verified against a repository. Runtime worker dispatch/placement, timers, progress messaging, PR review routing/merging, and end-to-end implementation remain untested. These definitions have not been installed on a server.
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
