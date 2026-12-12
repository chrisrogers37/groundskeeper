---
name: groundskeeper-connections
description: Use when Remote Control disconnects, needs its status checked, or is requested to be enabled or restored, an authenticated assistant extension has a disconnected bridge, or a requested remote computer or session needs discovery or access through existing SSH or another authorized connection.
---

# Groundskeeper Connections

Resolve the actual host, application surface and native session before changing a connection. A loaded skill establishes no host access.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| C1 | Inspect or restore Remote Control using the selected surface's current native status/control. | Read status; restoration additionally needs session/app control for the exact native ID and workspace. | Inspection changes nothing. Requested restoration changes connection state; report applicable observations separately. |
| C2 | Inspect or reconnect the named extension's bridge through its native connection panel. | Browser/extension control for the selected profile, extension and bridge. | Reconnect only when requested; read bridge state afterward. Authentication remains a separate result. Exact command is unavailable until current help establishes one. |
| C3 | **Remote-host discovery:** discover a requested remote computer or reach its session through existing authorized access. | Resolve the host and route below; establish capability for the requested operation. Session operations additionally require exact native ID and workspace. | Discovery is read-only. Use the verified route for the requested operation; report unresolved identity or unavailable capability. |

See [surface-specific Remote Control](references/remote-control.md). Resolve ambiguous conversations through `groundskeeper-sessions` **Locate** and authorized process recovery through its **Restart/resume** procedure; account or extension login uses `groundskeeper-accounts` **Identify account** or **Authenticate extension**.

## Connection observations

After a Claude Desktop update or restart, recheck the Desktop account and the requested session's live Remote Control connection before reporting recovery. Use the [Desktop restart check](references/remote-control.md#after-a-desktop-update-or-restart) when finishing a Groundskeeper-managed restart or when next asked about the connection.

Record prior Remote Control enabled state as on, off or unknown with source/time, separately from verified viewer access. Restore observed prior on within existing recovery authority when ownership checks permit, even if prior viewer access was unverified. After a Claude account switch, reconcile session and bridge ownership before enabling access. Prior off/unknown gives no authority to enable it; an explicit new-enable request is separate. Preserve recorded sharing limits. Check a viewer when requested or within that authorized restoration scope.

Map the viewer to the exact native session and workspace. Report applicable observations independently, with source and time: backend process and responsiveness, viewer/frontend state, RC enabled state, pairing when relevant, actual access, displayed title, and available history. Distinguish native history from phone history when the phone is in scope. A blank frontend can coexist with a healthy source. A PID or saved enabled setting cannot prove access.

Status uses passive observations. Do not send a diagnostic message or start/pair a server as a status check. If native evidence is inconclusive, report unknown.

Before changing state, confirm the exact target and normal control focus. An unrelated dialog or uncertain focus blocks input. Prefer an explicit state-setting control. Use a toggle only if the observed current state is opposite the requested state. A timed-out mutation requires passive reconciliation. Wait for evidence of non-execution or a supported idempotent route before retrying. Reloading a viewer through a supported read-only control is separate from toggling exposure.

For a still-running terminal conversation, first inspect that installed version's supported in-session connection/status control for an in-place restore. Establish its actual effect before use. If no such route is established, report the gap; consider **Restart/resume** only when separately within existing authority. Do not infer a terminal command from a Desktop toggle.

## Remote-host discovery

Identify the controller runtime separately from the target host, user, OS, shell and operation. Use existing authorized access from the controller. Before target execution, the actual helper bytes/hash must match its pinned source commit; a matching reference or version is insufficient. Cleanup identity and runtime qualification use `groundskeeper-hosts` and its cleanup reference. A fresh copy/transfer requires separate authorization; preserve unknown existing files. Skip rediscovery of a verified host/route.

| Resolve | Bounded evidence |
| --- | --- |
| Route | Existing SSH configuration, deployment records or authorized device inventory. Resolve destination and remote user; retain configured jump hosts and host-key checks. Names and online state alone do not identify the target. |
| Environment | Actual host, user and home; remote OS/shell before choosing commands. A missing PATH entry does not prove an absent app: inspect its declared executable or known installation. |
| Capability | File reads, shell execution or GUI control; installed native help. Help establishes offered capabilities, not successful operations. Use `groundskeeper-hosts` for resource/version checks and the account/session procedures above for their operations. |

Tailscale is optional. Its network access and SSH server are distinct; use current native help or the provider's skill for syntax. Record only task-relevant evidence, time and unknowns; no host registry is needed.

Example: a Linux workstation's app declares a CLI outside PATH. Its help and exact native session records support further inspection; browser login remains unverified without GUI access, and cleanup needs its own target helper and probe qualification.

## Missing access

A missing alias does not prove the host is unreachable. If bounded existing observations leave the target/route unresolved, ask for the smallest missing fact. Do not guess addresses, scan the network, install a service, enroll a host or create a tunnel.

See [personal Muse native access observations](references/native-access.md) for that inspected route's limits. A permission or safety denial stops the action. An unclear refusal remains unresolved. An independently authorized native route can address a verified capability gap.
