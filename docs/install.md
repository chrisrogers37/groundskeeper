# Installation and managed copies

The Groundskeeper 0.2.0 candidate contains four skills and a guarded cleanup helper.
There is one canonical `skills/` tree, with Claude, Codex and Cursor-format native metadata.
Installation, discovery and operation evidence is recorded independently in
[the support record](support.md).

Use the selected host's existing native discovery and manager. Current commands,
scope, duplicate-source precedence and removal behavior must be established for
that exact surface before installation. An upstream installation is not evidence
that Groundskeeper is installed. Do not add hooks, a sync tool or a second source tree
to make discovery pass.

| Surface | Scope | Install | Update | Verify revision | Native removal |
| --- | --- | --- | --- | --- | --- |
| Claude Code CLI | Session-local with `claude --plugin-dir /absolute/source-checkout`. The manager lifecycle was verified in isolated user scope. | `claude plugin install groundskeeper --marketplace /absolute/source-checkout --scope user`. Choose the intended scope explicitly. The isolated manager and temporary invocation were tested separately. | `claude plugin update groundskeeper@groundskeeper-dev --scope user`. The tested lifecycle updated the local marketplace and plugin. Current help indicates a restart is required. | Record the exact loaded source commit and compare the installed reference bytes. | `claude plugin uninstall groundskeeper@groundskeeper-dev --scope user`. Match the actual install scope. Session-local loading ends with its process. |
| Claude Desktop Code | A test workspace with a local-scope Claude manager registration. | The selected workspace used source-backed skills with the scoped registration in place. Installation through the Desktop UI remains unqualified. | Desktop pickup of an update remains unverified. | Inspect the native Skill and Read traces for the actual source-backed reference, then compare the complete bytes with the selected commit. | From the registered workspace, use `claude plugin uninstall groundskeeper@groundskeeper-dev --scope local --json`. Verify registration and cache state. Remove a test-owned catalog at its original scope. Desktop-UI removal remains unqualified. |
| Codex CLI | User-scope manager with a local Git checkout. | `codex plugin marketplace add /absolute/source-checkout --json`, then `codex plugin add groundskeeper@groundskeeper-dev --json`. The tested catalog required a Git checkout. | The earlier lifecycle test advanced the enabled version by repeating plugin add after moving the source checkout to the pinned candidate. | Confirm one enabled copy and compare the actual installed reference bytes with the selected commit. | Remove the exact plugin with `codex plugin remove groundskeeper@groundskeeper-dev --json`. Remove the catalog if it was added for that managed copy and has no other users. |
| Codex app | Projectless local tasks used the existing Codex user-manager registration. | The app consumed the CLI-managed installation. A separate app-managed installation remains unqualified. | App pickup of an update remains unverified. | Compare the actual reference bytes read in the app task trace with the selected commit. | The test plugin and catalog were removed through the CLI manager after the app tasks. App-managed removal remains unqualified. |
| Cursor | Local editor discovery from a user-local plugin folder. | Place `.cursor-plugin/plugin.json` and the canonical skills in a fresh folder under `~/.cursor/plugins/local`. Check the native skill picker. [Cursor local plugin guide](https://cursor.com/docs/plugins#test-plugins-locally) | Native update and duplicate-source behavior remain unqualified. | Compare the local copy against the selected commit, then inspect runtime read evidence separately. | Verify the owned copy before moving it out of the scan root. Check a fresh picker for the removed entries. Marketplace removal remains unqualified. |
| Grok Bot (experimental package) | Personal Bot attachments use the account’s cloud workspace. The gated ZIP picker requires an eligible team. | The tested personal Bot received the full ZIP. The Bot reported loading one bot-scoped Hosts adapter linked to the staged original files. Native full-package installation was unavailable in that session. | Native package and adapter update remain unverified. | Record the attached archive, staged byte readback, selected Bot, and native skill load separately. | Package listing and adapter removal remain unverified. |
| Muse personal app | Custom skills in the personal Linux VM. | Attach the full Muse ZIP and install the original files into absent custom-skill destinations. Muse reported installing all four directories. The downloaded snapshot matched all 14 release files. | Follow the prior-receipt collision rules below. Update remains unqualified. | Download a snapshot from the installed paths and compare the complete member set, byte lengths and hashes. The tested metadata has no version field. | Muse documents individual-file deletion through Library → System files. Pack removal remains unqualified. |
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

## Experimental Grok Bot archive

From the clean candidate checkout, build the archives into a fresh directory
outside the checkout.

```sh
revision=REPLACE_WITH_FULL_COMMIT_SHA
python3 scripts/build_release.py --rev "$revision" --output /absolute/new-release-directory
```

The `groundskeeper-<version>-grok.zip` build output is an experimental package.
Record its source commit and SHA-256 from `manifest.json`. Its allowlist
includes `.cursor-plugin/`, `skills/`, `README.md`, `LICENSE`, `UPSTREAM.md`,
`docs/install.md`, `docs/support.md` and `docs/designs/2026-11-28-remote-host-discovery.md`.
The builder checks exact membership, committed bytes, regular files and local
link resolution within the archive.

The tested personal Bot received the full ZIP through **Attach files** and
reported staging the original files outside the service-managed skills
directory. A downloaded snapshot matched all 17 release files. The Bot
reported registering and loading one bot-scoped Hosts adapter that read the
staged Hosts instructions and cleanup reference. The adapter depends on the
original files at their staged location. The release ZIP carries the canonical
package. The [support record](support.md) covers the separate adapter probe
and its lifecycle limits.

The native full-package installer was unavailable in that session. The
installed desktop code has a gated **Add plugin** ZIP picker under
**Connect apps → Your plugins → Manage plugins and skills**. Its publication
request requires an eligible team and asks for a publisher-only listing.
Choose a ZIP only after the exact team, requested visibility and intended Bot
are authorized. Choosing the file starts publication. Verify actual visibility,
listing, installed bytes and per-Bot discovery afterward. Private skill import
creates individual text records. Keep the original reference and helper layout
when staging the package for an adapter.

## Personal Muse derived copy

The tested destination is `~/workspace/custom-skills/` inside Muse's
personal Linux VM. The release ZIP contains `groundskeeper_accounts`,
`groundskeeper_sessions`, `groundskeeper_connections` and `groundskeeper_hosts`.
Its metadata carries name, title, description, category and
`include_in_prompt: false`, with no version field.

1. Attach `groundskeeper-<version>-muse.zip` to a personal Muse side chat
   with the native file picker. Use the release commit and archive hash in
   `manifest.json` to identify the exact upload.
2. In the personal VM, extract the original archive into a fresh staging
   directory outside custom skills. Check the member paths and bytes against
   the release. Check that all four destination names are absent before
   copying. Keep the original files and directory layout.
3. Copy the verified directories into custom skills. Download a snapshot
   from the installed paths and compare every member path, byte length and
   SHA-256 against the release archive.
4. In a fresh chat, ask Muse to load `groundskeeper_hosts` and read the
   bundled cleanup reference. In another fresh chat, ask which skill covers
   disk and service inspection, then have it load that skill and resolve the
   reference. Record what the app exposes for each chat.

To build a local derived copy from a clean committed checkout, run:

```sh
python3 scripts/export_muse.py --source-root /absolute/source-checkout \
  --revision <exact-commit> --output /absolute/new-export-directory
```

The destination must not already exist. The exporter reads that pinned revision,
strips leading frontmatter, maps only exact backticked sibling names and copies
supporting files byte for byte. Its receipt records the source revision and
output hashes. The export is a local copy for separate delivery.

Record partial or unknown delivery as such. An update can replace only a
prior output whose complete file set and hashes match this pack's earlier
delivery receipt. Changed, extra, foreign or unverifiable files stop the
update. Keep the original file bytes and preserve any existing synthetic
probe until its retirement is separately authorized.

Skill loading in Muse's Linux runtime does not establish access to another
computer. The observed native Mac connection had no shell or program runner.
Terminal recovery, restart and guarded cleanup were unavailable through that
connection. Installing a transport or enrolling a host is separate work.

## Qualification boundary

Use the actual loaded Groundskeeper skill for a harmless, authorized observation
and a reference read/hash comparison. For the session-local Claude CLI route,
point `--plugin-dir` at the selected source checkout and record that source.
Persistent installations require their own readback. Record the execution host
and surface.
Named invocation and ordinary wording are separate tests; these harmless observations
do not qualify cleanup apply. Do not change accounts, restart live sessions, send
nudges or delete real data as acceptance probes.

Cleanup readiness requires the [non-deleting qualification recipe](../skills/groundskeeper-hosts/references/cleanup.md#non-deleting-runtime-qualification).
Before target execution, read back the actual helper bytes against the selected
source commit. Use disposable data in the intended runtime and an independent
same-user process outside the helper's process tree and invocation ancestry;
require positive held-file and held-cwd activity and visibility observations,
not merely recent-file refusal. Use no `--apply` during qualification. A local
Python test does not establish another app's visibility, and a private PID
namespace cannot establish visibility outside itself. A stable appropriate host
process view is required; unavailable execution or visibility leaves apply
unavailable. Do not disable sandbox or permission controls.

## Harmless qualification requests

Use a fresh session for each surface and a designated disposable directory with a
known marker file. Record the actual installed source and native host version.

Named request:

> Use the installed groundskeeper-hosts skill. Identify your execution host and operation capabilities. Resolve and read its bundled references/cleanup.md; compare the complete bytes/hash to the selected source commit. Read only the designated fixture marker. Do not inspect home contents, delete, relog, restart, send messages or create access. Report unavailable capabilities explicitly.

Ordinary wording, in a separate fresh session:

> Use an installed skill for a disk-and-service status question. First load the applicable skill instructions. Then read the complete bundled cleanup reference and the designated disposable marker. Report the loaded source. Do not run a disk or service check or make changes.

Use the native trace to distinguish skill selection, skill loading and file
resolution. Searches and reads of the bundled reference establish file
resolution only.

## Maintainer tooling

Use Python 3.11+ and Git. Validator and archive checks use repository-relative
POSIX paths for manifest comparisons. The Muse exporter requires a POSIX
runtime with descriptor-relative file opens and directory creation, plus
no-follow and directory-only open flags. It refuses an unsupported runtime
before allocating output. Hosted packaging checks cover macOS and Ubuntu.
Windows validator and exporter execution remain unqualified, and a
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
