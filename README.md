# Omnigent agents

Reusable agents for [Omnigent](https://github.com/omnigent-ai/omnigent), from rough ideas to working features.

| Agent | Purpose |
| --- | --- |
| [idea](agents/idea/AGENTS.md) | Brainstorm with Codex, check feasibility and explore UX with Claude, and publish implementation-ready issues. |
| [factory-manager](agents/factory-manager/AGENTS.md) | Read labeled repository issues, launch worker sessions as its children, keep them moving to completion, and escalate only what needs a human. |
| [factory-worker](agents/factory-worker/AGENTS.md) | Implement one issue through Claude coding, independent Codex review, and project-required validation. |

- Start `idea` in the target repository; explore features, request mocks, and publish selected issues.
- Review created issues and add `ready-for-factory` to start implementation. Submit PR reviews for fixes, then add `ready-for-factory` to the PR when you want its worker to resolve conflicts and merge. Agents do not apply this label. A worker removes a PR's label only after recording a behavior-changing merge-conflict decision on the PR, and waits for you to re-apply it.
- Start `factory-manager` in the target repository. It reads that repository's `ready-for-factory` issues and starts isolated worker sessions as its children; no GitHub Projects board or Omnigent project is needed.
- No agent pins a model: each chooses models per task from the server's list, using Claude (Sonnet 5.5, medium effort by default) for coding and Codex for review.
- Start `factory-worker` directly for a single issue or feature request.
- Publishing ideas does not start the manager; you choose the queue and when management begins.
- Project instructions define design assets, validation, GitHub workflows, deployment, and completion. See [roles and usage](agents/REVIEW.md).

Install all three agents and their bundled workers with `./install.sh https://your-server.example`. Requires authenticated `omni` access to that server. The manager depends on a separately registered `factory-worker`; the script installs both. Reinstalling replaces agents with the same names and stops on the first failure.

The repository [omnigent-agents skill](.agents/skills/omnigent-agents/SKILL.md) guides authoring, validation, and installation using current official documentation.
