---
name: groundskeeper-sessions
description: Use when a session batch needs a launch readiness or permission check, repeated approval prompts block work, a conversation must be found from a screenshot or project clue, an existing conversation needs opening in Claude Desktop Code, its activity or status is unclear, a terminal has disappeared, an exact session needs checkpointing, renaming or restarting, pending work must continue after a system, configuration or login change, a nudge is requested, or work is moving between agent applications.
---

# Groundskeeper Sessions

Recover the native conversation and its workspace. Titles are clues; native identity and current activity decide the next action.

## Procedures

| ID | Procedure | Result |
| --- | --- | --- |
| S1 | Locate | Exact host, surface, native ID and workspace, or unresolved candidates. When requested, select the existing Claude Desktop Code conversation and verify it in the app. |
| S2 | Inspect activity | Recorded conversation state, process state and responsiveness reported separately. For proposed sessions, inspect [batch launch readiness](references/launch-readiness.md). |
| S3 | Recover a terminal | Verified attachment to the existing process, or a stated limitation. |
| S4 | Checkpoint | Minimal recovery information saved outside a session that will be disrupted. |
| S5 | Rename | Supported native Rename control and displayed-title readback. |
| S6 | Nudge | One authorized message with an observed or unknown delivery receipt. |
| S7 | Restart/resume | Recover the exact conversation, workspace and intended identity after interruption or reconfiguration. When continuation is requested, carry on the pending task and verify its progress. |
| S8 | Handoff | Existing native destination/provenance checked before any import or continuation. |

Use [native session procedures](references/native-sessions.md) for each route, capability and verification; use [handoff](references/handoff.md) when changing systems. Account changes use `groundskeeper-accounts`; requested Remote Control restoration uses `groundskeeper-connections`.

## Before launching a batch (S2)

Read the [launch readiness guide](references/launch-readiness.md). Report what
can proceed and which operations must wait. Include the target, requested and
effective permissions, unknowns, dated evidence and the specific owner action.
Use `groundskeeper-hosts` H1 for permitted passive resource readings. For a
staged plan, group repeated blockers by affected session and name the first
representative and stop conditions. This check never launches a session or
requests approval.

## Continue after a system, configuration or login change

