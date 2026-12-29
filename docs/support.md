# Native acceptance

Earlier Claude Code and Codex CLI manager tests cover install, update and
removal. Recorded Groundskeeper 0.2.0 observations include source-backed
Claude Desktop Code invocation, read-based loading in Codex CLI and app tasks,
personal Muse ZIP installation, and Grok Bot private skill registration and
cross-Bot loading of the full pack.
The rows identify the source revision and scope of each observation.
Version 0.2.1 updates public distribution and security reporting guidance and
manifest versions. Its canonical skills and cleanup helper are unchanged from
the published 0.2.0 release. Earlier native observations retain their exact
pins and do not become fresh 0.2.1 native qualification.

| Surface/version | Controller/runtime OS | Package revision/source | Installed | Discovered by name | Discovered by ordinary wording | Invoked | Supporting files resolved | Target access | Harmless operation result | Guarded cleanup apply | Observation time | Limitation | Earlier evidence | Evidence receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code CLI 2.1.332, Sonnet 5.5 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `f26ba9632131e4dd811436ba483d4ee3aa0c5043`, isolated manager and temporary `--plugin-dir` | Installed, updated and removed in isolated user scope | All four skills in native manager and temporary load | Hosts skill in temporary load | Four named calls and separate ordinary-wording hosts call in temporary load | Installed cache matched source. Complete native Read matched source in both temporary runs. | Read and Skill in temporary load | Disposable marker read in both temporary runs | unverified | 2026-11-30 02:05 UTC | Isolated manager auth unavailable. Model invocation used the temporary load. | Prior temporary readback below. | Private receipts `reports/lifecycle.md`, `claude-temporary-current/verification.json` |
| Claude Desktop Code 7.37095.0, runtime 2.1.331 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `8c2b9815aa184f86af90ef70206bb5a0c155b083` with an exact source-backed payload | One local-scope manager registration for the test workspace, then removed | Hosts resolved by name | Hosts resolved from ordinary wording | Native `groundskeeper:groundskeeper-hosts` Skill call succeeded in each fresh session | Complete source-backed cleanup reference matched pinned bytes in both sessions | Native Read | Disposable marker read in both sessions | unverified | 2026-11-30 02:40 UTC | Transcript recorded `claude-sonnet-5-5`. Desktop-UI lifecycle and live disk or service checks unqualified. | Earlier session/account and Remote Control UI observations. | Private receipts `claude-desktop/{install,source-parity,readback,after}.json` |
| Codex CLI 0.171.0-alpha.13.2 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `8c2b9815aa184f86af90ef70206bb5a0c155b083` through a local Git checkout | Installed and removed through the user manager | All four installed skill bodies read in a fresh named turn | Installed Hosts skill read in a fresh ordinary-wording turn | Native skill loading through file reads in both turns | Complete installed cleanup reference read matched source bytes in both turns | Local command reads in a read-only sandbox | Disposable marker read in both turns | unverified | 2026-11-30 02:32 UTC | Local probes only. | Install, update and removal lifecycle at source `f26ba9632131e4dd811436ba483d4ee3aa0c5043`. | Private receipt `reports/codex-cli.md` |
| Codex app 26.1120.50957 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `8c2b9815aa184f86af90ef70206bb5a0c155b083` through the shared Codex user-manager registration | Consumed the CLI-managed installation | All four installed skill bodies read in a fresh named task | Installed Hosts skill read in a fresh ordinary-wording task | Native skill loading through file reads in both tasks | Complete installed cleanup reference read matched source bytes in both tasks | Projectless local tasks with command reads | Disposable marker hash matched in both tasks | unverified | 2026-11-30 02:35 UTC | App-managed lifecycle and cloud or remote access unverified. | Earlier app manifest and capability inspection. | Private receipt `reports/codex-app.md` |
| Cursor 3.32.10 | macOS 26.1 arm64 | Groundskeeper 0.2.0, source `8c2b9815aa184f86af90ef70206bb5a0c155b083` through the local plugin folder | All 13 local files matched the pin. Test copy retired. | All four skills listed in the picker. Hosts selected for the named test. | The corrected fresh task found Hosts through a bounded search and read its installed skill body. | Native loading through file reads in the named and corrected ordinary tasks | Native records show the expected reference path and full line count. Raw returned bytes unavailable. | Native local file reads | Exact disposable marker returned in all three tasks | unverified | 2026-11-30 03:03–03:19 UTC | Grok 4.7 selected after the Sonnet and Sol usage refusals. Existing hooks stayed in place. | Import settings and Claude transcript importer inspected on 3.31.15. | Private receipts `reports/cursor-native.md` and `cursor-native/ordinary-corrected-readback.json` |
| Grok Bot 1.3.0 | macOS controller, personal cloud computer shared by the account's Bots | Full 17-file ZIP from `ec9ace6014ca8935835f9e138c11703d447b7169` | Four native user-scope private skill records linked to pinned originals in `/workspace` | All four before and after a client restart and in 18 personal Bots | One correct selection per skill in four separate fresh Bots | Native app responses reported loading all four adapters and originals | App responses reported reading all bundled references. Post-restart download matched all 17 originals and four unchanged adapters. | Native private skills, chat attachment and cloud workspace reads | All four reported unavailable when their original files were temporarily absent | unverified | 2026-11-30 UTC | Native ZIP plugin installer unavailable. One cloud Reset produced conflicting computer observations. Replacement persistence unqualified. Disposable lifecycle evidence below. | Earlier one-Bot Hosts adapter probe. | Private receipts `full-pack-receipt.json`, `native-registration-receipt.json`, `installed-readback-comparison.json`, `post-restart-readback-comparison.json` |
| Muse personal app 14.1 (com.meta.endo) | macOS controller, personal Linux VM | Full 14-file Muse ZIP from `289ddbff53fe6f611353bf2a749e9598700bf68e` | Muse reported installing all four directories. The downloaded snapshot matched all 14 release files. Test copy retained. | All four found in the named chat response | Hosts selected from ordinary wording | App responses reported loading Hosts in both fresh chats | Installed cleanup reference matched pinned bytes. Both app responses reported reading it. | Native attachment and VM file readback | Complete installed member set and hashes matched | unverified | 2026-11-30 04:27–04:32 UTC | Loader stdout and model identity unavailable in the UI. Disposable update and removal evidence below. | A 13.1 synthetic probe and earlier 14.1 read-only preflight. | Private receipts `native-zip-receipt.json`, `muse-readback-comparison.json` |
| Muse Code (candidate; version unknown) | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | unverified | Not a v1 target; no Muse Code manifest. Separate from personal Muse. | Primary docs and upstream manifest inspected; no Muse CLI found on the observed Mac PATH. | unverified |

