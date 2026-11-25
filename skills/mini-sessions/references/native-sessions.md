# Native session procedures

Use current native help/status/UI controls first. Help/version observations inspected Claude Code 2.1.332 and Codex CLI 0.171.0-alpha.13 in November 2026. The separate dated live recoveries did not record their CLI/Desktop versions. Verify capability on the selected installation; help establishes syntax, not successful recovery.

## Procedure reference

| Procedure | Entry route and capability | Exact target | Mutation | Verification |
| --- | --- | --- | --- | --- |
| Locate | Native session list/details; selected project metadata only when needed. Requires native read or bounded file read. | Host, application/surface, native ID and cwd/worktree; compare screenshot/title clues against candidates. | None. | State the matching provenance or remaining ambiguity. |
| Inspect activity | Native status/details; Claude `claude agents --json`; bounded process/log observation. Requires native read or execution. | Join native ID to current process and workspace; a PID alone can be reused. | None. | Separate recorded message state, live process, current work and responsiveness; timestamp evidence. |
| Recover terminal | Existing terminal/multiplexer inventory and installed attachment help. Requires terminal/UI access or execution. | Exact original process and pane/session. | Attach an existing process; do not silently restart it. | Observe the intended process/conversation in the attached terminal; otherwise attachment is unknown. |
| Checkpoint | Existing task artifact or conversation readable after disruption. Requires write/readback. | The source native ID and workspace. | Write only the minimal recovery record. | Read back all required fields, including the exact supported recovery route, before disruption. |
| Rename | Selected native session's Rename control. Requires native/UI mutation and readback. | Verify native ID before using the displayed title. | Rename that session. | Read the resulting title from the same session. CLI syntax is unavailable until established from current help. |
| Nudge | Normal native message input or a supported exact-target messaging route. Requires explicit send authority. | Exact conversation and confirmed normal input state. | One message. | Matching sent item/native receipt; unknown stays unknown. |
| Restart/resume | Installed native exact-ID resume/control. Requires process or app control. | Source ID, original cwd/worktree, intended credential surface and settings. | Stop only the selected process if required; resume once after confirmed exit. | Same native ID/workspace, current process, account surface and configured settings; distinguish any fork/copy. |
| Handoff | Native import/association route, described in [handoff](handoff.md). Requires native read plus the requested continuation capability. | Source provenance and any existing destination ID/workspace. | Only the requested native operation. | Destination identity, workspace and actually available history. |

## Exact Claude recovery

`claude --resume <native-conversation-id>` selects a conversation. `--continue` selects recent history in a directory. Inspect current `--help` before combining flags. First check whether the original instance is still active.

A dated test successfully restored one stopped terminal conversation using:

```sh
claude --bg --resume <native-conversation-id> --remote-control --model opus --effort xhigh
```

Run from its verified original workspace with the intended CLI identity. The test version is unrecorded; check the installed capabilities before using this recipe. It does not authorize starting a session during diagnosis. It establishes requested settings; verify configured settings and retain unknown served-model evidence. If output says it created a copy, report the changed identity.

Native background mode owns the surviving process. `claude attach <background-id>` is an advertised attachment route; it was not exercised in that recovery. Terminal attachment remains unverified: do not claim it exists or is absent without observing it. Never replace an existing Desktop-owned session with this terminal recipe.

Codex exact recovery uses its native session ID and supported workspace selection. `codex resume --last` is not an exact-ID substitute. Other applications' restart/attachment routes remain unknown until their current native controls are inspected.

## Shared-login and self-recovery effects

Inspect known active sessions sharing the credential within the selected scope. Report observed or unknown impact before changing it. Ask only if the effect exceeds existing authority. Never stop all provider processes. If the executor or user's access path may disappear, externalize the checkpoint and exact recovery steps first. Do not copy authentication material or rewrite native databases/worktree leases.
