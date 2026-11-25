# Remote Control by surface

These are dated observations, not universal commands. Inspect the installed version and exact target before acting. Native help establishes capability; only actual output establishes success.

## Claude Desktop Code

A 2026-11-25 recovery selected the existing app-owned conversation and verified its native ID/worktree, then used `/remote-control` inside that session. The test did not record the Desktop version. The UI reported it turned on and the native process matched that conversation. Saved “enabled” metadata alone had not established an active process.

That Desktop command is a toggle: repeating it can disconnect the session. After success, inspect current UI/process evidence without sending the command again. Do not replace the Desktop-owned session with a CLI resume, create a duplicate or edit metadata/worktree leases. Phone reachability and history were not verified by that recovery.

## Claude terminal sessions

In a dated local test whose CLI version was not recorded, one stopped conversation was recovered from its original workspace with its intended CLI account using:

```sh
claude --bg --resume <native-conversation-id> --remote-control --model opus --effort xhigh
```

The same conversation ID and a surviving native background process were observed; its log reported RC active. First establish that the original is not running. A command that reports a copy/fork must be reported as such. Requested/configured model and effort do not prove the served model. Background recovery does not prove terminal attachment; attachment remains unverified until observed.

`--resume <native-id> --remote-control` is interactive conversation resumption. The separate `remote-control --session-id <remote-id>` is server mode with different identifiers and semantics; it can create sessions. Neither is a passive status check.

Current [official RC documentation](https://code.claude.com/docs/en/remote-control) distinguishes Desktop/VS Code toggles from the terminal's connected-session status panel. A CLI instruction must not be transferred to Desktop without checking its effect. This documentation was checked on 2026-11-25; the specific background recipe above has separate dated local evidence.

## Codex and other surfaces

Inspected Codex CLI 0.171.0-alpha.13 help exposed remote-control start, stop and pair, without a status command. Do not invent `remote-control status`, start a server or pair merely to inspect state. Use current native app indicators or bounded process/log observations, preserving unknowns.

Cursor, Grok Bot and personal Muse do not gain a universal RC command from these examples. Use a supported selected-surface connection panel when available; otherwise the route is unknown. A connected browser bridge, extension login, native process and phone connection are independent observations.
