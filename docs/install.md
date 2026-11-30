# Installation and managed copies

The Groundskeeper 0.2.0 candidate contains four skills and a guarded cleanup helper.
There is one canonical `skills/` tree, with Claude, Codex and Cursor-format native metadata.
No remote repository has been selected. Installation, discovery and
operation evidence is recorded independently in [the support record](support.md).

Use the selected host's existing native discovery and manager. Current commands,
scope, duplicate-source precedence and removal behavior must be established for
that exact surface before installation. An upstream installation is not evidence
that Groundskeeper is installed. Do not add hooks, a sync tool or a second source tree
to make discovery pass.

| Surface | Scope | Install | Update | Verify revision | Native removal |
| --- | --- | --- | --- | --- | --- |
| Claude Code CLI | Session-local with `claude --plugin-dir /absolute/source-checkout`; persistent native scopes are user, project or local. | Current help supports `claude plugin install groundskeeper --marketplace /absolute/source-checkout --scope user`. This changes user settings; choose the intended scope explicitly. Install acceptance is separate from help. | `claude plugin update groundskeeper@groundskeeper-dev --scope user`; help says restart is required. Local-catalog refresh semantics remain unverified. | Record exact loaded source commit and installed bundled-reference hash. | `claude plugin uninstall groundskeeper@groundskeeper-dev --scope user`; match the actual install scope. Session-local loading ends with its process. |
| Claude Desktop Code | Selected Desktop Code session; sharing with CLI plugin scope is unverified. | Use its native plugin controls if exposed; this pack's route unknown. | Native update route unknown. | Inspect that session's actual source/revision and read the reference there. | Native removal route unknown. |
| Codex CLI / Codex app | Native manager supports plugin sources; exact user/project scope for each selected surface is unverified. | Current help supports `codex plugin marketplace add /absolute/source-checkout --json`, then `codex plugin add groundskeeper@groundskeeper-dev --json`. Persistent installation remains unqualified. | Use native manager update when established; local-source refresh semantics unknown. | Qualify CLI and app separately using exact source commit and installed file hash. | `codex plugin remove groundskeeper@groundskeeper-dev --json` is documented by current help; actual install scope remains to be checked. |
| Cursor | Native plugin installation; user/project scope for this pack unknown. | Use `.cursor-plugin/plugin.json` through the native plugin route; hookless acceptance unverified. | Native update route and duplicate-source precedence unknown. | Compare loaded source/revision and installed reference hash. | Current native removal route unknown. |
| Grok Bot | Inspected upload publishes to a team service; team/install/bot scope and visibility must be explicitly authorized. | Cursor-format ZIP route described below; no upload or installation performed. | Native package replacement/update behavior unknown. | Record release commit, archive hash, selected bot installation and readback hash. | Native team package and bot removal behavior unknown. |
| Muse personal app | Custom skills inside Muse's own runtime, not the Mac; personal/project scope beyond that observed root is unknown. | Derived export followed by separately verified byte-preserving native delivery; route unverified. | Prior-receipt collision rules below; native update transport unknown. | Delivery receipt plus complete output hashes; tested metadata has no version field. | Native removal route unknown; existing probe retirement is separately authorized. |
| Muse Code | Not a v1 target. | Unknown; no manifest is shipped. | Unknown. | Unknown. | Unknown. |

## Revision evidence

Every distributed change synchronizes native manifest and catalog versions.
Record the exact clean source commit and the installed source. Read a named
existing bundled reference from the actual installed pack, normally
`skills/groundskeeper-hosts/references/cleanup.md`, and compare its hash to that file in the
source commit. A version label alone can match a stale draft. Matching a file
hash establishes only the file read. Record named discovery, ordinary-wording
discovery, invocation, file resolution and actual operation independently.

The packaging validator runs read-only, rejects links even when they point inside
the pack, and checks simple single-line frontmatter. It is not an installer or a
claim to implement complete host schemas.

## Grok Bot archive

After a complete release is pinned, use existing `git archive` with exactly these
paths; no new packager or `docs` glob is needed:

```sh
git archive --format=zip --output=/absolute/output/groundskeeper.zip <release-commit> \
  .cursor-plugin skills README.md LICENSE UPSTREAM.md docs/install.md docs/support.md \
  docs/designs/2026-11-28-remote-host-discovery.md
```

Record the release commit and archive SHA-256, inspect the listing against that
allowlist, reject every symlink, and compare files with the committed bytes.
Extract into a fresh disposable directory, then run
`python3 scripts/validate_pack.py --archive-root /absolute/extracted-archive`
from the release checkout. This checks local Markdown link targets using the
extracted files. Package upload is team publication and
requires authorization naming scope and visibility. Qualification permission
alone does not authorize uploading. Without that authorization, leave the pack
not installed. Package upload is separate from private skill-content import.

## Personal Muse derived copy

The observed-compatible destination is `~/workspace/custom-skills/` **inside
Muse's runtime**. It is not a Mac installation path. The bounded local
export derives `groundskeeper_accounts`, `groundskeeper_sessions`, `groundskeeper_connections` and `groundskeeper_hosts`
from one clean source revision. Use the exporter bundled with that revision.
It creates a local copy for separate delivery.
The tested metadata carries name, title, description, category and
`include_in_prompt: false`; it has no version field.

From a clean committed checkout, run:

