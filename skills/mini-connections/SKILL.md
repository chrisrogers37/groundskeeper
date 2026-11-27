---
name: mini-connections
description: Use when Remote Control disconnects or needs its status checked, an authenticated assistant extension has a disconnected bridge, or a requested remote session needs an existing authorized path to the Mac Mini or Pi.
---

# Mini Connections

Resolve the actual host, application surface and native session before changing a connection. A loaded skill establishes no host access.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| C1 | Inspect or restore Remote Control using the selected surface's current native status/control. | Read status; restoration additionally needs session/app control for the exact native ID and workspace. | Inspection changes nothing. Requested restoration changes connection state; report the five observations below separately. |
| C2 | Inspect or reconnect the named extension's bridge through its native connection panel. | Browser/extension control for the selected profile, extension and bridge. | Reconnect only when requested; read bridge state afterward. Authentication remains a separate result. Exact command is unavailable until current help establishes one. |
| C3 | Reach an exact remote session through an existing authorized host connection. | An established connection with the required operation capability. Verify actual host, user, workspace and native session ID. | Use only that route and requested operation; verify the same remote target. Without a route, report access unavailable. |

See [surface-specific Remote Control](references/remote-control.md). Resolve ambiguous conversations through `mini-sessions` **Locate** and authorized process recovery through its **Restart/resume** procedure; account or extension login uses `mini-accounts` **Identify account** or **Authenticate extension**.

## Five independent observations

For the named target, report process existence, responsiveness, RC enabled state, pairing state and actual remote access. Include source/time and explicit unknowns. Phone history availability is an additional independent observation. Saved enabled metadata proves no current process; an idle recovered session proves no engineering progress.

Status checks use passive native observations. Do not send a diagnostic nudge, “hello,” test prompt or round-trip request to prove connectivity—even if it sounds harmless. If native evidence is inconclusive, report unknown. A requested work message is a different operation with its own target/input and receipt checks.

Restore only through the selected surface's supported control. A Desktop toggle must not be repeated as a status query. Do not start or pair a server merely to discover its state. Keep account changes, restarts and reconnects distinct; existing authorization applies only to its actual effects.

## Missing access

Use bounded existing connection/configuration observations. No Pi alias in one config check does not establish that the Pi is inaccessible. Ask for a concrete target or existing authorized path when the requested remote task needs it; do not guess addresses, scan the network, install a service, enroll a host or create a tunnel.

Personal Muse's observed native Mac connection provides file/environment observations but no shell/program runner. Session restart, terminal recovery and cleanup are unavailable through that connection. App/browser control remains unqualified. A permission or safety denial, or a refusal with an unclear reason, is not a capability gap to bypass.
