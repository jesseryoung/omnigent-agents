# Omnigent agents

This project houses custom agents for [Omnigent](https://github.com/omnigent-ai/omnigent).

Install all agents and their bundled workers with `./install.sh https://your-server.example`. Requires the `omni` CLI and authentication configured for that server. Reinstalling replaces your existing agents with the same names; the script stops on the first failure.

| Agent | Purpose |
| --- | --- |
| [spec-builder](agents/spec-builder/AGENTS.md) | Codex authors specs and delegates requested UX mocks to Claude. |
| [spec-implementer](agents/spec-implementer/AGENTS.md) | Codex orchestrates like Polly: Claude implementation and independent Codex review, following project rules. |

See [agent roles and usage](agents/REVIEW.md) for orchestration, compatibility checks, and installation instructions. Projects define their own spec and implementation workflows; simplicity is the shared principle.

The repository skill at [.agents/skills/omnigent-agents/SKILL.md](.agents/skills/omnigent-agents/SKILL.md) guides agent creation, updates, validation, and installation. It points to live official specifications, installation documentation, and the Polly and Debby examples rather than storing a snapshot of Omnigent's evolving format.

The [omnigent-server skill](.agents/skills/omnigent-server/SKILL.md) guides interaction with the current server from an Omnigent runner: finding projects, reading session and subagent chats, and starting or continuing sessions when requested. It uses the active session's authenticated tools and discovers their current contracts at runtime.
