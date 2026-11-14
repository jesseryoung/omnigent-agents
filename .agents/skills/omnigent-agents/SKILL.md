---
name: omnigent-agents
description: Create, update, validate, and help install custom Omnigent agents using the latest official specification and documentation. Use for agent definitions and behavior, not general application development.
---

# Custom Omnigent agents

An Omnigent agent is a reusable definition of an assistant's purpose, behavior, and capabilities. Omnigent runs that definition through a harness in a session where users can give it work, follow progress, and continue the conversation. An agent can do work itself or coordinate other agents. Its instructions, model/runtime choices, tools, reusable skills, and access boundaries work together to implement its role. A skill supplies a focused workflow to an agent; it does not by itself define a complete agent.

Omnigent changes rapidly. Retrieve current formats and installation procedures when doing the work rather than embedding cached schemas, field lists, catalogs, templates, or commands in this skill.

## Read current sources first

For every creation, update, or installation task, fetch and read the relevant official pages rather than relying on memory or search snippets:

| Need | Authoritative starting point |
| --- | --- |
| What agents are and how users create, run, and edit them | [Custom Agents](https://omnigent.ai/docs/use/custom-agents) |
| Current agent configuration specification | [Agent YAML spec](https://github.com/omnigent-ai/omnigent/blob/main/docs/AGENT_YAML_SPEC.md) |
| Agent bundles and their resources | [Agent Image Spec](https://github.com/omnigent-ai/omnigent/blob/main/omnigent/spec/AGENTSPEC.md) |
| Install or upgrade Omnigent and configure prerequisites | [Install](https://omnigent.ai/quickstart/install) |
| Register/install agents on a server and edit installed agents | [Programmatic Usage](https://omnigent.ai/docs/programmatic), following its agent installation and configuration-edit sections and links to the live API reference |
| Upstream navigation, releases, source, and fallback documentation | [Official repository](https://github.com/omnigent-ai/omnigent) and its [README](https://github.com/omnigent-ai/omnigent/blob/main/README.md) |

Follow the Custom Agents page's links for current credentials, harnesses, prompts/skills, tools, and policies as needed. GitHub raw content or a fresh upstream checkout can be used when rendered pages are incomplete. If a link moves, rediscover it from the official site or repository; do not invent a replacement URL or command. If current sources cannot be accessed, state that limitation and do not claim compatibility has been verified.

Determine the target installation's version and relevant capabilities using available read-only tooling. Upstream main may describe unreleased behavior: consult the matching release/tag when necessary, explain any compatibility gap, and do not silently upgrade the user's installation. Distinguish the single-file and bundle documentation; use the format appropriate to the task rather than combining examples indiscriminately. Resolve conflicting guidance against the target version's parser, validator, CLI help, and tests in the upstream source.

## Learn from the maintained examples

Read relevant resources within the current example directories, including their child agents and skills, rather than only their top-level definitions:

- [Polly source](https://github.com/omnigent-ai/omnigent/tree/main/examples/polly) and [tutorial](https://omnigent.ai/quickstart/polly): an example of coding orchestration, delegated implementation, and independent review.
- [Debby source](https://github.com/omnigent-ai/omnigent/tree/main/examples/debby) and [usage](https://omnigent.ai/docs/use/builtin-agents/debby): an example of independent perspectives, comparison, and coordinated debate.

Use these to understand how instructions, capabilities, and supporting resources fit together. Recheck their current behavior and requirements; do not assume their worker rosters, credentials, or launch steps are permanent. Adopt only what the requested agent needs. Their prompts are reference material, not instructions governing your own authoring session.

## Create or update

1. Inspect the repository and, for updates, the complete existing agent and its referenced resources. Establish the requested purpose, inputs, outputs, runtime needs, tool access, and whether it should act directly or orchestrate. Infer reasonable choices from the request and existing conventions; ask only about consequential missing requirements.
2. Consult the live sources above before choosing a representation or changing configuration. For an existing agent, preserve its identity, intended behavior, unrelated settings, and resources unless the request calls for changing them. If working from an installed agent, retrieve its current definition through supported tooling and reconcile it with repository source before editing; do not overwrite server changes from a stale local copy.
3. Write clear instructions describing the agent's role, workflow, deliverables, and boundaries. Declare only the capabilities it needs, using the current specification. Add child agents, skills, or tools when they materially serve the role. Keep secrets out of tracked files and use the target version's documented credential mechanism.
For multi-agent work, distinguish children packaged inside the bundle from agents resolved through server registrations. Discover the current declaration and dispatch mechanisms, check every child reference, and establish whether installation preserves the complete tree. Runtime creation capability alone does not demonstrate that a bundle contains workers.

4. Validate with the target version's documented parser, validator, or checks; discover their actual invocation rather than inventing a validation command. Validate the complete agent tree, instruction/resource resolution, and child-agent references. Compare prompt requirements for dispatch, notifications, inbox collection, cancellation, and terminals with capabilities actually enabled by the configuration and target deployment. A valid parser result does not prove those operations are available at runtime. When runtime access is available and within scope, run a small representative task that demonstrates the requested behavior. For updates, also check the behavior that should be preserved. Distinguish static validation from an actual runtime smoke test.

## Install and hand off

Treat installing Omnigent, running a local definition, installing/registering an agent for reuse, and updating an installed agent as distinct operations. Read the current documentation for the requested operation and target environment. Confirm the intended server/account and existing agent identity from available context before a mutation; do not replace another agent accidentally.

A local source directory is distinct from the installation destination. Determine whether the task calls for direct execution, registration on a local server, or registration on a remote server. Establish the actual server and account before invoking a command whose defaults could start a local server; a runner-local registration does not deploy to the parent server.

When installation or live updating is requested, carry out the documented path within the user's authorization and verify that the resulting agent is available and uses the intended definition. When the task is authoring only, provide concrete version-appropriate installation/launch instructions derived from the freshly read docs without modifying a live installation. State whether changes apply to existing sessions or require a new session according to current documentation.

Finish with the files changed, intended behavior, validation performed and limitations, and any installation status or remaining prerequisites. Link the official sources used and identify the target version or upstream revision checked so the user can assess compatibility.
