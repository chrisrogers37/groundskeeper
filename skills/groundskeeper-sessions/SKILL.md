---
name: groundskeeper-sessions
description: Use when a conversation must be found from a screenshot or project clue, its activity or status is unclear, a terminal has disappeared, an exact session needs checkpointing, renaming or restarting, a nudge is requested, or work is moving between agent applications.
---

# Groundskeeper Sessions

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
| S7 | Restart/resume | Exact conversation, account surface, workspace and requested model/effort verified where observable. Preserve a meaningful title or apply naming when requested or covered by a recorded preference. |
| S8 | Handoff | Existing native destination/provenance checked before any import or continuation. |

Use [native session procedures](references/native-sessions.md) for each route, capability and verification; use [handoff](references/handoff.md) when changing systems. Account changes use `groundskeeper-accounts`; requested Remote Control restoration uses `groundskeeper-connections`.

## Recovery checkpoint

Before a change that could end the executing session, write and read back this record in an existing task artifact:

- Target host/user/OS/shell, selected app/surface and original owner (app, IDE, foreground terminal or supervisor), native ID, cwd/worktree, activity and meaningful title.
- Requested account identity/surface and observed organization when relevant. Store no credentials.
- Prior viewer access as active, inactive, unknown or not applicable. Record its mapped session identity and title when known, and the user's requested restoration.
- Relevant settings and permission mode only. Distinguish requested, configured and served model/effort where applicable.
- Pending actions, known or unknown receipts, exact supported recovery route and relevant artifact pointers.

Read it back from a location reachable by the recovery executor and tell the user where it is before disruption. Preserve original history and workspace. An observation needs no checkpoint.

## Finish reconfiguration

Use the **Rename** check on the existing native session. Preserve the checkpointed meaningful title or the user's replacement. Derive a descriptive project/task title only when the user requested naming or a recorded preference covers it. Verify the local displayed title. If Rename is unavailable, report that result and preserve the session.

Check a viewer only when requested or within scope to restore previously observed active access. Map the viewer entry to the native ID before verifying its title. An inactive or absent viewer stays off in recovery. Unknown prior access gives no authority to enable it. Local name readback completes CLI-only naming. Report viewer title, connection and available history separately when applicable.

## Before session mutations

Resolve the exact target and require normal input focus for text or Enter, or the intended native control for a structured action. A permission, consent or quota dialog and uncertain focus block input. Prefer a state-setting control. Use a toggle only when its observed current state is opposite the requested state.

Prefer the original owner. To change owning surface, establish existing authorization, confirm the original stopped, and verify the destination route. Unknown activity blocks competing continuation. An empty background job list says nothing about an app, IDE or foreground owner.

Passively reconcile unknown launch, resume, import, rename, toggle or send receipts. Repeat only after establishing non-execution or a supported idempotent route. A blank or unchanged screen proves no failure.

## Status and messages

A status question is answered from native read-only records, process observations and timestamps. If those are inconclusive, report unknown. Sending a “status-only” prompt to another session is still a message: it needs an explicit send request. Do not send a probe to test recovery, quota, connectivity or child progress.

For an authorized nudge, submit the requested message once after the target and input checks. Use native readback to reconcile an unknown receipt.

## Verification and common mistakes

- Recheck current identity and activity before mutation; attach to a live original instead of creating a competing continuation.
- Check shared-login impact before relog/restart; preserve unrelated sessions. Existing authorization does not need to be requested again.
- Exact resume, terminal attachment, history import and forking have different effects. `--last` and directory-scoped `--continue` do not identify the requested conversation.
- For applicable settings, report three fields: `requested: model/effort; configured: model/effort or unknown; served: model/effort or unknown`. A rejected request establishes no configured or served setting. An unverified “Extra” mapping remains unresolved.
- An idle recovered parent does not establish that an unfinished child resumed. Delivery does not establish engineering completion.
- When a phone viewer is in scope, distinguish native history from phone history, with source and observation time.
