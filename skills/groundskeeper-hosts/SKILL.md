---
name: groundskeeper-hosts
description: Use when checking a computer's disk, memory, processes, service state, installed versions or skill copies, or when previewing and explicitly deleting stale scratch folders while preserving active work.
---

# Groundskeeper Hosts

Resolve the requested host, user, OS, shell, surface and operation separately from the controller runtime. A requested cloud VM is a valid target. File access, program execution and app control are different capabilities.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| H1 | Inspect the selected resource, service/process or volume using available native tools for the target OS. | Bounded native read or execution on the requested host; select the named process/service rather than all applications. | Read-only. Report source/time for each observation; a failed storage probe does not erase successful memory/service readings. Running does not prove responsiveness or useful work. |
| H2 | Inspect installed versions, native plugin discovery and already-known connection status. | Native help/manager/status and bounded file read for the selected surface. | Read-only. Resolve effective source/revision and compare an actually loaded reference's hash with the exact source commit. Unknown precedence/access stays unknown. |
| H3 | Preview/apply selected home-top-level scratch entries with the bundled [cleanup helper](scripts/cleanup.py), following [cleanup](references/cleanup.md). | Verified requested host/user and target helper, on Darwin or Linux with a verified local ext4 home mount. Use Python 3.11+ and the required descriptor/probe capabilities; exact literal entries and explicit deletion request. | Before apply, use the reference's non-deleting preview/control recipe to observe held-file and cwd activity in the actual target runtime. Apply also requires preview and rechecks. Use the reference’s itemized report and ask for guidance on preserved entries. |

For a read-only environment check on a named host, use H1 or H2 for the requested host observations. Use `groundskeeper-accounts` **Identify account** or **Inspect quota** for identity or usage, `groundskeeper-sessions` **Inspect activity** for the selected session, and `groundskeeper-connections` **Inspect or restore Remote Control** in inspection mode for source and viewer status. Use `groundskeeper-connections` **Remote-host discovery** when the existing route is unresolved. For separately requested recovery or login changes, use `groundskeeper-sessions` **Restart/resume** or `groundskeeper-accounts` **Relog/switch**.

State where the controller runs and which host the user requested. For each observation, give its actual subject, verified read capability, route and source, time, result and any unknowns. Keep controller, target, source session and viewer observations tied to their own subjects. If the target is ambiguous or a read is refused or disconnected, stop that probe and retain the other observations.

## Boundaries

Disk inspection authorizes no deletion. Old names and directory timestamps do not prove stale work. V1 preserves every Git/worktree-containing candidate, including clean pushed clones, all top-level symlinks and any unknown eligibility.

If the helper cannot run, cleanup is unavailable. Do not substitute `rm`, Trash, UI deletion, a manual checklist or a user-facing fallback deletion recipe. Missing visibility, permissions or runtime capability cannot be waived by urgency. No chmod, sudo, permission repair or alternate deletion backend belongs to this procedure.

Use bounded passive status observations; do not send test prompts to establish service health. Preserve partial results, label old evidence historical, and refresh action-critical evidence before mutation.

H2 does not install, update, copy or synchronize skills. A private/plugin name collision needs effective-source evidence; adding another copy makes no proof. For managed copies, compare verified prior ownership, the intended pinned payload and current native readback using **Managed install inspection** in the compatible Groundskeeper install guide. Matching version text alone does not prove current bytes. Named discovery, ordinary wording, reference access and operation success need separate evidence.

For separately authorized native-manager updates, establish the exact installed source/scope and supported manager route, then verify loaded revision and file readback. Exported or hand-delivered copies instead require the complete prior file set and hashes to match their delivery receipt before replacement. Changed, extra, foreign or unverifiable files stop such an update. Require a verified byte-preserving delivery route and readback of every file. Asking an app to rewrite production bodies is not byte-preserving delivery. A local export or unknown receipt gives no delivery evidence.

For an unresolved remote route, inspect bounded, existing authorized inventory or configuration before calling it unavailable. Discovery does not authorize executable transfer, network scanning or a new transport. Remote inspection can succeed independently of H3. Before target execution, actual helper bytes/hash must match the pinned source commit; follow [cleanup](references/cleanup.md) for that canonical verification and separate runtime qualification. A separately authorized fresh copy must preserve unknown existing files and receive the same readback verification.