Target access records file or environment reads, program execution and app or
browser control separately. Each operation record identifies the controller
app and runtime OS, target OS and surface, procedure, route and capabilities,
result and remaining unknowns, source commit, package version, time and receipt.
Cleanup apply requires separate non-deleting probe qualification through the
actual runtime. Verify bundled file resolution by comparing the complete bytes
or hash of a read from the installed copy with the exact source commit.

## Batch readiness evidence

The [offline checklist](../skills/groundskeeper-sessions/references/launch-readiness.md)
has synthetic coverage for individual and grouped observations. It cannot
verify a native launch, selected profile, served model or approval decision.
Record each of those observations on its actual surface.

## Release candidate evidence

### Operation evidence index

The surface table above records installation and invocation. Use the operation
evidence below for the action being considered; loading a skill does not qualify
its procedures on every target. Earlier observations retain their original pins.

| Operation | Observed result | Boundary |
| --- | --- | --- |
| Native discovery and reference access | Named and ordinary-wording checks recorded per surface above. | Most probes loaded Hosts or read a disposable marker. They do not establish account switching, cleanup or recovery. |
| Grok private-skill lifecycle | Earlier four-record update/removal and cross-Bot loading passed within the recorded fixture. | Those releases had unchanged canonical descriptions. Complete scope and exact-ID metadata readback for the stricter update gate is blocked below. |
| Muse custom-directory lifecycle | Earlier four-directory update, collision refusal and recoverable removal were observed. | Personal VM route only; no Mac execution or conversation import claim. |
| Exact Codex interruption recovery | Same UUID, workspace and history marker recovered across an interrupted owned process; separate checkpoint read succeeded. | Same-host native-owner route, explicit source reads; account identity unobserved; no new plugin-discovery or viewer claim. |
| Named remote resource inspection | Existing SSH reached a distinct Linux target and returned memory and home-volume readings. | Operator-applied H1 inspection only; process usefulness and app control were unobserved. |
| Cleanup apply | Historical Darwin and qualified Linux fixture outcomes remain recorded below. | Every actual target/runtime still needs its own non-deleting qualification; this revision changes guidance only. |
| Claude Desktop account changes | [Two-account canary](#claude-desktop-two-account-canary) failed on exact CLI resume. A separate run preserved the original owner by stopping before that launch. | Cross-account resume and repair of conflicting ownership remain unqualified. |
| Cross-app handoff | Existing procedures and historical observations remain available. | No new native qualification in this revision. |

### Claude Desktop two-account canary

On December 11–12, 2026 ET, a macOS operator used a disposable macOS 15.7.4
user on a separate Mac, Claude Desktop 19.9903.1, standalone Claude Code
2.1.346 and an independently signed-in Safari viewer. Both runs used synthetic
Local conversations and workspace-local Groundskeeper 0.2.3 candidates.

- **Exact resume failed** on `910ed40aff1fedfa62fa474ba174e1ea8b287ec5`.
  Desktop read the installed Connections reference. Account A's viewer was
  live before and after restart. B's default list and search omitted the
  conversation. The CLI under B opened the exact session without a choice and
  appended a local owner record for B before any message was sent. Back under
  A, the local ID, worktree and history matched. Desktop showed Private, yet
  the new bridge named B and A's viewer remained disconnected. The operator
  disabled the bridge. The cause of the missing prompt and any server-side
  ownership change remain unknown.
- **Prevention passed** on `3a4d9314f6d19fd9c1a66508fc78136a333f5045`.
  Desktop read the installed Sessions reference and identified the mismatch
  as a reason to stop. The operator verified B in Desktop and the launch
  terminal and stopped before resume. The transcript remained byte-identical
  across that check. Back under A, the original ID, worktree and marker matched.
  A's viewer showed live access through a new A-owned private bridge.

These runs cover the named revisions only. Neither establishes continuation
of pending work after a later skill update or a passing cross-account launch.

### Environment horizon acceptance, November 30, 2026 ET

The six-lens plan review and targeted closure are recorded in
[plan #7](https://github.com/chrisrogers37/groundskeeper/issues/7).
Source application checks reproduced the old Grok instruction choosing the old
description with a new pointer. A no-guidance control selected both intended
fields. Other baseline cases retained partial target observations, protected a
separate workspace, held disruption without a surviving reader, and reused a
provenance-matched destination while reporting its history gap. These were
source-reading application checks with tools available, not the contained
no-tool tabletop runner or native discovery. Passing cases justified retaining
the existing session and handoff workflow. An independent revised-guide check
selected both intended Grok B fields, held missing-metadata and unknown-write
cases, and retained target and handoff distinctions. Follow-up reference checks
left completed Muse copies untouched and required a new cleanup preview when
the cwd or protection set changed. Private responses retain the exact file
hashes read; later edits to unrelated guide sections are not a whole-file
native retest.

**Grok metadata preflight — blocked before mutation.** At 2026-12-01 00:07 UTC,
the existing Grok Bot 1.3.0 acceptance Bot reported that native `Skill(name)`
returns name/body, search returns descriptions, and write receipts return an
ID. It reported no exact-ID getter or native scope readback. The private-skills
UI remained loading during the bounded check. All four canonical names remained
discoverable; no records or stages were changed. These are app-reported tool
capabilities, not independently captured service responses. They do not meet
the new complete-metadata gate, so the changed-description fixture was held
before creation. Existing lifecycle receipts remain historical evidence with
their narrower scope. Receipt: `grok-native-preflight.json` in the private
environment-horizon evidence.

**Codex interruption recovery — passed.** At 2026-12-01 00:14–00:15 UTC,
Codex CLI 0.171.0-alpha.13.2 ran one disposable conversation through three owned
processes. Native records established the exact UUID and workspace. After
durable history existed, the coordinator interrupted only its active owned
continuation and verified exit before resuming that UUID in a new process.
The resumed turn recovered a history-only marker omitted from its prompt and
read a different checkpoint-only marker. It preserved a synthetic unknown
delivery receipt without replay. The checkpoint was independently read back
and its location announced before interruption.

All turns recorded requested/configured `gpt-6.2-sol`, read-only sandbox and
never-approval policy; account identity and served model remained unobserved.
Hooks, plugins and apps were disabled per invocation without changing global
settings or execution policy. This tests explicit guidance reads and native
continuity, not installed plugin routing. The three session guidance files
matched source `6e3a78896c353224552bf21a8cc11d4adec0bf90` and remain unchanged in
this revision. Private receipts: `native-recovery/oracle.json`,
`verification.json`, process receipts and native JSONL readbacks. Remote Control,
viewer history, cross-host and cross-account recovery were outside the test.

**Distinct target inspection — passed within its read scope.** At 2026-12-01
00:16 UTC, the macOS controller used existing Tailscale inventory and strict
host-key-checked, noninteractive SSH to the previously authorized Linux host.
The target independently reported Linux 6.12.75, identity, timestamp, physical
memory and available space on its home volume. These were bounded Python reads,
with no transfer, configuration change or deletion. Service responsiveness was
unobserved. A denied-resource/retained-memory case was synthetic and separate;
the live probes succeeded. Receipt: `remote-resource-observation.json` in the
private evidence. This establishes an operator-applied H1 route, not native
skill discovery, whole-environment health or cleanup qualification.

Missing native evidence leaves the affected operation unqualified. A release
may be published with those limits stated explicitly after required mechanical
checks pass; publication never grants the affected operation a support claim.
Failed required mechanical checks or known unsafe behavior block delivery.

### Earlier manager and invocation qualification

The earlier native CLI manager receipts pin their 0.2.0 payload to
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

### Current Claude Desktop Code use

The manager registered one local-scope copy for the test workspace at
`8c2b9815aa184f86af90ef70206bb5a0c155b083`. Its cached reference matched the
pinned source. Both fresh Desktop Code sessions invoked Hosts through native
Skill calls and read the complete 111-line source-backed cleanup reference.
The source payload matched the selected commit. The sessions also read the
exact disposable marker. The fixture denied shell and write tools and disabled
external hooks and startup Remote Control. The CLI manager removed the local
plugin and test catalog registrations. The verified orphaned test cache was
moved out of the scan root. The marketplace registry differed afterward, and
the reason remains unverified.

### Current Codex CLI and app use

The CLI user manager installed one enabled copy from a local Git checkout at
`8c2b9815aa184f86af90ef70206bb5a0c155b083`. The separate projectless local app
tasks used that registration. Raw command outputs on each surface matched the
pinned bytes for all four skill bodies in the named probe and the Hosts skill
in the ordinary-wording probe. Both probes also matched the 13,739-byte cleanup
reference with SHA-256
`0d71a089d60f6e40ff18b3107c21933550143968153dc15dfc01a1b94202bf71`.
The helper and other package files were outside those comparisons. The traces
expose no separate Skill event. Both surfaces requested `gpt-6.2-sol`, and the
app also recorded it in local turn context. Server-side model identity remains
unverified.

The two completed CLI runs used process-only overrides for the two configured
MCP entries. They reported a Chronicle feature warning, a Telegram MCP
handshake failure and icon-path warnings without an identified plugin. Their
recorded turns had zero MCP tool calls. After the app tasks completed, the CLI
manager removed the exact plugin, catalog and plugin cache. Readback matched
the original user configuration hash. Guarded cleanup execution and app-managed
installation were outside these probes.

### Current Cursor use

The named task selected and read Hosts. The initial ordinary task located and
read the bundled reference and marker. A corrected fresh prompt asked Cursor to
load the applicable skill instructions first. It recorded the Hosts skill-body
read before reading the reference and marker. Cursor persisted paths and line
counts. An independent on-disk check matched all 13 files to the pinned commit.
The same verified copy was restored for the corrected task and retired again
afterward. After each retirement, a fresh picker showed no installed
Groundskeeper options. The owned test chats were archived.

### Current personal Muse ZIP use

Muse 14.1 received the release ZIP through the native attachment picker.
The app reported installing all four directories after checking for
collisions. An independent comparison of the downloaded installed snapshot
matched all 14 member paths, byte lengths and SHA-256 hashes, including the
cleanup reference and Python helper. The fresh named response reported
finding all four skills and loading Hosts. A separate ordinary-wording
response selected Hosts, identified the bundled cleanup reference and
accurately quoted its instruction to preserve entries when process visibility
is incomplete. These loader observations come from app responses.

A combined request returned the verification ZIP and a generic refusal before
full helper readback in the chat. The separate guidance-only named and ordinary
probes succeeded. The downloaded snapshot included the helper. It was never
executed, and cleanup apply remains unqualified in this runtime. The test
installation was left in the personal VM.

### Current Grok Bot private skill installation

Grok Bot 1.3.0 registered four native user-scope private skills pointing to
original release files staged under `/workspace/groundskeeper/releases/<commit>/`.
The personal Bot received the full ZIP from
`ec9ace6014ca8935835f9e138c11703d447b7169`. An independent comparison of the
downloaded staged snapshot matched all 17 member paths, lengths and SHA-256
hashes. The tested account did not expose the gated native ZIP plugin picker.

The app reported loading all four adapters by name, following their pinned
originals and reading their supporting references. Four different fresh Bots
selected the correct skill from ordinary wording on their first turns, each
without an attachment. A separate fresh Bot reported that all four adapters
still loaded during a reversible staged-directory rename, while each original
read returned file not found. It reported all four unavailable and supplied no
reconstructed instructions. The installer Bot reported restoring the original
directory with all 17 hashes unchanged. Tool calls and in-VM reads are from
app reports.

After a full desktop quit and relaunch, another fresh Bot reported loading
all four adapters, the pinned originals and their references, without an
attachment or per-Bot setup. The independently compared post-restart download
confirmed all 17 original files were restored byte for byte and all four
adapters were unchanged. The reported cloud boot ID and hostname stayed the
same, so this establishes persistence across a client restart.

On November 30 one authorized shared-account Reset was attempted after
independent verification of off-computer backups for all 17 Bot checkpoint
notes and 157 work files. Startup stalled at 50%. The default Shell was
reachable after quitting and reopening the desktop app. At 14:21 UTC it
reported a new
cloud boot with the checkpoint notes and staged release absent. At 14:28 and
14:31 UTC the same exposed Shell, with no computer selector, reported the
original boot with all 17 notes readable and all 17 release files matching
expected hashes. All 17 Bots reported their own native saved memory available.
No files were restored and no skill records were changed. The conflicting
computer observations remain unresolved. Private receipts include
`reset-progress.json` and `post-reset-observation.json`.

At 14:39 UTC a fresh Bot reported loading all four native skills. One Shell
process reported the original boot identity before and after checking the
files. An independent comparison of the downloaded ZIP matched 191 files byte
for byte, covering all 17 release files, all 17 checkpoint notes and 157
selected work files. The four native adapter files sit beneath a symlinked
directory and were excluded from the export. Their evidence from this check
covers native loading only. See the private receipt
`current-state-check/independent-comparison.json`.

The coordinator reported that all 18 personal Bots loaded all four native
skills by name and checked the ten pinned skill, reference and helper files.
There were no pending or reported failed checks. The aggregate receipt’s ten
source-file hashes and four adapter hashes matched the pinned ZIP and the previously downloaded adapter snapshot. The
individual native tool traces were unavailable for independent comparison.
This was a read-only check with no procedure or helper execution. See the
private `github-recovery/all-bots-receipt.json`.

In a separate Grok staging test, the Bot used its existing authenticated
`gh release download` route to fetch the private draft’s ZIP and manifest.
The draft metadata showed the pinned full source commit. The draft had no
Git tag ref. An independently compared download matched all 17 staged files
and the complete embedded GitHub ZIP byte for byte. The test used a fresh
isolated stage. Credentials, live installation and registrations stayed
unchanged. See `github-recovery/github-staging-independent-comparison.json`.

A Bot then fetched the guide at `5c0ac354cf7dee8a237334e184e3dae5fc7f0c7d`
from private GitHub and applied it to the healthy installation. It reported
all four named loads, matching originals and unchanged records. A raw-YAML
description comparison initially produced a false conflict; decoding the
folded descriptions resolved it. The guide includes that correction and
clarifies older records, exposed IDs and receipts for unchanged installs. See
`github-recovery/guide-acceptance-receipt.json`.

Cloud-computer replacement and filesystem wipe behavior remain unknown and
are accepted limits of the current qualification. Reset can interrupt work,
remove installed apps and packages, and lose recent unsynced changes. Recovery
uses the pinned archive and any surviving verified records. The acquisition
test covered the currently reachable computer. The disposable lifecycle checks
below cover adapter update and removal. The cleanup helper was read and hashed
without execution.
[Cloud computer lifecycle](https://docs.x.ai/grok-bot/computer-and-apps#update-recover-or-reset-the-computer)

The earlier one-Bot, bot-scoped Hosts probe used the `289ddbff53fe6f611353bf2a749e9598700bf68e`
ZIP. Its staged snapshot matched all 17 files and the Bot reported the expected
Hosts reference read and missing-source response. The four user-scope skills
supersede that proof of concept.

### Disposable Grok Bot and Muse lifecycle checks

On November 30, separate test names kept the canonical installations available.
The Grok test created four native user-scope pointer records, verified them in
a newly created Bot, and updated the same four IDs from the verified
`ec9ace6014ca8935835f9e138c11703d447b7169` package to a local build of
`d98c4ad67940bf8188ed65b361273e6e65977c87`. Only packaged documentation changed
between those revisions; the canonical skill and helper bytes did not change.
An independent download matched all 17 new-stage files and the four updated
wrapper hashes. A second new Bot loaded all four new pins and markers, with a
canonical skill as a positive control.

One immediate native load after a successful edit returned the old pointer.
Read-only reconciliation returned the new body without repeating the write.
The observation establishes that native loading can lag; its observed delay
is not a guaranteed refresh interval. Native deletion subsequently removed
the four exact test IDs. A third new Bot found none of the test names by native
load or search, while all four canonical skills loaded. Source stages and
canonical records were preserved.
Receipts include `update-receipt.json`, its count correction, and
`update-snapshot.zip`. Filesystem folder counts describe the synced mirror,
not a complete service-record inventory.

Muse received two locally built 14-file fixture ZIPs derived from the accepted
release. Fixture folder and metadata names, descriptions and sibling references
were adjusted before hashing; each of the four skill bodies carried an A or B
marker. Supporting reference and helper files retained their release bytes.
Independent downloaded snapshots matched all 14 installed files before and
after update. Fresh chats discovered all four names and read A, then B, with
the canonical Hosts skill as a positive control.

An extra owned conflict file caused the Muse update preflight to refuse while
all 14 installed A files remained unchanged. After separately retiring that
fixture, the app moved the receipt-matched A directories to recoverable Trash
and copied verified B files into the absent destinations. Removal then moved
only the four receipt-matched B directories to recoverable Trash. Downloaded
receipts recorded each Trash ID and matching baseline/final inventories of
the 22 canonical and unrelated probe files. Staging and recovery copies remain
available. Another fresh chat found no test names through native skill search
and found all four canonical skills as positive controls. Receipts include
the A and B snapshots, `conflict_gate_record.json`
and `receipt_removal.json`.

These observations qualify the tested native-record and custom-directory
routes using disposable names. They do not establish marketplace lifecycle,
cloud replacement, helper execution, or interruption recovery in the live
apps. Native calls and discovery results are app-reported; downloaded file
comparisons are independent. Partial-outcome recovery also has bounded guide
application checks, without injected failures in live service mutations.

### Hosted checks

Hosted CI on `f26ba9632131e4dd811436ba483d4ee3aa0c5043` passed all 11 jobs.
With Python 3.15.2, the macOS 15.8.2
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
