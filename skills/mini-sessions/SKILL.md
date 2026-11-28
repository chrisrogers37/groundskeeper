---
name: mini-sessions
description: Use when a conversation must be found from a screenshot or project clue, a terminal has disappeared, an exact session needs renaming or resuming, a nudge is requested, or work is moving between agent applications.
---

# Mini Sessions

Recover the native conversation and its workspace. Titles are clues; native identity and current activity decide the next action.

## Procedures

| ID | Procedure | Result |
| --- | --- | --- |
| S1 | Locate | Exact host, surface, native ID and workspace, or unresolved candidates. |
| S2 | Inspect activity | Recorded conversation state, process state and responsiveness reported separately. |
| S3 | Recover a terminal | Verified attachment to the existing process, or a stated limitation. |
| S4 | Checkpoint | Minimal recovery information saved outside a session that will be disrupted. |
| S5 | Rename | Supported native Rename control and displayed-title readback. |
| S6 | Nudge | One explicitly requested message with an observed or unknown delivery receipt. |
| S7 | Restart/resume | Exact conversation, account surface, workspace, descriptive title and requested model/effort verified where observable. |
| S8 | Handoff | Existing native destination/provenance checked before any import or continuation. |

Use [native session procedures](references/native-sessions.md) for each route, capability and verification; use [handoff](references/handoff.md) when changing systems. Account changes use `mini-accounts`; requested Remote Control restoration uses `mini-connections`.

## Recovery checkpoint

Before a change that could end the executing session, write and read back this record in an existing task artifact:

`host/surface; native ID; cwd/worktree; local title; remote title or unobserved; intended descriptive title; requested account surface; observed model/effort or unknown; activity; pending actions and known/unknown receipts; exact supported recovery command/control; relevant artifact pointers`.

Tell the user where it is before disruption. Preserve original history and workspace. A simple observation needs no new checkpoint or registry.

## Finish reconfiguration

After an authorized account switch or restart that preserves selected sessions, complete the **Rename** check for those sessions before reporting recovery complete. Preserve the checkpointed meaningful name or use the user's replacement; when none exists, use the known project and task, such as `Project — Cold-start onboarding`. Match each remote entry to its native ID, then verify the intended title in that entry's heading/sidebar. If it already matches, retain it; otherwise restore it with the native Rename control. A descriptive local CLI name alone does not establish the remote title. Report an unavailable remote title as unverified.

## Status and messages

A status question is answered from native read-only records, process observations and timestamps. If those are inconclusive, report unknown. Sending a “status-only” prompt to another session is still a message: it needs an explicit send request. Do not send a probe to test recovery, quota, connectivity or child progress.

For an authorized nudge, confirm the exact conversation and normal input. A permission, consent or quota dialog—or uncertain focus—means no text or Enter. Submit once. Investigate an unknown receipt; do not resend or offer a resend until evidence resolves it as not submitted. An unchanged screen proves no failure.

## Verification and common mistakes

- Recheck current identity and activity before mutation; attach to a live original instead of creating a competing continuation.
- Check shared-login impact before relog/restart; preserve unrelated sessions. Existing authorization does not need to be requested again.
- Exact resume, terminal attachment, history import and forking have different effects. `--last` and directory-scoped `--continue` do not identify the requested conversation.
- For every settings result, include three explicit fields: `requested: model/effort; configured: model/effort or unknown; served: model/effort or unknown`. A rejected request establishes no configured or served setting. An unverified “Extra” mapping remains unresolved.
- An idle recovered parent does not establish that an unfinished child resumed. Delivery does not establish engineering completion.
- Report local history and phone history separately, with source and observation time.
