# Remote Control by surface

These are dated observations, not universal commands. Inspect the installed version and exact target before acting. Native help establishes capability; only actual output establishes success.

## Claude Desktop Code

A 2026-11-25 recovery selected the existing app-owned conversation and verified its native ID/worktree, then used `/remote-control` inside that session. The test did not record the Desktop version. The UI reported it turned on and the native process matched that conversation. Saved “enabled” metadata alone had not established an active process.

That Desktop command is a toggle. Confirm exact target, normal control focus and the observed state before acting. An unknown receipt calls for passive reconciliation. After success, inspect current UI/process evidence without sending the command again. Do not replace the Desktop-owned session with a CLI resume, create a duplicate or edit metadata/worktree leases. Phone reachability and history were not verified by that recovery.

## Source process and viewer

A separate recovery observed an exact background session come back with its original history. Its Desktop viewer was initially blank. Independently reloading the viewer showed that same history without a diagnostic message. The observation date and installed versions for this run are unknown. Verify source and viewer independently on the current target. Source recovery alone says nothing about viewer rendering, and Desktop history says nothing about phone history.

When checking a handoff, open the mapped conversation itself. On one signed-in
web viewer, **Connected** appeared in the list while the conversation required
**Sign in again to verify your device**. Follow the offered verification for the
same account. If the provider requires a personal challenge, hand that step to
the user and keep viewer access pending. Optional passkey enrollment can be
skipped. Look for the handoff message and Claude's reply in the conversation. Give the requester the ordinary
account-protected session link from that viewer. Keep sign-in and pairing links
out of the receipt. If the session says **Awaiting input**, inspect the specific
prompt and its scope before acting. A permission prompt can coexist with a
healthy connection.

## Claude terminal sessions

For an explicitly requested **fresh terminal** session, Claude Code 2.1.337
offered `claude --name "<title>" --remote-control "<title>"` from the intended
directory. Use current help, keep the process running, and verify the native
session ID, cwd and active Remote Control indicator. A session launched this
way stays CLI-owned even if Desktop can display it. For a Desktop-owned session,
start in Desktop's local Code view and use its session control above.

If the exact terminal conversation is still running, first inspect its installed version's native in-session connection/status control for a supported in-place restore. Confirm current state, target and effect before acting. This reference supplies no universal terminal restore command. An unavailable control leaves restoration unresolved; it does not authorize restarting work.

When restart is within existing authority, use the session skill's **Restart/resume** procedure, routed from this skill's entry point, and **Exact Claude recovery** in its `references/native-sessions.md` for the canonical ownership, saved-options and empty-stdin procedure.

Live recovery retained the same conversation ID and original workspace; native logs reported RC active under the selected account. Verify those outcomes again for the current target. Requested/configured model and effort do not prove the served model. Background recovery does not prove terminal attachment or phone access; both remain unverified until observed.

`--resume <native-id> --remote-control` is interactive conversation resumption. The separate `remote-control --session-id <remote-id>` is server mode with different identifiers and semantics; it can create sessions. Neither is a passive status check.

Current [official RC documentation](https://code.claude.com/docs/en/remote-control) distinguishes Desktop/VS Code toggles from the terminal's connected-session status panel. A CLI instruction must not be transferred to Desktop without checking its effect. This documentation was checked on 2026-11-25; the specific background recipe above has separate dated local evidence.

## Codex and other surfaces

Inspected Codex CLI 0.171.0-alpha.13 help exposed remote-control start, stop and pair, without a status command. Do not invent `remote-control status`, start a server or pair merely to inspect state. Use current native app indicators or bounded process/log observations, preserving unknowns.

Cursor, Grok Bot and personal Muse do not gain a universal RC command from these examples. Use a supported selected-surface connection panel when available; otherwise the route is unknown. A connected browser bridge, extension login, native process and phone connection are independent observations.
