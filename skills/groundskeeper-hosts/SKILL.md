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
| H3 | Preview/apply selected home-top-level scratch entries with the bundled [cleanup helper](scripts/cleanup.py), following [cleanup](references/cleanup.md). | Verified requested host/user and target helper, on Darwin or Linux with a verified local ext4 home mount. Use Python 3.11+ and the required descriptor/probe capabilities; exact literal entries and explicit deletion request. | Before apply, qualify the actual target runtime with real non-deleting probes that observe a held file, held cwd and an independent same-user control. Apply also requires preview and rechecks. Report each original size, skip/failure reason and actual before/after selected-volume observations. |

Session activity/recovery uses `groundskeeper-sessions` **Inspect activity**; login changes use `groundskeeper-accounts` **Relog/switch**; requested remote hosts use `groundskeeper-connections` **Remote-host discovery** when the existing route is unresolved.

## Boundaries

Disk inspection authorizes no deletion. Old names and directory timestamps do not prove stale work. V1 preserves every Git/worktree-containing candidate, including clean pushed clones, all top-level symlinks and any unknown eligibility.

If the helper cannot run, cleanup is unavailable. Do not substitute `rm`, Trash, UI deletion, a manual checklist or a user-facing fallback deletion recipe. Missing visibility, permissions or runtime capability cannot be waived by urgency. No chmod, sudo, permission repair or alternate deletion backend belongs to this procedure.

Use bounded passive status observations; do not send test prompts to establish service health. Preserve partial results, label old evidence historical, and refresh action-critical evidence before mutation.

H2 does not install, update, copy or synchronize skills. A private/plugin name collision needs effective-source evidence; adding another copy makes no proof. Matching version text alone does not prove current bytes. Named discovery, ordinary wording, reference access and operation success need separate evidence.

For a separately authorized managed-copy update, verify the entire prior file set and its hashes against the delivery receipt. Changed, extra, foreign or unverifiable files stop the update. Require a verified byte-preserving delivery route with readback. A local export or unknown receipt gives no delivery evidence. See [managed copy observations](references/managed-copies.md).

For an unresolved remote route, inspect bounded, existing authorized inventory or configuration before calling it unavailable. Discovery needs no blanket plugin install on the target and does not authorize copying or streaming executable code, scanning the network or creating a transport. Remote inspection can succeed independently of H3. Cleanup needs a verified helper on the target plus qualification of that target runtime.
