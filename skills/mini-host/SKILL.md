---
name: mini-host
description: Use when checking the Mac Mini's disk, memory, processes, service state, installed versions or skill copies, or when previewing and explicitly deleting stale scratch folders while preserving active work.
---

# Mini Host

Identify the actual execution host and user before interpreting its observations. File access, program execution and app control are different capabilities.

## Procedures

| ID | Procedure and native entry | Capability and exact target | Effect and verification |
| --- | --- | --- | --- |
| H1 | Inspect resources, service/process state and storage through existing native status tools; macOS Data volume uses `df -h /System/Volumes/Data`. | Bounded native read or execution on the requested host; select the named process/service rather than all applications. | Read-only. Report source/time for each observation; a failed storage probe does not erase successful memory/service readings. Running does not prove responsiveness or useful work. |
| H2 | Inspect installed versions, native plugin discovery and already-known connection status. | Native help/manager/status and bounded file read for the selected surface. | Read-only. Resolve effective source/revision and compare an actually loaded reference's hash with the exact source commit. Unknown precedence/access stays unknown. |
| H3 | Preview/apply selected home-top-level scratch entries with the bundled [cleanup helper](scripts/cleanup.py), following [cleanup](references/cleanup.md). | Verified requested Darwin host/user, Python 3.11+ and required descriptor/probe capabilities; exact literal entries and explicit deletion request. | Guarded deletion only after preview and rechecks. Report each original size, skip/failure reason and actual before/after Data-volume observations. |

Session activity/recovery uses `mini-sessions` **Inspect activity**; login changes use `mini-accounts` **Relog/switch**; established host paths use `mini-connections` **Missing access**.

## Boundaries

Disk inspection authorizes no deletion. Old names and directory timestamps do not prove stale work. V1 preserves every Git/worktree-containing candidate, including clean pushed clones, all top-level symlinks and any unknown eligibility.

If the helper cannot run, cleanup is unavailable. Do not substitute `rm`, Trash, UI deletion, a manual checklist or a user-facing fallback deletion recipe. Missing visibility, permissions or runtime capability cannot be waived by urgency. No chmod, sudo, permission repair or alternate deletion backend belongs to this procedure.

Use bounded passive status observations; do not send test prompts to establish service health. Preserve partial results, label old evidence historical, and refresh action-critical evidence before mutation.

H2 does not install, update, copy or synchronize skills. A private/plugin name collision needs effective-source evidence; adding another copy makes no proof. Matching version text alone does not prove current bytes. Named discovery, ordinary wording, reference access and operation success need separate evidence.

For a proposed personal-Muse update, stop on changed, extra, foreign or unverifiable destination files. Before any separately authorized delivery, require the complete prior file set and hashes to match its delivery receipt, plus an independently verified byte-preserving route that reads every delivered file back. Local export or an unknown receipt proves no delivery. Never overwrite by name or ask Muse to rewrite production bodies.

No known remote path means access unavailable. Do not scan neighbors or install a tunnel/runner. Personal Muse file reads do not enable terminal restart or cleanup on its native Mac connection.
