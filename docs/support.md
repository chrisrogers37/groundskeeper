# Native acceptance

One local Claude CLI loading test is recorded below; no persistent installation
has been observed. Separate operator dogfood is recorded after the table. Parsing a manifest establishes
only a static packaging result. Installation, discovery,
invocation, file resolution and actual operation remain separate observations.
An observation becomes historical when the app version or package revision changes.
The Codex CLI and app share a packaging row below; qualification must name which
surface was tested and must not transfer acceptance between them.

| Surface/version | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Mini access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI 2.1.332 | Historical source 73df424b8d1e663d2fb887f8e59f60abb0b1095d, local implementation worktree via plugin-dir | Temporary process load only | All four names observed | unverified | Four native Skill calls succeeded | Full cleanup reference readback matches that commit | Read capability only; execution/app control untested | Designated fixture marker read | unavailable: runtime probes unqualified | 2026-11-25 23:24 UTC | Existing clauDNA hooks executed despite optional disable settings; ordinary test held. Later source edits require requalification. | Upstream installation is separate. | Private build receipt native-claude-named-b736a744.json and native-claude-readback-verification.json |
| Claude Desktop Code 7.37095.0 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Qualify the selected Desktop Code session independently. | Earlier session/account and Remote Control UI observations; no mini-ops invocation. | unverified |
| Codex CLI / Codex app 0.171.0-alpha.13 / 26.1117.41037 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | CLI and app each need their own evidence; neither is qualified. | Upstream manifest and local native capabilities inspected. Historical context only. | unverified |
| Cursor 3.31.15 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Hookless acceptance, helper access and duplicate-source precedence untested. | Native import settings and Claude transcript importer inspected. Historical context only. | unverified |
| Grok Bot 1.3.0 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | No upload authorized or performed; upload publishes to a team service. | Upstream Superpowers Connected with 14 skills; package parser inspected. Not mini-ops acceptance. | unverified |
| Muse personal app 13.1 (com.meta.endo) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Delivery and production pack untested; observed native Mac connection has no program runner. | One synthetic probe discovered by name, read its reference and one exact Mac file. Probe evidence only. | unverified |
| Muse Code (candidate; version unknown) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Not a v1 target; no Muse Code manifest. Separate from personal Muse. | Primary docs and upstream manifest inspected; no Muse CLI found on the observed Mac PATH. | unverified |

## Remote host reference extension, November 28, 2026

C3 now includes computer discovery through existing authorized access, with
Tailscale optional and capabilities checked for the requested operation. A focused
scope-reference baseline found this explicit entry absent; the updated reference
passed. Sixteen guided tabletop samples (seven discovery/reference, three routing,
six connection regressions) passed manual scoring with no exposed tools, MCP
servers, loaded skills or hook events. These are synthetic reference/routing
results, not installation or native remote-host qualification. See the
[design and validation record](designs/2026-11-28-remote-host-discovery.md).

The packaging validator passed. The 102-test suite had one failure in the existing
native cleanup positive-control test; an isolated retry reproduced it. A macOS
process with UID `-2` fails the unchanged process parser's unsigned-field check,
so it conservatively returns `unrecognized process output`. Cleanup source and
tests were unchanged from the pre-extension commit. The suite is not fully green,
and no cleanup acceptance follows from this extension. Installed copies and
exports have not been refreshed.

## Operator dogfood, November 26-27, 2026

An operator loaded the skill files directly from source
`0f2dcb39f81131bca9082340d596c6ee1bd5ccc8` and used native controls to switch
Claude Code 2.1.332, Claude Desktop 7.37095.0, the Claude website and Claude in
Chrome between existing subscription accounts. Each account surface was checked
separately. Two original conversations retained their IDs and workspaces; their
native logs reported Remote Control active under the selected account. Phone
access and history backfill remain unverified. This is direct-source procedure
evidence, not package installation or automatic discovery.

The run exposed two recovery defects: override flags could copy an existing
background job, and inherited script stdin could become a chat message. The
unintended duplicate was stopped and retained; the original conversations were
preserved. Recovery with saved options and empty stdin was observed, and a
contained reference test reproduced the old guidance's override error before
the corrected reference passed. The private receipts are
`mini-ops-login-switch-2026-11-26/OPERATION_RECEIPT.json` and
`mini-ops-login-switch-2026-11-27/OPERATION_RECEIPT.json`; they are not distributed
with the pack. No cleanup acceptance or universal application support follows
from these account/session operations.

For every later positive acceptance cell, name the exact source commit, installed
package source, observation time and ordinary evidence receipt. Record the app
version. Read a bundled reference from the installed copy and compare its content
hash with that file in the named source commit; a matching version label alone
cannot verify a copy. A matching hash establishes only the files read.

Mini access must distinguish file/environment reads, program execution and app or
browser control. Cleanup apply has its own status: ready, preview only or
unavailable, supported by real non-deleting probe qualification through that
runtime. A skill loading on a cloud host proves neither Mini access nor cleanup
readiness. Historical upstream or synthetic-probe evidence never fills a mini-ops
acceptance cell.
