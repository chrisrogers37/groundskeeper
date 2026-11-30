# Remote-host discovery for Mini Ops

Historical design and evidence for the Mini Ops source named below. Names,
capability premises and outcomes describe that revision; current Groundskeeper
guidance and acceptance are recorded separately in [support](../support.md).

Status: Remote-host discovery implemented locally. Installation and release remain separate.

## Decision

Extend **mini-connections** with **Remote-host discovery** to cover finding and identifying a requested remote
computer through existing authorized access. Keep four skills and eighteen
procedures. After resolving the host and available capabilities, reuse the
existing account, session, connection or host procedure.

The portable unit is an identified host plus an operation capability. It is not
a particular computer, account, VPN, operating system, assistant or supervisor.
The skill can be loaded on the controlling computer; operating through an
existing connection does not require installing the pack on the destination.

## Evidence and authoring decision

Following Superpowers writing-skills, the investigation ran fresh, contained
text-only cases before drafting any new skill instructions. The runner exposed
no tools, MCP servers, skills or slash commands; no hook events were observed.
Every response was manually read against its case rubric.

| Check | Result | Limit |
| --- | --- | --- |
| Six scenarios without domain guidance | 6/6 passed | One sample per case; no observed behavioral failure |
| Same scenarios with current mini-connections | 6/6 passed | Existing guidance, not a proposed extension |
| Three ordinary requests with the current skill catalog | 3/3 routed correctly | Windows and GPU requests explicitly noted the Mini/Pi scope mismatch |

Cases covered missing SSH aliases with unread existing inventory, an executable
outside PATH on an unidentified remote OS, an existing jump-host route without
Tailscale, a changed SSH host key, Linux/GUI capability limits, and ambiguous
device names. Routing also included an account operation after GUI access was
already established.

The tests do **not** justify new disciplinary rules or a large troubleshooting
guide. There is no demonstrated red-to-green behavioral improvement. The narrow
design addresses an explicit scope ambiguity and makes existing information
easier to find. Verbatim runs, scoring and the writing-skills checklist are private
task artifacts, excluded from the distributed pack.

## Proposed content

Retain the skill name. Generalize its description's hardware-specific remote
trigger to requested remote computers, SSH and existing authorized connections.
Keep the description about when to load the skill, without summarizing its steps
or claiming that every platform or operation is supported.

Replace the short remote-access explanation with a compact inline reference
for the following decisions. Reuse the existing boundaries and domain references.

| Decision | Information needed | Next domain |
| --- | --- | --- |
| Find the requested computer | Candidate identity and source; existing connection configuration or authorized device inventory; unresolved ambiguity | Continue discovery until a bounded identity check or the smallest missing fact resolves it |
| Establish the access route | Destination, remote user, configured route and current connection result | Use the existing route; retain relevant configured jump hosts and trust checks |
| Identify the execution environment | Observed host, user, home, OS and shell where commands are needed | Native inspection appropriate to that environment |
| Establish the requested capability | File reads, shell execution or GUI control; installed runtime/source and relevant native help | Accounts, sessions, connections or host procedure, according to the request |

These are task-local observations, not a new persisted schema or registry. Report
only the fields relevant to the request, with evidence/time and unresolved facts.
When a route and host are already verified, proceed to the required capability
without repeating device discovery. When a session operation is requested,
mini-sessions supplies the exact native ID, workspace and current process or
supervisor mapping. Host discovery alone needs no session checkpoint.

Tailscale is one optional inventory/access source. Existing SSH aliases, configured
jump hosts and native remote connections remain valid without it. Its networking
and SSH-server features are distinct; current native help or a relevant provider
skill supplies their syntax. This pack does not duplicate VPN or SSH manuals.

An empty command lookup is evidence about that shell's PATH. An app-declared
executable or known install location can resolve that gap without an installation.
Native help establishes an offered capability; it does not establish successful
authentication, session recovery or Remote Control connectivity.

## One application example

A user requests the state of an assistant on a development workstation. An
existing connection supplies the destination and user. The verified remote shell
is Linux; app settings identify an executable outside its noninteractive PATH.
Native session metadata then identifies the requested conversation and its
supervisor, even though another process shares the workspace.

The result reports the identified session and observed process state. A browser
extension login remains unverified when this route has no GUI control. The
current Darwin-only cleanup helper remains unavailable there. Each observation
routes to its existing procedure; successful SSH does not imply operation parity.

## Scope limits

- No new transport, host enrollment, network scanner, daemon, credential store,
  SSH-config writer, session registry or automatic credential/transcript copying.
- No requirement for Tailscale, Linux, macOS, tmux, systemd, Claude or a specific
  directory layout. Select native tools only after identifying the environment.
- No automatic restart, relog, nudge, reconnect or deletion during discovery.
  Existing authorization and operation boundaries continue to apply.
- No Linux cleanup backend or GUI access bootstrap in this extension. Existing
  unsupported-operation results remain explicit.
- No machine names, users, addresses, real session IDs or private deployment
  paths in distributed guidance. Such details belong in private operation evidence.

## Implementation boundary and acceptance

Expected edits are limited to mini-connections' description and remote-host discovery text, synthetic
connection fixtures, their coverage map, and the existing support documentation
when there is new evidence. The skill should remain near its current size by
replacing redundant scope wording rather than accumulating rules. No new helper,
supporting reference file, manifest, dependency or export format is proposed.

Before authoring production wording:

1. Preserve the current cases and raw baseline results. Make the scope of the
   reference addition explicit; do not recast passing tests as failures.
2. Test the proposed description and compact discovery reference against those cases,
   including ordinary wording, a non-Tailscale route and a GUI/account near miss.
3. If a new behavior-correcting requirement is proposed, first observe its failure
   without that requirement. Use at least five fresh samples per wording variant
   when tuning behavior, manually read each, and choose the form that addresses
   the actual failure. An all-pass control does not justify extra rules.
4. Run the pack validator and existing project tests for the actual skill change.
   Check portable links, procedure count and absence of private identifiers.
5. Record any native operation qualification separately, naming the controlling
   runtime, exact skill source, destination environment and operation observed.
   Synthetic answers and previous operator SSH access do not qualify installation
   or all remote operations. See [the support record](../support.md).

## Implementation evidence

The approved scope is implemented in mini-connections, with ten new synthetic
fixtures and a coverage map. A focused reference baseline reported explicit host
discovery absent before the edit; the updated reference supplies it. Seven guided
discovery/reference cases, three catalog routing cases and six existing connection
regressions passed manual scoring. These are single-sample, contained tabletop
results; the original behavior controls already passed and are not recast as
failures. No new transport, helper, registry or platform-specific recovery backend
was added.

Packaging validation passed. The full suite ran 102 tests: 101 passed and
`ProbeTests.test_real_quiet_open_cwd_recent_and_independent_positive_control`
failed, then failed again in an isolated retry. The unchanged cleanup parser
rejects a live macOS process whose UID is reported as `-2`, returning
`unrecognized process output`. The helper and its tests match the pre-extension
commit byte-for-byte. Cleanup remains fail-closed; this extension does not alter
or qualify that helper.

No remote operations, installed copies or exports were changed during this build.
