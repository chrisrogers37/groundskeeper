# Native acceptance

Earlier Groundskeeper 0.2.0 source revisions had a temporary Claude CLI load and
separate Linux cleanup tests. Those receipts are historical: the revised skills
and helper require fresh qualification before any current acceptance claim.
The table separates
discovery, invocation, supporting-file resolution and operation outcomes by
controller surface and runtime. Record the exact app version and source commit
for each observation. A temporary process load and a persistent installation
have separate results.

| Surface/version | Controller/runtime OS | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Target access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI 2.1.332, Sonnet 5.5 (historical) | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `9e78204136084bb9cc317a00c46b142fb3a3ca5b` via ephemeral `--plugin-dir` | Temporary process load only | All four names observed | Hosts skill observed | Four named native Skill calls, plus hosts in the ordinary-wording session | Complete cleanup reference matched source bytes in both sessions | Read and Skill only | Designated disposable fixture marker read in both sessions | Unavailable in this restricted CLI session | 2026-11-29 23:23:29 UTC | No MCP or hook events observed. Other ordinary-wording routes unverified. Later payload changes require fresh qualification. | Earlier historical CLI row below. | Private receipt `native-readback-final-fix-verification.json` |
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

## Historical Groundskeeper 0.2.0 qualification

### Session-local Claude CLI load

The named session invoked `groundskeeper-accounts`, `groundskeeper-sessions`,
`groundskeeper-connections` and `groundskeeper-hosts` through native Skill
calls. A separate fresh session invoked `groundskeeper-hosts` from ordinary
storage-inspection wording. Each session used native Read on the designated
disposable marker and the complete bundled cleanup reference. The reference
SHA-256 in both sessions was
`5bae373c5ad5350db5f6f2405a5bc535ba346199922d9729e2fa48b661702442`,
matching the exact source commit. The receipt recorded the named and ordinary
observations at 2026-11-29 23:23:29.259479 UTC and 23:23:29.271645 UTC,
respectively.

The artifact source exercised by this receipt was
`9e78204136084bb9cc317a00c46b142fb3a3ca5b`. The earlier
`native-readback-verification.json` receipt covered
`57686c00d697f4894585276f9b3dba42b6490153`. The native package payload at
`2005c1005c58e4f361dec25fe3a3cc76f5cbf358` was verified byte-identical.
That revision changed the validator and its packaging tests.

### Read-only remote host inspection and cleanup QA

On November 29, 2026, a Codex controller on macOS 26.1 arm64 used an existing
authorized SSH route for source-guided H1 inspection on Linux 6.12.75 aarch64.
The inspection checked the target user and home, observed the active SSH service
and read available space on the selected home filesystem. This operation used
read-only native commands. The private `qualification-context.json` receipt
was recorded at 23:03:35.729305 UTC, with the command observation in the parent
session.

A separate SSH-driven native Python run exercised the helper from the same
artifact source on Linux 6.12.75 aarch64, Python 3.11.2, lsof 4.95.0 and local
ext4. The private `linux-native-final-fix.json` receipt was recorded at
2026-11-29 23:23:30.448176 UTC. Remote hash readback matched the source bytes
for `skills/groundskeeper-hosts/scripts/cleanup.py` and `tests/test_cleanup.py`.
The run used private user, PID, network and mount namespaces with a disposable
chroot, without sudo. This was test infrastructure. In the
ordinary target namespace, lsof emitted Docker mount warnings and the helper
retained its refusal.

The native Linux cleanup suite passed 60 of 60 tests. The foreign-owned sticky
directory regression used injected ownership for the selected parent and a
nested directory. The earlier `linux-native-final.json` receipt recorded 59 of
59 passing on source `57686c00d697f4894585276f9b3dba42b6490153`. In the disposable apply
case, real lsof and ps probes observed an independent same-user control before
apply. Apply deleted the stale fixture and preserved the entry with a held
file and cwd, the recent entry and both same-device file and directory mount
entries. The outside sentinel retained its bytes and mode. Native ext4
GETFLAGS reads were exercised. Setting actual immutable or append-only flags
was unrun because it required privilege. At that historical revision, injected
tests exercised a BSD `st_flags` value and unavailable Linux attribute reads;
they did not exercise Linux immutable/append-only ioctl values. Those results
must not be described as native flag-setting acceptance.

Linux cleanup requires the runtime qualification gate and a stable local ext4
mount/process view. This historical run exercised only the recorded isolated
fixture conditions. Visibility inside its private PID namespace establishes no
visibility of possible holders outside it, and does not qualify ordinary-host
apply or the revised helper. Installed Codex, Grok Bot, Muse and desktop app
acceptance remain unverified. Windows deletion is unsupported and refused;
Windows exporter execution remains unqualified.

### Managed copy inventory

The bounded read-only inventory refresh at 2026-11-29 23:10:42.421317 UTC
checked the former and current bare and catalog-qualified package IDs from the
[migration mapping](install.md#historical-migration-from-mini-ops) against Claude
installed-plugin registry keys and Codex plugin configuration keys. It checked
all eight hyphenated skill names from that mapping against three known linked
skill roots. No matches were found. The exact identifiers and results are in
`qualification-context.json` under `inventory_exact_refresh`. Other managers
and export destinations remain unknown and were preserved. No persistent install,
replacement, retirement or export delivery was performed. Private project and
app-state protection migration was unrun because no installed helper was
replaced.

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
