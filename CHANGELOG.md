# Changelog

## [v0.2.3] — 2026-12-12

- Ask Groundskeeper to open an existing Claude Desktop Code conversation on macOS. It matches the project and title, then reads both back from the app. If two entries still match, it asks which one to open. It reports a missing conversation, an account or project mismatch, or unavailable computer control before selecting anything. [#23](https://github.com/chrisrogers37/groundskeeper/pull/23)
- When Groundskeeper finishes a Claude Desktop restart or you ask it to check the connection afterward, it verifies the signed-in account and the live Remote Control connection for the requested session and worktree. The recovery guide explains how to restore private access while a question is pending and what each cross-account resume choice does. [#24](https://github.com/chrisrogers37/groundskeeper/pull/24)
- After an update, configuration change or login, Groundskeeper checks what already took effect and picks up unfinished work when requested. It preserves working logins and checks uncertain actions before repeating them.
- The recovery guide now checks the session owner and organization before resuming, then matches the current private viewer to the original conversation. The [two-account test](docs/support.md#claude-desktop-two-account-canary) exposed a conflicting owner after CLI resume. Recovery from that conflict and Desktop continuation with the final guidance remain unverified.

## [v0.2.2] — 2026-12-03

- Added guidance for signing in to Claude Code and Claude Desktop from a second device when the target computer’s browser is unavailable. Each sign-in uses its own prompt and verifies the account and, when relevant, the organization.

## [v0.2.1] — 2026-12-01

- Released Groundskeeper publicly. The install guide added pinned download links and instructions for verifying packages without a GitHub login.
- Added a private GitHub reporting channel for security vulnerabilities.

## [v0.2.0] — 2026-12-01

- Released the first tagged skill pack with four skills and 18 procedures for managing accounts, sessions, connections, and hosts. It included environment inspection, recovery of a specific session, cross-app handoff guidance, and guarded cleanup of scratch files.
- Distributed source, Grok Bot, and Muse ZIPs with a manifest and SHA-256 checksums. The repository was private when this version shipped.

[v0.2.3]: https://github.com/chrisrogers37/groundskeeper/releases/tag/v0.2.3
[v0.2.2]: https://github.com/chrisrogers37/groundskeeper/releases/tag/v0.2.2
[v0.2.1]: https://github.com/chrisrogers37/groundskeeper/releases/tag/v0.2.1
[v0.2.0]: https://github.com/chrisrogers37/groundskeeper/releases/tag/v0.2.0
