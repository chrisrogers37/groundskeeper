# Native acceptance

Groundskeeper 0.2.0 has a verified temporary Claude CLI load, Claude Code and
Codex CLI manager lifecycles, and separate cleanup test evidence. Each receipt
names its tested source revision and scope. The test installations were removed.
Export delivery remains unverified.

| Surface/version | Controller/runtime OS | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Target access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI 2.1.332, Sonnet 5.5 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `f26ba9632131e4dd811436ba483d4ee3aa0c5043`, isolated manager and temporary `--plugin-dir` | Installed, updated and removed in isolated user scope | All four skills in native manager and temporary load | Hosts skill in temporary load | Four named calls and separate ordinary-wording hosts call in temporary load | Installed cache matched source. Complete native Read matched source in both temporary runs. | Read and Skill in temporary load | Disposable marker read in both temporary runs | unverified | 2026-11-30 02:05 UTC | Isolated manager auth unavailable. Model invocation used the temporary load. | Prior temporary readback below. | Private receipts `reports/lifecycle.md`, `claude-temporary-current/verification.json` |
| Claude Desktop Code 7.37095.0 | macOS (earlier observations) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Qualify the selected Desktop Code session independently. | Earlier session/account and Remote Control UI observations; no package invocation. | unverified |
| Codex CLI 0.171.0-alpha.13.2 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `f26ba9632131e4dd811436ba483d4ee3aa0c5043` through a local Git checkout | Installed, updated and removed in the user manager | Four plugin-qualified names in model-free prompt input | unverified | No model call | Installed cache cleanup reference matched source bytes | unverified | unverified | unverified | 2026-11-30 02:00 UTC | Exact plugin and catalog removed. User configuration returned to its original bytes. | Upstream manifest and local capabilities only. | Private receipt `reports/lifecycle.md` |
| Codex app 26.1117.41037 | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Requires separate Codex app acceptance. | Upstream manifest and local native capabilities inspected. Historical context only. | unverified |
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

## Release candidate evidence

The native CLI manager receipts pin the 0.2.0 payload to
`f26ba9632131e4dd811436ba483d4ee3aa0c5043`. Subsequent documentation and CI
changes retain that skill and helper payload. Both managers moved from a
synthetic 0.1.9 fixture to the pinned 0.2.0 candidate, with one enabled record
after repeating the initial install. The 0.2.0 installed cleanup reference in
each cache matched SHA-256
`0d71a089d60f6e40ff18b3107c21933550143968153dc15dfc01a1b94202bf71`.

Claude used a fresh isolated configuration, a local archive and targeted native
marketplace and plugin update commands. The Codex local catalog resolved its
plugin source as Git. Installation succeeded from a Git checkout after the
archive-only attempt refused. Repeating add after moving the local source path
to the pinned candidate advanced the enabled version and reference bytes. Native
removal cleared the test records in each manager. Codex also removed the plugin
cache and restored the exact user config bytes. The receipt records the remaining
empty Codex catalog directory and inactive Claude fixture caches.

Two fresh restricted Claude Code processes loaded that same payload temporarily
with `--plugin-dir` using `claude-sonnet-5-5`. The named run invoked all four
skills. The ordinary disk and service wording invoked the hosts skill. Both
read the complete bundled cleanup reference and disposable marker with exact
byte parity. Only Read and Skill were available, with zero MCP servers and
zero hook events. This observation covers the temporary load. Model invocation
from the isolated installation remains unverified.

