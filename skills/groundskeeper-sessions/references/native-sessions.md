# Native session procedures

Use current native help/status/UI controls first. November 2026 help/version observations inspected Claude Code 2.1.332 and Codex CLI 0.171.0-alpha.13. The exact background recovery below recorded Claude Code 2.1.332; the title observation recorded Desktop 7.37095.0. Other historical recoveries have unrecorded versions where stated. Verify capability on the selected installation; help establishes syntax, not successful recovery.

## Procedure reference

| Procedure | Entry route and capability | Exact target | Mutation | Verification |
| --- | --- | --- | --- | --- |
| Locate | Native session list/details; selected project metadata only when needed. Requires native read or bounded file read. | Host, application/surface, native ID and cwd/worktree; compare screenshot/title clues against candidates. | None. | State the matching provenance or remaining ambiguity. |
| Inspect activity | Native status/details; Claude `claude agents --json`; bounded process/log observation. Requires native read or execution. | Join native ID to current process and workspace; a PID alone can be reused. | None. | Separate recorded message state, live process, current work and responsiveness; timestamp evidence. |
| Recover terminal | Existing terminal/multiplexer inventory and installed attachment help. Requires terminal/UI access or execution. | Exact original process and pane/session. | Attach an existing process; do not silently restart it. | Observe the intended process/conversation in the attached terminal; otherwise attachment is unknown. |
| Checkpoint | Existing durable task artifact, otherwise an identified durable note reachable after disruption. Requires write/readback. | The source native ID and workspace. | Write this skill's **Recovery checkpoint**. | Read back its required fields and exact supported recovery route before disruption. |
| Rename | Selected native session's Rename control. Requires native/UI mutation and readback. | Exact local native ID; map any in-scope viewer entry to it before acting. | Restore the intended descriptive title on that existing session. | Read the displayed title from the same native session. Verify a mapped viewer title separately only when in scope. CLI syntax is unavailable until established from current help. |
| Nudge | Normal native message input or a supported exact-target messaging route. Requires explicit send authority. | Exact conversation and confirmed normal input state. | One message. | Matching sent item/native receipt; unknown stays unknown. |
| Restart/resume | Installed native exact-ID resume/control. Requires process or app control. | Source ID, original cwd/worktree, intended credential surface and settings. | Stop only the selected process if required; resume once after confirmed exit. | Same native ID/workspace, current process, account surface and configured settings; distinguish any fork/copy. |
| Handoff | Native import/association route, described in [handoff](handoff.md). Requires native read plus the requested continuation capability. | Source provenance and any existing destination ID/workspace. | Only the requested native operation. | Destination identity, workspace and actually available history. |

## Open an existing Claude Desktop Code conversation (S1)

Use native computer control on the requested Mac with the existing Claude
Desktop sign-in. Verify any specified account or organization in the app
before selecting. Open **Code**, expand the intended project in the sidebar,
and find the conversation. Use native search or history if needed.

Match the project and title before selecting. Resolve duplicates with native
evidence such as the workspace path, date, or verified Desktop identifier.
Desktop route IDs, local transcript UUIDs, and Remote Control IDs belong to
distinct surfaces. Map them only when needed and supported by native evidence. If still ambiguous, report candidates and ask
for the missing clue before selecting.

Select the entry (or verify in place if already selected), then confirm the
main-pane title and project. Report host, app, project, title, and outcome,
with only the metadata needed to confirm selection. Verify process activity and
Remote Control viewer access separately when requested.

If the account or project differs, the conversation is missing, or native
control is unavailable, state the specific blocker and the verified manual
route when available. A metadata lookup can identify a candidate but does not
verify selection. Limit the action to native selection and readback. Use
separately authorized procedures for account changes, new sessions, process
resumes, messaging, imports, and Remote Control changes.

## Exact Claude recovery

`claude --resume <native-conversation-id>` selects a conversation. `--continue` selects recent history in a directory. Inspect current `--help` before combining flags.

Desktop's session list can be scoped to the signed-in account. If a conversation
disappears after an account change, compare Desktop's own account and organization
with the original owner. Prefer that owner's existing Desktop login and
**Code** search. Do not switch a shared login to search. In Desktop 19.9903.1,
**File → Close Session** left the worker and viewer live. Check the exact
worker before treating a closed tab as a stopped conversation.

Before running an exact resume:

1. Use the checkpoint or bounded native evidence to identify the original
   owner, organization, session ID and workspace. Compare any later owner
   recorded for the same session with the checkpoint. Missing required or
   conflicting evidence blocks a resume that must preserve ownership.
2. Check the CLI account and organization from the same login, profile and
   credential context that would launch it. GUI Terminal and SSH can report
   different saved logins for the same OS user. Recheck after any change.
3. If the identities differ, use the original owner's native surface or a
   supported sign-in route within existing authority, then recheck. For regular
   work in both accounts, keep their local histories in separate OS users or
   on separate computers. A git worktree alone does not separate those histories.
   Use a native status view or bounded metadata for inspection. Exact resume
   can open local history and write ownership before showing a prompt.

