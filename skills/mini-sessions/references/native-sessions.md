# Native session procedures

Use current native help/status/UI controls first. Help/version observations inspected Claude Code 2.1.332 and Codex CLI 0.171.0-alpha.13 in November 2026. The separate dated live recoveries did not record their CLI/Desktop versions. Verify capability on the selected installation; help establishes syntax, not successful recovery.

## Procedure reference

| Procedure | Entry route and capability | Exact target | Mutation | Verification |
| --- | --- | --- | --- | --- |
| Locate | Native session list/details; selected project metadata only when needed. Requires native read or bounded file read. | Host, application/surface, native ID and cwd/worktree; compare screenshot/title clues against candidates. | None. | State the matching provenance or remaining ambiguity. |
| Inspect activity | Native status/details; Claude `claude agents --json`; bounded process/log observation. Requires native read or execution. | Join native ID to current process and workspace; a PID alone can be reused. | None. | Separate recorded message state, live process, current work and responsiveness; timestamp evidence. |
| Recover terminal | Existing terminal/multiplexer inventory and installed attachment help. Requires terminal/UI access or execution. | Exact original process and pane/session. | Attach an existing process; do not silently restart it. | Observe the intended process/conversation in the attached terminal; otherwise attachment is unknown. |
| Checkpoint | Existing task artifact or conversation readable after disruption. Requires write/readback. | The source native ID and workspace. | Write only the minimal recovery record. | Read back all required fields, including the exact supported recovery route, before disruption. |
| Rename | Selected native session's Rename control. Requires native/UI mutation and readback. | Join the local native ID to the remote entry/URL before using its displayed title. | Restore the intended descriptive title on that existing session. | Read the title from the same entry's heading/sidebar; record local and remote names separately. CLI syntax is unavailable until established from current help. |
| Nudge | Normal native message input or a supported exact-target messaging route. Requires explicit send authority. | Exact conversation and confirmed normal input state. | One message. | Matching sent item/native receipt; unknown stays unknown. |
| Restart/resume | Installed native exact-ID resume/control. Requires process or app control. | Source ID, original cwd/worktree, intended credential surface and settings. | Stop only the selected process if required; resume once after confirmed exit. | Same native ID/workspace, current process, account surface and configured settings; distinguish any fork/copy. |
| Handoff | Native import/association route, described in [handoff](handoff.md). Requires native read plus the requested continuation capability. | Source provenance and any existing destination ID/workspace. | Only the requested native operation. | Destination identity, workspace and actually available history. |

## Exact Claude recovery

`claude --resume <native-conversation-id>` selects a conversation. `--continue` selects recent history in a directory. Inspect current `--help` before combining flags. First check whether the original instance is still active.

For an **existing background job**, first confirm that its native ID/workspace match, it is stopped, and its saved options contain the intended model, effort and Remote Control settings. Resume with its saved options:

```sh
claude --bg --resume <native-conversation-id> </dev/null
```

On Claude Code 2.1.332, adding override flags to an existing background job created a copy even when the original was stopped. The native output prescribed the no-override resume above; live recovery retained the original ID and saved settings. If saved settings differ from the request, inspect the installed native settings/restart controls before launching.

If **no background job exists** for the stopped conversation, a separate 2.1.332 recovery retained its native ID using `claude --bg --resume <native-conversation-id> --remote-control --model opus --effort xhigh` from the original workspace. Supply empty stdin as above. These routes are conditional, not interchangeable. Inspect the result for a changed ID; stop an unintended new copy before work, preserve its receipt, and keep the original history/workspace.

An unattended recovery must have empty stdin. Claude can consume a wrapper script's inherited stdin as a user prompt. For Python orchestration, set `stdin=subprocess.DEVNULL` on the launch; `capture_output=True` only redirects output. Compare the last user-message timestamp before and after to detect an unintended message. An explicit work-message request is a separate operation.

Run from the verified original workspace with the intended CLI identity. These November 2026 observations do not authorize starting a session during diagnosis. Verify current installed capabilities, configured settings and actual bridge state; retain unknown served-model evidence when no generation occurred. A resumed process may also receive pending native events, so empty stdin alone does not prove that work stayed idle.

Native background mode owns the surviving process. `claude attach <background-id>` is an advertised attachment route; it was not exercised in that recovery. Terminal attachment remains unverified: do not claim it exists or is absent without observing it. Keep a Desktop-owned conversation on Desktop. If the user explicitly authorizes a temporary CLI continuation, verify that the Desktop instance is stopped and preserve the same native ID and worktree; existing authorization need not be requested again.

Codex exact recovery uses its native session ID and supported workspace selection. `codex resume --last` is not an exact-ID substitute. Other applications' restart/attachment routes remain unknown until their current native controls are inspected.

## Shared-login and self-recovery effects

Inspect known active sessions sharing the credential within the selected scope. Report observed or unknown impact before changing it. Ask only if the effect exceeds existing authority. Never stop all provider processes. If the executor or user's access path may disappear, externalize the checkpoint and exact recovery steps first. Do not copy authentication material or rewrite native databases/worktree leases.

## Titles after recovery

Claude's local CLI title and remote sidebar title can differ after account recovery. Identify the remote entry through its bridge ID/URL, not its generic title or position. On Desktop 7.37095.0, selecting the remote session's title exposed a **Session name** field; entering the intended name and saving with Return updated that entry's heading/sidebar and the local native session list without restarting it. Verify those results on the current installation. A launch flag such as `--name` is not a live Rename control; do not restart or submit a chat prompt to change an existing remote title. Checking the remote viewer does not prove the user's phone has refreshed.
