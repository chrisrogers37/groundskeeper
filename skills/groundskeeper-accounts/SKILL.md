---
name: groundskeeper-accounts
description: Use when checking which account an agent app, CLI, website or browser extension uses, checking its quota or reset time, relogging an app or CLI, switching an existing login, or signing an extension into an authorized account.
---

# Groundskeeper Accounts

Operate the selected installed surface. Application OAuth development is outside this skill.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| A1 | Identify account: native account/status view; Claude CLI `claude auth status` after checking installed help. | Read status for the actual host, app/CLI/website/profile and selected account. | Read-only; report identity, source and observation time. Desktop, CLI, website, browser profile and extension identities are separate. |
| A2 | Inspect quota: selected surface's native Usage/status panel; exact CLI usage command is unknown until current help establishes it. | Read the account's usage view. | Read-only; report usage, window, reset label/date/timezone, source and time. Missing fields and unavailable refresh remain unknown. |
| A3 | Relog/switch: selected surface's native account picker or supported sign-out/sign-in flow. | Account control for the exact surface and requested existing account, plus current shared-credential impact evidence. | Changes authentication on that surface; verify its identity afterward. Recovery and other surfaces are separate results. |
| A4 | Authenticate extension: named extension's own sign-in control in the selected browser profile. | Extension UI and authorized account selection; personal consent may require the user. | Changes extension authentication; read back its account inside the extension. Browser-profile login and bridge connectivity prove neither. |

For a relog that affects a conversation, use `groundskeeper-sessions` **Continue after a system, configuration or login change**. Complete the login and verify the affected surface, then return to the session procedure for exact recovery and any requested pending work. Preserve the same native session, history, workspace and meaningful title. Use `groundskeeper-connections` to verify ownership before restoring checkpointed Remote Control. Prior off/unknown gives no authority for new exposure.

For Claude Code or Claude Desktop, read [Claude sign-in from another device](references/claude-sign-in.md) when the user is away from the target computer or browser control is unavailable. Check which device can complete sign-in before asking the user to operate the target computer.

## Before a change

For recovery, reuse a verified login on the affected surface. A signed-out CLI over SSH, a disconnected viewer or a lost screen share alone gives no reason to log out of Desktop. If a required sign-in depends on the absent user, preserve the working login and checkpoint. Identify the exact device, app and prompt needing them, then pick up at that step when they return.

Refresh action-critical identity/activity and inspect known sessions sharing the credential within the requested scope. State observed or unknown impact; preserve unrelated work. Ask only if the impact exceeds existing authorization. Never kill all provider processes or copy credentials.

If the target session or executor may be disrupted, first complete and read back the canonical checkpoint, including existing recovery authority and its limits, and tell the user its reachable location. An unresolved recovery route or unreadable checkpoint holds sign-out. Preserve pending actions and unknown receipts without replay.

Use an already authorized existing account without another approval. Hand off only a step that requires the user's own interaction; afterward resume same-surface verification. Check automatic browser login against the requested identity. On failure or mismatch, hold dependent recovery/work and report; restoring the prior account requires existing authority and a supported route. Report stored login separately from the account verified for an already-running session. Credential hot-reload and unobserved live identity remain unknown; do not infer a required restart.

## Reporting limits

For every quota report include one row per window: `surface/profile; account; usage; window; reset label/date/timezone; observation source; observation time`, writing unknown for each missing field. Historical observations remain historical. A passed reset does not establish current capacity. At a quota dialog report its text, choices and reset; select nothing. Never submit a prompt to measure quota, buy capacity or switch to API billing as an implicit recovery step.

A permission or safety denial stops that action. An unclear refusal remains unresolved; do not bypass it through another tool or lower-level files. A documented capability gap permits an independently authorized native route; report that route's result, without claiming the unavailable integration worked.

No credential database, cookie inspection or account registry is needed.
