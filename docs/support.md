# Native acceptance

Groundskeeper 0.2.0 has a verified temporary Claude CLI load and separate
cleanup test evidence from November 29, 2026 Eastern Time. Receipts below use
UTC on November 30. Loading, discovery, file resolution and operation results
remain separate; no persistent installation or export delivery was performed.

| Surface/version | Controller/runtime OS | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Target access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI 2.1.332, Sonnet 5.5 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `c6be7af3f29c3d1f537969ad954a7fef47419c68` via ephemeral `--plugin-dir` | Temporary process load only | All four names observed | Hosts skill observed | Four named native Skill calls, plus hosts in a separate ordinary-wording session | Complete cleanup reference matched source bytes in both sessions | Read and Skill only | Designated disposable fixture marker read in both sessions | Unavailable in this restricted CLI session | 2026-11-30 01:08:24 UTC | No hook events observed. Other ordinary-wording routes and persistent installation unverified. | Earlier source receipts summarized below. | Private receipt `native-readback-tweaks-verification.json` |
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

## Current verification, November 29, 2026 ET

### Temporary Claude CLI load and reference readback

The named session invoked all four skills through native Skill calls. A fresh
ordinary-wording session invoked `groundskeeper-hosts`. Both read the designated
disposable marker and the complete cleanup reference. At
`c6be7af3f29c3d1f537969ad954a7fef47419c68`, that reference's SHA-256 is
`31812dfe9eb8e0ea70d2f97e169ab55a91449f9373d5771a7b2fb42928cc78d9`;
both native readbacks matched. The private
`native-readback-tweaks-verification.json` receipt records the observations at
2026-11-30 01:08:24.368784 and 01:08:24.368964 UTC. It records no hook events.

The entire skill/helper tree at
`ba67af2f3f720a20fd843985f1d6278e78544b59` is unchanged from that qualified
source; the follow-up commit corrects test fixtures only. Qualification follows
the verified payload, not an unchanged version label. Later payload changes
require fresh qualification. This temporary load proves no cleanup execution,
Desktop/Codex/Cursor/Grok/Muse acceptance or persistent install.

### Reference cases and mechanical checks

Four fresh, tool-free revised-guide responses retrieved the missing recovery
fields and durable-note fallback, handoff provenance/goal/next step, in-place
connection inspection and actual helper-byte verification, and the non-deleting
preview/control route with namespace limits. Their private
`scenarios/*-revised-guide.json` receipts span 2026-11-30 01:07:41–01:08:25 UTC.
The no-guide and old-guide controls are retained alongside them. These are four
bounded reference-gap checks, not a statistical safety estimate; the old guides
already preserved many safety controls.

The integrated macOS suite on
`ba67af2f3f720a20fd843985f1d6278e78544b59` ran 140 tests: 139 passed and one
Linux-only test skipped (`checks/integrated-final-tests.txt`, 13.006 seconds). The
suite includes native Darwin ACL checks and injected boundary cases, each with
its own scope. The shipped non-deleting control interface is exercised through
`main()` tests using a disposable passwd home. This does not establish that the
literal full home qualification recipe ran in an installed app.

### Linux cleanup evidence and ordinary-host refusal

An existing authorized SSH route reached Linux 6.12.75 aarch64 with Python
3.11.2. The private `linux-native-tweaks-retry.json` receipt at
2026-11-30 01:10:32.293049 UTC pins source
`ba67af2f3f720a20fd843985f1d6278e78544b59`. Remote readback matched the helper
and test file hashes. The helper SHA-256 was
`97ec072a88ece44cbcb8d37ae85552520a5aa79fdda7c355c3fbf10de64580ff`,
unchanged from the Claude-qualified source.

Within disposable private user, PID, network and mount namespaces on ext4,
the cleanup suite ran 78 tests: 74 passed and four Darwin-specific tests
skipped. A separate native helper/apply fixture observed a same-user independent
control, deleted the selected stale entry, preserved held-file/cwd and recent
entries plus same-device file/directory bind mounts, and left outside sentinel
bytes and mode unchanged. The first attempt's native apply fixture passed, but
a synthetic-PID collision failed one test; correcting that test fixture produced
the recorded retry without changing the helper.

Those native probes and apply used owned disposable roots. They do not qualify
ordinary-host apply, the literal full home qualification recipe, or visibility
outside the private PID namespace. Native ext4 attribute reads and injected
immutable/append-only flag refusals are separate from setting actual flags;
native flag-setting remains unrun.

A fresh read-only ordinary-host probe of an exact owned empty directory still
returned `complete: false` with `lsof warning or unrecognized exit status`.
The private `linux-ordinary-probe.json` receipt pins the same source at
2026-11-30 01:11:19.222886 UTC. No apply was attempted there. Preserve this
refusal; qualification requires the actual runtime's stable, appropriate host
process/mount view. Windows deletion is unsupported and refused, and Windows
exporter execution remains unqualified.

## Earlier qualification context

Earlier private receipts retain their original scope and do not independently
qualify the current payload:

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
