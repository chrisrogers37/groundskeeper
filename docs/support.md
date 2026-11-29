# Native acceptance

Groundskeeper 0.2.0 begins with unverified native IDs. The table separates
discovery, invocation, supporting-file resolution and operation outcomes by
controller surface and runtime. Record the exact app version and source commit
for each observation. A temporary process load and a persistent installation
have separate results.

| Surface/version | Controller/runtime OS | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Target access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Qualify Groundskeeper in a fresh plug-in session. | Mini Ops loading is recorded separately. | unverified |
| Historical Claude Code CLI 2.1.332 | macOS | Historical source 73df424b8d1e663d2fb887f8e59f60abb0b1095d, local implementation worktree via plugin-dir (Mini Ops 0.1.0) | Temporary process load only | All four names observed | unverified | Four native Skill calls succeeded | Full cleanup reference readback matches that commit | Read capability only; execution/app control untested | Designated fixture marker read | unavailable: runtime probes unqualified | 2026-11-25 23:24 UTC | Existing clauDNA hooks executed despite optional disable settings; ordinary test held. Later source edits require requalification. | Upstream installation is separate. | Private build receipt native-claude-named-b736a744.json and native-claude-readback-verification.json |
| Claude Desktop Code 7.37095.0 | macOS (earlier observations) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Qualify the selected Desktop Code session independently. | Earlier session/account and Remote Control UI observations; no package invocation. | unverified |
| Codex CLI 0.171.0-alpha.13 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | CLI and app each need their own evidence; neither is qualified. | Upstream manifest and local native capabilities inspected. Historical context only. | unverified |
| Codex app 26.1117.41037 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | CLI and app each need their own evidence; neither is qualified. | Upstream manifest and local native capabilities inspected. Historical context only. | unverified |
| Cursor 3.31.15 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Hookless acceptance, helper access and duplicate-source precedence untested. | Native import settings and Claude transcript importer inspected. Historical context only. | unverified |
| Grok Bot 1.3.0 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | No upload authorized or performed; upload publishes to a team service. | Upstream Superpowers Connected with 14 skills; package parser inspected. | unverified |
| Muse personal app 13.1 (com.meta.endo) | Linux runtime (synthetic probe) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Delivery and production pack untested; observed native Mac connection has no program runner. | One synthetic probe discovered by name, read its reference and one exact Mac file. Probe evidence only. | unverified |
| Muse Code (candidate; version unknown) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Not a v1 target; no Muse Code manifest. Separate from personal Muse. | Primary docs and upstream manifest inspected; no Muse CLI found on the observed Mac PATH. | unverified |

Target access records file or environment reads, program execution and app or
browser control separately. Each operation record identifies the controller
app and runtime OS, target OS and surface, procedure, route and capabilities,
result and remaining unknowns, source commit, package version, time and receipt.
Cleanup apply requires separate non-deleting probe qualification through the
actual runtime. Verify bundled file resolution by comparing the complete bytes
or hash of a read from the installed copy with the exact source commit.

## Historical operations

### Remote-host discovery, November 28, 2026

C3 reference and routing were assessed on the Mini Ops 0.1.0 extension on
November 28, 2026. The extension source is
`17e032d524911bcd59fa030ec460a41979aa906c`. The controller was a tool-free
tabletop harness with unrecorded runtime OS. Target OS and app surfaces were
synthetic and no native route was exercised. The design record is the receipt.

Remote-host discovery uses existing authorized access, with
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

### Operator dogfood, November 26-27, 2026

For A3 account switching and S7 session recovery, the controller was a macOS
operator through native UI and CLI controls. The target surfaces were on that
Mac and in its browser. The package was Mini Ops 0.1.0.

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
