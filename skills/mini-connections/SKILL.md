---
name: mini-connections
description: Use when Remote Control disconnects or needs its status checked, an authenticated assistant extension has a disconnected bridge, or a requested remote computer or session needs discovery or access through existing SSH or another authorized connection.
---

# Mini Connections

Resolve the actual host, application surface and native session before changing a connection. A loaded skill establishes no host access.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| C1 | Inspect or restore Remote Control using the selected surface's current native status/control. | Read status; restoration additionally needs session/app control for the exact native ID and workspace. | Inspection changes nothing. Requested restoration changes connection state; report the five observations below separately. |
| C2 | Inspect or reconnect the named extension's bridge through its native connection panel. | Browser/extension control for the selected profile, extension and bridge. | Reconnect only when requested; read bridge state afterward. Authentication remains a separate result. Exact command is unavailable until current help establishes one. |
| C3 | **Remote-host discovery:** discover a requested remote computer or reach its session through existing authorized access. | Resolve the host and route below; establish capability for the requested operation. Session operations additionally require exact native ID and workspace. | Discovery is read-only. Use the verified route for the requested operation; report unresolved identity or unavailable capability. |

See [surface-specific Remote Control](references/remote-control.md). Resolve ambiguous conversations through `mini-sessions` **Locate** and authorized process recovery through its **Restart/resume** procedure; account or extension login uses `mini-accounts` **Identify account** or **Authenticate extension**.

## Five independent observations

For session connection checks, report process existence, responsiveness, RC enabled state, pairing state and actual remote access. Include source/time and explicit unknowns. Phone history availability is an additional independent observation. Saved enabled metadata proves no current process; an idle recovered session proves no engineering progress.

Status checks use passive native observations. Do not send a diagnostic nudge, “hello,” test prompt or round-trip request to prove connectivity—even if it sounds harmless. If native evidence is inconclusive, report unknown. A requested work message is a different operation with its own target/input and receipt checks.

Restore only through the selected surface's supported control. A Desktop toggle must not be repeated as a status query. Do not start or pair a server merely to discover its state. Keep account changes, restarts and reconnects distinct; existing authorization applies only to its actual effects.

## Remote-host discovery

The pack can run on the controlling computer; remote installation is not required. Skip rediscovery of a verified host/route.

| Resolve | Bounded evidence |
| --- | --- |
| Route | Existing SSH configuration, deployment records or authorized device inventory. Resolve destination and remote user; retain configured jump hosts and host-key checks. Names and online state alone do not identify the target. |
| Environment | Actual host, user and home; remote OS/shell before choosing commands. A missing PATH entry does not prove an absent app: inspect its declared executable or known installation. |
| Capability | File reads, shell execution or GUI control; installed native help. Help establishes offered capabilities, not successful operations. Use `mini-host` for resource/version checks and the account/session procedures above for their operations. |

Tailscale is optional. Its network access and SSH server are distinct; use current native help or the provider's skill for syntax. Record only task-relevant evidence, time and unknowns; no host registry is needed.

Example: a Linux workstation's app declares a CLI outside PATH. Its help and exact native session records support further inspection; browser login remains unverified without GUI access, and the Darwin-only cleanup helper remains unavailable.

## Missing access

A missing alias does not prove the host is unreachable. If bounded existing observations leave the target/route unresolved, ask for the smallest missing fact. Do not guess addresses, scan the network, install a service, enroll a host or create a tunnel.

Personal Muse's observed native Mac connection provides file/environment observations but no shell/program runner. Session restart, terminal recovery and cleanup are unavailable through that connection. App/browser control remains unqualified. A permission or safety denial, or a refusal with an unclear reason, is not a capability gap to bypass.
