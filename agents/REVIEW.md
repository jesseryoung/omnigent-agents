# Agent roles and usage

These agents provide harness orchestration. The target project and current user request define how specs are written and how implementation is delivered. Simplicity is the shared guiding principle.

| Parent | Harness | Bundled workers |
| --- | --- | --- |
| `spec-builder` | `codex` | `claude-ux` on `claude-native` for requested UX mocks |
| `spec-implementer` | `codex` | `claude-implementer` on `claude-native`, `codex-reviewer` on `codex-native` |

Codex authors specs and coordinates Claude's requested mock work. The implementer follows Polly's coordination pattern: delegate coding and investigation to Claude, obtain independent review from a separate Codex worker, and route fixes back to Claude. Both bundles declare their children in `tools.agents`; no separate worker registration is needed.

The prompts do not prescribe spec headings, note sections, status tracking, branches, PRs, previews, databases, deployment, cleanup timing, or merge authority. Those rules belong in the target project. Runtime defaults are not model pins.

## Validation and installation

Both complete agent trees pass the installed Omnigent 0.22.0 parser and validator, including child references and instruction resolution. This is static validation; runtime dispatch has not been tested and the agents have not been installed.

Install on an explicitly selected server with supported authentication configured:

```sh
omni agent add ./agents/spec-builder --server '<your-server-url>'
omni agent add ./agents/spec-implementer --server '<your-server-url>'
```

Start a session in the target project's workspace. Its instructions supply the project workflow. The host needs the parent and child harnesses listed above. The bundles use the runner's filesystem/network environment without adding an inner OS sandbox; role boundaries are instructions, not filesystem enforcement. Re-adding the same name replaces that account's installed definition.

For current format and installation details, consult the [Agent Image Spec](https://github.com/omnigent-ai/omnigent/blob/main/omnigent/spec/AGENTSPEC.md), [Custom Agents](https://omnigent.ai/docs/use/custom-agents), and [Programmatic Usage](https://omnigent.ai/docs/programmatic).
