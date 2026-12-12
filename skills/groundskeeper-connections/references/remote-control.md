# Remote Control by surface

These are dated observations, not universal commands. Inspect the installed version and exact target before acting. Native help establishes capability; only actual output establishes success.

## Claude Desktop Code

A 2026-11-25 recovery selected the existing app-owned conversation and verified its native ID/worktree, then used `/remote-control` inside that session. The test did not record the Desktop version. The UI reported it turned on and the native process matched that conversation. Saved “enabled” metadata alone had not established an active process.

Check the session's [Environment switch](https://code.claude.com/docs/en/desktop) and the installed command's effect first. Desktop can handle automatic connections differently. Confirm exact target, normal control focus and the observed state before acting. An unknown receipt calls for passive reconciliation. After success, inspect current UI/process evidence without sending the command again. Do not replace the Desktop-owned session with a CLI resume, create a duplicate or edit metadata/worktree leases. Phone reachability and history were not verified by that recovery.

### After a Desktop update or restart

1. Read the account in Desktop's account menu. Match the expected email and,
   when relevant, organization. Only the account shown in Desktop can establish
   a mismatch with the expected owner. The accounts running Groundskeeper and
   the CLI can differ from that owner. If Desktop shows a sign-in screen or
   another account, report it and use the Accounts procedure within scope.
2. Match the conversation to its native session ID and worktree. Read its
   live connection indicator or the latest bridge state for its Remote Control
   ID since restart. A later disconnect supersedes an earlier connection.
   If the only evidence is a saved **on** setting or another session's event,
   report the target's connection as unknown and hold restoration until its
   own status is available. Verify ownership before reporting the host
   connection recovered. Phone access needs its own observation.
3. After an account switch, compare the checkpointed owner and organization
   with the exact session's current recorded owner and any bridge binding in
   scope. Use read-only native evidence. A Desktop sign-in confirms the app's
   account. A later session-owner or bridge record for another account or
   organization blocks re-enabling or retrying access until ownership is
   reconciled by a supported route. Preserve the native records and report
   the mismatch.
4. If restoration is authorized, ownership checks permit it, and the session
   is off, Desktop has offered
   **Share → Turn on Remote Control** while a question was pending. Desktop
   19.9903.1 also offered the **Environment → Remote Control** toggle in an
   idle session. Verify the title and folder in the confirmation, keep the
   requested visibility (**Private** for personal access), then repeat the
   connection check. Leave pending questions for their owner.
5. Map the **current** bridge to the original local session and owner again.
   In Desktop 19.9903.1, restoring access produced a new bridge ID for the
   same local UUID. A stale viewer tab can show archived history. If ownership
   matches, open the current entry in the owner's independently signed-in viewer
   and check for live Remote Control and a recognizable prior turn without
   sending input. Keep private links out of receipts. If the viewer is unavailable,
   report that gap and preserve a healthy connection.
6. If the new bridge belongs to another account or organization, **Private**
   cannot establish the intended person's access. In a separate run, Desktop
   showed the original account while the bridge still belonged to the second
   account after CLI resume. Turn off only the mismatched bridge started by
   this restoration. Verify its disconnect on that exact bridge, since the old
   tab cannot confirm it. Hold retries until ownership is reconciled.

## Source process and viewer

A separate recovery observed an exact background session come back with its original history. Its Desktop viewer was initially blank. Independently reloading the viewer showed that same history without a diagnostic message. The observation date and installed versions for this run are unknown. Verify source and viewer independently on the current target. Source recovery alone says nothing about viewer rendering, and Desktop history says nothing about phone history.

## Claude terminal sessions

If the exact terminal conversation is still running, first inspect its installed version's native in-session connection/status control for a supported in-place restore. Confirm current state, target and effect before acting. This reference supplies no universal terminal restore command. An unavailable control leaves restoration unresolved; it does not authorize restarting work.

When restart is within existing authority, use the session skill's **Restart/resume** procedure, routed from this skill's entry point, and **Exact Claude recovery** in its `references/native-sessions.md` for the canonical ownership, saved-options and empty-stdin procedure.

Live recovery retained the same conversation ID and original workspace; native logs reported RC active under the selected account. Verify those outcomes again for the current target. Requested/configured model and effort do not prove the served model. Background recovery does not prove terminal attachment or phone access; both remain unverified until observed.

`--resume <native-id> --remote-control` is interactive conversation resumption. The separate `remote-control --session-id <remote-id>` is server mode with different identifiers and semantics; it can create sessions. Neither is a passive status check.

Current [official RC documentation](https://code.claude.com/docs/en/remote-control) distinguishes Desktop/VS Code toggles from the terminal's connected-session status panel. A CLI instruction must not be transferred to Desktop without checking its effect. This documentation was checked on 2026-11-25; the specific background recipe above has separate dated local evidence.

## Codex and other surfaces

Inspected Codex CLI 0.171.0-alpha.13 help exposed remote-control start, stop and pair, without a status command. Do not invent `remote-control status`, start a server or pair merely to inspect state. Use current native app indicators or bounded process/log observations, preserving unknowns.

Cursor, Grok Bot and personal Muse do not gain a universal RC command from these examples. Use a supported selected-surface connection panel when available; otherwise the route is unknown. A connected browser bridge, extension login, native process and phone connection are independent observations.
