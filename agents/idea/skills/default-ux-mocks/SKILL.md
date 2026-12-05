---
name: default-ux-mocks
description: Store and publish UX mocks on a standalone branch with commit-pinned issue links when the target repository has no mock-storage instructions.
---

# Default UX mock storage

- Follow repository instructions first; otherwise use the standalone `ux-mockups` branch with mockup files at its root.
- Reuse the branch when present; otherwise create it with independent history in an isolated checkout.
- Keep the branch limited to mockup files; exclude application code, renderer dependencies, and temporary files.
- Commit inspected mocks with descriptive filenames; keep mock commits out of application branches.
- When publishing issues with mocks, push their commits first and verify the files are available remotely.
- Pin image embeds and direct file links to the full commit SHA; never link issues to a moving branch or a local-only path.
- Display each mock inline with `![description](../blob/<full-commit-sha>/<filename>?raw=true)` in same-repository issues; keep a direct file link as a fallback, not the only reference.
- Use GitHub's repository-relative image format for private repositories; bare `raw.githubusercontent.com` URLs can return 404 without browser authentication.
- Verify the committed file and rendered issue image markup after publication; never publish temporary download tokens in links.
- Preserve branch history and other mocks; serialize shared branch updates and reconcile remote changes without force-pushing.
- Generate independent mocks concurrently with unique filenames and isolated scratch output; integrate inspected artifacts through one coordinator-owned branch checkout.
- Let the coordinator own commits and publication unless explicitly assigned to the UX worker; report access blockers with local artifact paths.