1. **Check what already happened.** Match the affected app, process and workspace to the checkpoint. Read the effective version, setting or login on that surface. If the change is already in effect, go straight to verifying the original session. A controller update or loss of screen sharing alone says nothing about the target's login or restart.
2. **Make only the remaining change.** Check shared impact and use supported in-place controls when possible. Before interruption, save and read back a [recovery checkpoint](#recovery-checkpoint). Identify who can finish any required sign-in and recover the session after exit. If a restart is required, stop only the affected process and confirm exit before reopening. Hand off user-only prompts, then verify the result on the affected surface.
3. **Verify the original session.** Match the original account and organization in the actual launch context before resuming. If another login was needed temporarily, restore the authorized owner first. Hold dependent actions on conflicting ownership or unknown activity. Use the existing session in place when available. Otherwise reopen the exact native ID in its original workspace. Check history, applied settings, title and connections under [Finish reconfiguration](#finish-reconfiguration).
4. **Continue only when requested.** Reconcile the last completed step and pending receipts with the live history. Within the recovered conversation, use the current turn to do the next unfinished task directly. When operating another session, observe work already underway or, if idle and awaiting input, use **Nudge** once for the next authorized step. Verify the task result separately from message delivery. A request just to reopen or restore access leaves the session ready for input.

## Recovery checkpoint

Before a change that could end or disrupt a target session or the executor, use an existing durable task artifact when available. Otherwise write a plain durable note at an explicitly identified location reachable by the recovery executor after disruption. Read back this required record; write `unknown` for an unobserved field and omit only inapplicable fields:

- Target host/user/OS/shell, selected app/surface and original owner (app, IDE, foreground terminal or supervisor), native ID, cwd/worktree, activity and meaningful title.
- Observed pre-change and requested account and organization, with surface/profile, source and observation time. Keep the checkpointed session owner, any later owner recorded for that exact session, and the account verified for a live process as separate observations.
- Nondefault profile/config home and how it is selected. Record relevant credential-source override names and presence only, never values or credential material.
- Supported sign-in route and executor, including any user-only interaction; exact supported recovery command/control and who can execute it after disruption.
- Existing authorized actions and explicit limits, including whether restoring the prior account is covered. Carry that authority forward without expanding it.
- Prior Remote Control enabled state as on, off or unknown, with source and observation time. Separately record verified viewer access as active, inactive, unknown or not applicable, its mapped session identity/title when known, and requested restoration.
- Relevant settings and permission mode only. Record the setting's scope, prior value and requested value when changing configuration. Distinguish requested, configured and served model/effort where applicable.
- Current goal, last verified task result, next unfinished action, pending approvals or child work, known or unknown receipts and relevant artifact pointers. Preserve unknown receipts without replay.

Tell the user the reachable location before disruption. Hold the disruptive change if the checkpoint cannot be read back or the exact recovery route is unresolved. Preserve original history and workspace; no checkpoint registry is needed. An observation needs no checkpoint.

## Finish reconfiguration

Report the outcome against the checkpoint: requested versus observed identity for the selected surface/profile; stored login and verified live-process account separately; same native ID, original workspace and history; relevant requested/configured/served settings; remaining unknowns and pending receipts. A stored login change does not establish that an existing process picked it up. Inspect current native behavior before deciding whether a restart is required, and perform it only within existing authority.

On failed sign-in or an identity mismatch, hold dependent recovery/work and report the requested and observed identities, failed step and reachable checkpoint. Restore the prior account only when existing authority covers that action and its supported route is established. Never replay an unknown action receipt as recovery.

Use the **Rename** check on the existing native session. Preserve the checkpointed meaningful title or the user's replacement. Derive a descriptive project/task title only when the user requested naming or a recorded preference covers it. Verify the local displayed title. If Rename is unavailable, report that result and preserve the session.

Restore observed prior Remote Control **on** when existing recovery authority and the Connections ownership checks allow it, even if prior viewer access was unverified. Prior **off** or **unknown** gives no authority to enable it; new exposure requires an explicit request. Preserve the recorded sharing limits. Verify restored enabled state separately from actual viewer access.

Check a viewer when requested or within the authorized restoration scope. Map its entry to the native ID before verifying its title. Local name readback completes CLI-only naming. Report viewer title, connection and available history separately when applicable; absent readback remains unknown.

Report session recovery, viewer access and task progress separately. A missing viewer check need not block authorized local work in a verified session unless the task depends on that check. Preserve unknown receipts without replay.

## Before session mutations

Resolve the exact target and require normal input focus for text or Enter, or the intended native control for a structured action. A permission, consent or quota dialog and uncertain focus block input. Prefer a state-setting control. Use a toggle only when its observed current state is opposite the requested state.

Prefer the original owner. To change owning surface, establish existing authorization, confirm the original stopped, and verify the destination route. Unknown activity blocks competing continuation. An empty background job list says nothing about an app, IDE or foreground owner.

Before a Claude exact resume, match the original session owner to the account and organization in the actual launch context. A mismatch or missing required identity evidence blocks the launch. Use native lookup for inspection, and read the [exact Claude recovery procedure](references/native-sessions.md#exact-claude-recovery) before proceeding.

Inspect known shared-login impact within scope before relog/restart; preserve unrelated sessions and ask only if the effect exceeds existing authority. Never stop all provider processes, copy credentials or rewrite native databases/worktree leases.

Passively reconcile unknown launch, resume, import, rename, toggle or send receipts. Repeat only after establishing non-execution or a supported idempotent route. A blank or unchanged screen proves no failure.

## Status and messages

A status question is answered from native read-only records, process observations and timestamps. If those are inconclusive, report unknown. Sending a “status-only” prompt to another session is still a message: it needs an explicit send request. Do not send a probe to test recovery, quota, connectivity or child progress.

For an authorized nudge or continuation that needs input, submit the requested message or minimal next-task instruction once after the target and input checks. A request to continue an identified pending task supplies authority for that task input. Use native readback to reconcile an unknown receipt.

## Verification and common mistakes

- Recheck current identity and activity before mutation; attach to a live original instead of creating a competing continuation.
- Check shared-login impact before relog/restart; preserve unrelated sessions. Existing authorization does not need to be requested again.
- Exact resume, terminal attachment, history import and forking have different effects. `--last` and directory-scoped `--continue` do not identify the requested conversation.
- For applicable settings, report three fields: `requested: model/effort; configured: model/effort or unknown; served: model/effort or unknown`. A rejected request establishes no configured or served setting. An unverified “Extra” mapping remains unresolved.
- An idle recovered parent does not establish that an unfinished child resumed. Delivery does not establish engineering completion.
- When a phone viewer is in scope, distinguish native history from phone history, with source and observation time.