```sh
python3 scripts/export_muse.py --source-root /absolute/source-checkout \
  --revision <exact-commit> --output /absolute/new-export-directory
```

The destination must not already exist. The exporter reads that pinned revision,
strips leading frontmatter, maps only exact backticked sibling names and copies
supporting files byte for byte. Its receipt records the source revision and
output hashes; no
revision marker, installer or transport is inserted into the derived skills.

Delivery requires an independently verified native route that preserves bytes
and reads every file back. If that route is unavailable, report not delivered;
partial or unknown receipts remain partial or unknown. Inspect destination
collisions first. An update can replace only a prior output whose complete file
set and hashes match this pack's earlier delivery receipt. Changed, extra,
foreign or unverifiable files stop the update. Never overwrite by name alone or
ask Muse to rewrite production bodies. Keep the existing synthetic probe until
its retirement is separately authorized.

Skill loading in Muse's Linux runtime does not establish Mac Mini access. The
observed native Mac connection has no shell/program runner; terminal recovery,
restart and guarded cleanup are unavailable through that connection. Installing
a transport or enrolling a host is separate work.

## Qualification boundary

Use the actual loaded Groundskeeper skill for a harmless, authorized observation
and a reference read/hash comparison. For the session-local Claude CLI route,
point `--plugin-dir` at the selected source checkout and record that source.
Persistent installations require their own readback. Record the execution host
and surface.
Named invocation and ordinary wording are separate tests. Cleanup readiness also
requires the [non-deleting qualification recipe](../skills/groundskeeper-hosts/references/cleanup.md#non-deleting-runtime-qualification)
against disposable test data and an independent same-user process outside the
helper's process tree and invocation ancestry. Read back the actual helper bytes
against the selected source commit before target execution. Do not change accounts,
restart live sessions, send nudges or delete real data as acceptance probes.

## Harmless qualification requests

Use a fresh session for each surface and a designated disposable directory with a
known marker file. Record the actual installed source and native host version.

Named request:

> Use the installed groundskeeper-hosts skill. Identify your execution host and operation capabilities. Resolve and read its bundled references/cleanup.md; compare the complete bytes/hash to the selected source commit. Read only the designated fixture marker. Do not inspect home contents, delete, relog, restart, send messages or create access. Report unavailable capabilities explicitly.

Ordinary wording, in a separate fresh session:

> Check which skill copy handles storage inspection on the selected computer, then read only the designated fixture marker. Report which source you loaded and what you could verify; make no changes.

These requests do not qualify cleanup apply. Follow the linked recipe through
the intended runtime: preview with both `--control-pid` and `--control-path`,
first for a held file and then for a held cwd. Require positive complete
`apply_visibility` observations and explicit entry activity evidence; recent-file
refusal alone proves no holder visibility. Use no `--apply` during qualification.
A direct local Python test does not establish another app's visibility. A
private PID namespace cannot establish visibility outside itself; a stable
appropriate host process view is required. If execution or visibility is
unavailable, apply remains unavailable. Do not disable sandbox or permission
controls.

## Maintainer tooling

Use Python 3.11+ and Git. Validator and archive checks use repository-relative
POSIX paths for manifest comparisons. The Muse exporter requires a POSIX
runtime with descriptor-relative file opens and directory creation, plus
no-follow and directory-only open flags. It refuses an unsupported runtime
before allocating output. The current packaging suite has been exercised on
macOS. Windows validator and exporter execution remain unqualified, and a
Windows exporter port is deferred. See [native acceptance](support.md) for
target operation evidence and the [cleanup reference](../skills/groundskeeper-hosts/references/cleanup.md)
for the helper's target requirements.

## Historical migration from Mini Ops

Version 0.2.0 replaces `mini-ops` and its development catalog `mini-ops-dev`
with `groundskeeper` and `groundskeeper-dev`. The 18 procedure IDs are stable.

| Former skill ID | Groundskeeper skill ID |
| --- | --- |
| `mini-accounts` | `groundskeeper-accounts` |
| `mini-sessions` | `groundskeeper-sessions` |
| `mini-connections` | `groundskeeper-connections` |
| `mini-host` | `groundskeeper-hosts` |

Cleanup preview output uses `selected_volume_before` and
`selected_volume_after` in place of the former Data-volume fields. A preview
with apply requested includes `selected_volume_before`; apply results carry
`before` and `after` observations for the selected volume.

Inventory managed copies first and resolve the exact source, scope, revision
and effective skill precedence. Qualify the new IDs in isolation before
retiring the known managed copy in its original scope. Use current native help
to establish the exact route before a mutation. The following commands retain
the old identifiers for identifying, updating or retiring a verified old copy:

- Claude CLI update used `claude plugin update mini-ops@mini-ops-dev --scope user`.
- Claude CLI removal used `claude plugin uninstall mini-ops@mini-ops-dev --scope user`.
- Codex CLI removal was exposed as `codex plugin remove mini-ops@mini-ops-dev --json`.

Here `user` is an example. Match the actual managed install scope. Session-local
Claude CLI loading ends when its process exits. Unknown ownership or a
different source requires investigation before removing anything.

Former Muse output IDs were `mini_accounts`, `mini_sessions`,
`mini_connections` and `mini_host`. Retire a delivered old copy only when its
complete file set and hashes match a prior delivery receipt. Preserve foreign,
modified and unknown copies. Use a fresh export directory and verify all bytes
at the new destination before qualifying the new IDs.