In a disposable macOS canary, Claude Desktop 19.9903.1 hid a Local session from
a second account. The transcript had bridge records for the original owner
and no local `session-owner` record before Claude Code 2.1.346 opened it under
the second account and appended a `session-owner` record for that organization.
The prompt described in the [Claude Code 2.1.339 release notes](https://code.claude.com/docs/en/changelog#2-1-339)
did not appear. The missing record is an observation, and the cause of the
missing prompt is unverified. In a disposable canary, stop an unexpected resume
without sending a message. Compare the exact session's owner against the
checkpoint, report any mutation, and hold the canary as failed. Preserve the
native records when ownership or recovery is unresolved. In that run, returning
Desktop to the original login and signing the CLI out left the conflicting
owner in place. Hold further resumes, task input and sharing on that session
until a supported route reconciles ownership. Report the conflict and next
unfinished step. If exact recovery is unavailable, a [note-only handoff](handoff.md)
requires a separate request and creates a different conversation.

An operator observed three choices when resuming another account's session.
Read the prompt on the installed version to confirm their scope.

- **Switch accounts** uses the owner's login. If a switch would disturb active
  work, leave the prompt pending. Use an already isolated, authorized login
  for that owner if available. Verify the native session ID and worktree.
- **Transfer this session** moves the conversation to the displayed destination
  account. This needs authorization for that specific transfer.
- **Always allow** changes access for future resumes. This needs explicit
  authorization for the persistent scope shown in the prompt.

Determine ownership and current activity before choosing any launch recipe. Prefer the original app, IDE, foreground terminal or background supervisor. Use a different surface only with existing authorization, confirmed original exit and a supported route. An empty background list does not establish that an app, IDE or foreground session stopped. Unknown activity or resume receipt blocks a competing launch pending passive reconciliation.

For an **existing background job**, first confirm that its native ID/workspace match, it is stopped, and its saved options contain the intended model, effort and Remote Control settings. Resume with its saved options:

```sh
claude --bg --resume <native-conversation-id> </dev/null
```

On Claude Code 2.1.332, adding override flags to an existing background job created a copy even when the original was stopped. The native output prescribed the no-override resume above; live recovery retained the original ID and saved settings. If saved settings differ from the request, inspect the installed native settings/restart controls before launching.

For a stopped original with **no background job**, launch in background only when authorized, supported and consistent with the ownership check. A November 2026 observation with Claude Code 2.1.332 used `claude --bg --resume <native-conversation-id> --remote-control --model opus --effort xhigh` from the original workspace and retained the native ID. Those flags describe that request. For the current session, derive settings and remote exposure from the checkpoint/request and installed help. Do not assume omitted flags preserve options. If readback shows a new copy, stop its work through the exact supported control and preserve the receipt and original history.

An unattended recovery must have empty stdin. The example's `</dev/null` is POSIX-shell syntax. For other runtimes establish the equivalent from their native capabilities. Claude can consume a wrapper script's inherited stdin as a user prompt. For Python orchestration, set `stdin=subprocess.DEVNULL` on the launch; `capture_output=True` only redirects output. Compare the last user-message timestamp before and after to detect an unintended message. If the user requested continuation, first verify recovery, then submit the next authorized task action through the verified native input if work is idle and needs it.

Run from the verified original workspace with the intended CLI identity. These November 2026 observations do not authorize starting a session during diagnosis. Verify current installed capabilities, configured settings and actual bridge state; retain unknown served-model evidence when no generation occurred. A resumed process may also receive pending native events, so empty stdin alone does not prove that work stayed idle.

Native background mode owns the surviving process. `claude attach <background-id>` is an advertised attachment route; it was not exercised in that recovery. Terminal attachment remains unverified: do not claim it exists or is absent without observing it. A surviving supervised process and an attached terminal are separate observations.

Codex exact recovery uses its native session ID and supported workspace selection. `codex resume --last` is not an exact-ID substitute. Other applications' restart/attachment routes remain unknown until their current native controls are inspected.

Use this skill's **Continue after a system, configuration or login change** for the full recovery and task continuation. Its **Recovery checkpoint**, **Before session mutations** and **Finish reconfiguration** cover shared-login impact, identity, launch context, recorded authority and completion checks.

## Titles after recovery

Claude's local CLI title and remote sidebar title can differ after account recovery. Identify the remote entry through its bridge ID/URL, not its generic title or position. On Desktop 7.37095.0, selecting the remote session's title exposed a **Session name** field; entering the intended name and saving with Return updated that entry's heading/sidebar and the local native session list without restarting it. Verify those results on the current installation. A launch flag such as `--name` is not a live Rename control; do not restart or submit a chat prompt to change an existing remote title. Checking the remote viewer does not prove the user's phone has refreshed.
