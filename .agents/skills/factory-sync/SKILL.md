---
name: factory-sync
description: Make a running factory manager pick up GitHub issue and PR changes now instead of waiting for its timer. Use when the user says they changed an issue, label, PR, or review and wants the manager to act immediately.
---

# Sync the factory manager now

## Find the manager

- List sessions with `sys_session_list` filtered to `agent_name` `factory-manager`.
- If several exist, use the one the user names by project or repository; otherwise ask once.
- Read its `sys_session_get_info` for `workspace`; skip a manager whose runner is offline and say so.

## Preview

- Copy `<workspace>/.factory-manager/poll-state.json` to a fresh temporary directory; if it does not exist, use a path there anyway.
- Run `python3 -I agents/factory-manager/skills/monitor-workers/scripts/poll.py` from the manager's workspace with `--state` set to that copy, so the manager's own state and saved snapshot stay untouched.
- Never pass `--commit`; only the manager records handled changes.
- If it prints `no changes`, tell the user and stop; do not wake the manager unless they ask for a worker status check anyway.
- A `first_run` of `true` means the manager has never committed a snapshot; wake it.

## Wake

- Send one `sys_session_message` to the manager: "Sync now: run your poll for GitHub changes and act on them."
- Do not wait for or poll its reply; it writes back only when you must act.
- Tell the user, in a line or two, what the manager was woken for, using the preview.

## Limits

- This reads GitHub through `gh` as the current user, so it needs access to the repository.
- It wakes the manager's session; it does not guarantee what the manager does next.
