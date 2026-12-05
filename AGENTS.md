# Repository guidance

This project houses reusable Omnigent agents and skills. Simplicity is the shared design principle: keep instructions, configuration, and supporting resources as small as the requested behavior allows.

- Write agent and skill instructions as short bullet points grouped under clear section headings. Keep each bullet focused on one action or rule; avoid long paragraphs and repeated guidance.
- Keep agents project agnostic. Target projects supply their own issue formats, implementation conventions, validation, version-control workflows, deployments, and completion rules. Preserve requested harness orchestration without importing rules from a project used as reference material.
- When a multi-agent bundle is requested, include concrete child definitions and connect them using the current supported mechanism. Explain any dependency on separately installed agents.
- When modeling behavior on an existing agent, compare its configuration, workers, skills, guardrails, and completion handling. Explain meaningful differences rather than equating a similar prompt with equivalent behavior.
- Keep agent prompts, child instructions, configuration, and supporting documentation consistent when behavior changes. Registry and worker recovery procedures belong to the agents that use them, rather than becoming requirements for every agent.
- Report static validation and runtime testing separately. State what was actually checked and any material limitations; do not claim execution or compatibility from parsing alone.

Use the repository skills for current Omnigent documentation discovery, bundle validation, and installation. Keep evolving schemas and installation recipes out of those skills; retrieve current details when needed.
