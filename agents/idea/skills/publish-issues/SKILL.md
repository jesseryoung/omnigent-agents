---
name: publish-issues
description: Publish or refine selected GitHub issues when requested, following the target repository's workflow and preserving dependency links.
---

# Publish issues

- Follow the target repository's publication instructions and the authorized request.
- Keep proposals in the conversation during brainstorming; publish when the user requests issues without asking again.
- Use authenticated GitHub tools or `gh`; confirm the repository and check for duplicates first.
- Create prerequisites first and link actual issue URLs; use existing labels unless instructed otherwise.
- Do not apply `ready-for-factory`; the human adds it after reviewing issues. Preserve any existing human-applied label when updating an issue.
- Publish independent ready issues concurrently when tooling supports it; wait for prerequisite URLs before publishing their dependents.
- Wait only for each issue's required checks and mock links; an unrelated blocked idea does not hold up ready issues.
- Embed supplied UX mocks inline using image Markdown, with a commit-pinned direct file link as fallback; verify file existence and rendered issue image markup, including private-repository access.
- Keep a task-to-issue map and record returned URLs as they arrive to prevent duplicate publication.
- Publish implementation-ready features with relevant feasibility findings; keep affected proposals in the idea session while consequential uncertainty remains unresolved.
- Update existing issues for refinements; reconcile uncertain delivery before retrying.
- Keep the active issue body consistent with selected decisions and dependencies; avoid contradictory current summaries.
- Return issue links and useful build order, or ready-to-publish drafts with the specific access blocker.
- Publishing issues does not launch workers or the manager; the human chooses the manager queue or direct worker assignment.