Hosted CI on that commit passed all 11 jobs. With Python 3.15.2, the macOS 15.8.2
arm64 suite recorded 161 passes and one Linux-only skip. The Ubuntu 24.04.5 x64
suite recorded 156 passes and six platform or filesystem skips. The separate
required native jobs passed seven macOS checks and two Linux checks, with zero
skips. Those observations apply to the hosted runners. The ordinary Linux host
refusal below still applies to its recorded runtime. [Hosted CI run](https://github.com/chrisrogers37/groundskeeper/actions/runs/46338129332)

## Earlier verification, November 29, 2026 ET

### Temporary Claude CLI load and reference readback

The named session invoked all four skills through native Skill calls. A fresh
ordinary-wording session invoked `groundskeeper-hosts`. Both read the designated
disposable marker and the complete cleanup reference. At source
`5ad97b0700a7eea3329c585ae229054f1e0307a3`, that reference's SHA-256 is
`8c10d23011d0e45fc5d060ee28c4b7b9356d6f53df758f6d0ee57e1fbbf1c1f8`;
both native readbacks matched. The private
`native-readback-final-verification.json` receipt records the observations at
2026-11-30 01:22:36.778023 and 01:22:36.778343 UTC, with no hook events.

This source pins the earlier skill and helper payload for those receipts. A
changed payload requires fresh qualification.
A version label alone establishes no parity. This temporary load proves no cleanup
execution, Desktop/Codex/Cursor/Grok/Muse acceptance or persistent install.

### Reference cases and mechanical checks

Two fresh, tool-free follow-up responses retrieved the previously missing
contracts: checkpointing a disrupted target even when the executor survives,
separate Remote Control enabled state and viewer access, carried-forward
authority/limits, restoration of observed prior on, unique qualification fixtures,
and source/destination history comparison with an authorized missing-context note.
Private `followup-scenarios/*-revised-guide.json` receipts are timestamped
2026-11-30 01:22:04.861446 and 01:22:23.024898 UTC. Frozen-source no-guide and
old-guide controls are retained. These are bounded reference checks, not a
statistical safety estimate or native account/session operation evidence.

The integrated macOS suite on the same final source ran 146 tests: 145 passed
and one Linux-only test skipped (`checks/integrated-closure-tests.txt`,
13.384 seconds). Native Darwin filesystem fixtures set `uchg` and `uappnd` on
disposable descendant symlinks, observed native unlink refusal, and verified
whole-candidate preservation; their activity/volume inputs were injected.
Native ACL checks and injected permission/process cases retain their own scope.

The shipped non-deleting interface is exercised through `main()` with a disposable
passwd home, including assertions that control PID/path reach the probe instance.
Native held-file/cwd tests pass paths through stdin so command arguments cannot
mask a broken lsof decision. Injected tests independently require lsof activity,
refuse empty/wrong-PID/wrong-path positive controls and accept matching records,
and preserve stale files inserted after preview and changed protected identities.
In-memory mutations removing each of those four guards caused assertion failures
without unrelated errors (`cleanup-evidence-mutations.json`); dropping either CLI
control argument was likewise detected (`cleanup-control-wiring-mutations.json`).
These focused mutations establish test sensitivity to those guards, not complete
safety. No result claims the literal full home qualification recipe ran in an
installed app.

### Linux cleanup evidence and ordinary-host refusal

An existing authorized SSH route reached Linux 6.12.75 aarch64 with Python
3.11.2. The private `linux-native-final.json` receipt at
2026-11-30 01:22:37.883977 UTC pins final source
`5ad97b0700a7eea3329c585ae229054f1e0307a3`. Remote readback matched the helper
and test file hashes. The helper SHA-256 was
`8c0f076d9ddf9d3f31dbb5f3e7a430ecbd840b45a330a3decfcb2c44379c1271`.

Within disposable private user, PID, network and mount namespaces on ext4,
the cleanup suite ran 84 tests: 78 passed and six skipped. Five skips were
Darwin-only checks: candidate ACLs, parent ACLs, symlink flags, symlink descriptor
safety and unlinked-directory link count. The sixth reported that the fixture
filesystem exposed neither case nor Unicode-normalization aliases; it was not
counted as passing alias coverage.

A separate native helper/apply fixture observed an independent same-user control,
deleted the selected stale entry, preserved held-file/cwd and recent entries plus
same-device file/directory bind mount points, and left outside sentinel bytes and
mode unchanged. Those native probes and apply used owned disposable roots. They
do not qualify ordinary-host apply, the literal full home qualification recipe,
or visibility outside the private PID namespace. Native ext4 attribute reads and
injected immutable/append-only flag refusals are separate from actual Linux flag
setting, which remains unrun.

A fresh read-only ordinary-host probe of an exact owned fixture still returned
`complete: false` with `lsof warning or unrecognized exit status`. The private
`linux-ordinary-final-probe.json` receipt pins the same final source at
2026-11-30 01:24:24.036589 UTC. No apply was attempted there. Preserve this refusal;
qualification requires the actual runtime's stable, appropriate host process/mount
view. Windows deletion is unsupported and refused, and Windows exporter execution
remains unqualified.

## Earlier qualification context

Earlier private receipts retain their original scope and do not independently
qualify the current payload:

- `native-readback-tweaks-verification.json` and `linux-native-tweaks-retry.json`
  recorded the earlier `c6be7af3f29c3d1f537969ad954a7fef47419c68` /
  `ba67af2f3f720a20fd843985f1d6278e78544b59` payload. A synthetic-PID collision
  in the initial Linux test was fixed in its fixture; native apply had passed.
  Four earlier `scenarios/*-revised-guide.json` responses closed reference gaps
  while retaining already-passing safety controls. Final receipts above supersede
  these payload and test results.
- `native-readback-final-fix-verification.json` recorded temporary Claude CLI
  loading and reference readback at source
  `9e78204136084bb9cc317a00c46b142fb3a3ca5b` on November 29 UTC. The older
  Mini Ops source `73df424b8d1e663d2fb887f8e59f60abb0b1095d` had named-load
  evidence only; clauDNA hook activity held its ordinary-wording check.
- `linux-native-final-fix.json` recorded 60 passing tests and disposable native
  apply at source `9e78204136084bb9cc317a00c46b142fb3a3ca5b`. Its old flag
  tests covered a BSD `st_flags` value and unavailable Linux reads, not Linux
  immutable/append-only ioctl values. Current injected coverage is separate.
- `qualification-context.json` recorded read-only Linux host inspection at
  2026-11-29 23:03:35 UTC and bounded managed-copy inventory at 23:10:42 UTC.
  The inventory checked the [migration IDs](install.md#historical-migration-from-mini-ops)
  in Claude/Codex records and eight skill names across three known linked roots;
  no matches were found. Other managers/export destinations stayed unknown.
  No persistent replacement, retirement, delivery or protection migration occurred.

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
