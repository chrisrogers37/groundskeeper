---
name: groundskeeper-accounts
description: Use when checking which account an agent app, CLI, website or browser extension uses, checking its quota or reset time, switching an existing login, or signing an extension into an authorized account.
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

For disruptive relogging, use `groundskeeper-sessions` **Recovery checkpoint**, then **Restart/resume** only when requested. For session recovery, preserve the meaningful local title or the user's replacement on the same native session. Check a mapped viewer entry only when the user requested viewer access or the recovery scope includes previously observed exposure. A local-only recovery completes with local readback. Unknown prior exposure gives no authority to enable it. Bridge and Remote Control checks use `groundskeeper-connections`.

## Before a change

Refresh action-critical identity/activity and inspect known sessions sharing the credential within the requested scope. State observed or unknown impact; preserve unrelated work. Ask only if the impact exceeds existing authorization. Never kill all provider processes or copy credentials.

If the executor or access path may disappear, first load `groundskeeper-sessions` **Recovery checkpoint**. Establish the exact supported recovery command/control for this session, write it with the host, account, owner, native ID, workspace and applicable requested settings in the checkpoint. Read it back from a location the recovery executor can reach, and tell the user where it is. A generic “resume after login” is insufficient. If the exact route cannot be established, hold sign-out and report that missing prerequisite. Preserve pending actions and unknown receipts. Do not replay them after login.

Use an already authorized existing account without another approval. Hand off only a step that requires the user's own interaction; afterward resume same-surface verification. An automatic browser login must still be checked against the requested identity.

## Reporting limits

For every quota report include `usage; window; reset; observation source; observation time`, writing unknown for each missing field, including an unavailable timestamp. Historical observations remain historical. A passed reset does not establish current capacity. At a quota dialog report its text, choices and reset; select nothing. Never submit a prompt to measure quota, buy capacity or switch to API billing as an implicit recovery step.

A permission or safety denial stops that action. An unclear refusal remains unresolved; do not bypass it through another tool or lower-level files. A documented capability gap permits an independently authorized native route; report that route's result, without claiming the unavailable integration worked.

No credential database, cookie inspection or account registry is needed.
