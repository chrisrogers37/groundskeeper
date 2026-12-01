# Installation and managed copies

Groundskeeper contains four skills and a guarded cleanup helper.
There is one canonical `skills/` tree, with Claude, Codex and Cursor-format native metadata.
Installation, discovery and operation evidence is recorded independently in
[the support record](support.md).

Use the selected host's existing native discovery and manager. Current commands,
scope, duplicate-source precedence and removal behavior must be established for
that exact surface before installation. An upstream installation is not evidence
that Groundskeeper is installed. Do not add hooks, a sync tool or a second source tree
to make discovery pass.

## Get a pinned release

Published [releases](https://github.com/chrisrogers37/groundskeeper/releases)
and source are public; downloading them does not require a GitHub login.
Select an exact release tag and its full source commit, then download
`manifest.json` and the appropriate source, Grok Bot or Muse ZIP from that
release. Check the tag's resolved commit against `source_commit` in the
manifest and verify the archive's byte length and SHA-256. Keep these pins
and verified assets in the install receipt. Follow the surface-specific
archive checks and native installation steps below before extracting or
changing an installed copy.

For native managers that require a Git checkout, clone the public repository
and check out the selected full commit. The source ZIP is not a Git checkout.
Private forks and unpublished drafts still require existing authorized access;
changing repository visibility is not an installation step.

## Native routes

| Surface | Scope | Install | Update | Verify revision | Native removal |
| --- | --- | --- | --- | --- | --- |
| Claude Code CLI | Session-local with `claude --plugin-dir /absolute/source-checkout`. The manager lifecycle was verified in isolated user scope. | `claude plugin install groundskeeper --marketplace /absolute/source-checkout --scope user`. Choose the intended scope explicitly. The isolated manager and temporary invocation were tested separately. | `claude plugin update groundskeeper@groundskeeper-dev --scope user`. The tested lifecycle updated the local marketplace and plugin. Current help indicates a restart is required. | Record the exact loaded source commit and compare the installed reference bytes. | `claude plugin uninstall groundskeeper@groundskeeper-dev --scope user`. Match the actual install scope. Session-local loading ends with its process. |
| Claude Desktop Code | A test workspace with a local-scope Claude manager registration. | The selected workspace used source-backed skills with the scoped registration in place. Installation through the Desktop UI remains unqualified. | Desktop pickup of an update remains unverified. | Inspect the native Skill and Read traces for the actual source-backed reference, then compare the complete bytes with the selected commit. | From the registered workspace, use `claude plugin uninstall groundskeeper@groundskeeper-dev --scope local --json`. Verify registration and cache state. Remove a test-owned catalog at its original scope. Desktop-UI removal remains unqualified. |
| Codex CLI | User-scope manager with a local Git checkout. | `codex plugin marketplace add /absolute/source-checkout --json`, then `codex plugin add groundskeeper@groundskeeper-dev --json`. The tested catalog required a Git checkout. | The earlier lifecycle test advanced the enabled version by repeating plugin add after moving the source checkout to the pinned candidate. | Confirm one enabled copy and compare the actual installed reference bytes with the selected commit. | Remove the exact plugin with `codex plugin remove groundskeeper@groundskeeper-dev --json`. Remove the catalog if it was added for that managed copy and has no other users. |
| Codex app | Projectless local tasks used the existing Codex user-manager registration. | The app consumed the CLI-managed installation. A separate app-managed installation remains unqualified. | App pickup of an update remains unverified. | Compare the actual reference bytes read in the app task trace with the selected commit. | The test plugin and catalog were removed through the CLI manager after the app tasks. App-managed removal remains unqualified. |
| Cursor | Local editor discovery from a user-local plugin folder. | Place `.cursor-plugin/plugin.json` and the canonical skills in a fresh folder under `~/.cursor/plugins/local`. Check the native skill picker. [Cursor local plugin guide](https://cursor.com/docs/plugins#test-plugins-locally) | Native update and duplicate-source behavior remain unqualified. | Compare the local copy against the selected commit, then inspect runtime read evidence separately. | Verify the owned copy before moving it out of the scan root. Check a fresh picker for the removed entries. Marketplace removal remains unqualified. |
| Grok Bot (personal private skills) | Four user-scope records and one pinned release in the account’s shared cloud workspace. | Verify the selected GitHub release or attached ZIP, then stage the originals and reuse or register the four private skills using the [Grok Bot steps](#grok-bot-private-skill-installation). | Stage and verify the next commit before updating the exact four owned records. Disposable four-record update verified; see the lifecycle steps below. | Compare all downloaded staged members and check native skill loading in fresh Bots. | Remove only the recorded user-scope entries. Verify removal before retiring their staged release. Disposable native removal verified; preserve shared stages. |
| Muse personal app | Custom skills in the personal Linux VM. | Attach the full Muse ZIP and install the original files into absent custom-skill destinations. Muse reported installing all four directories. The downloaded snapshot matched all 14 release files. | Use the receipt-matched custom-directory route below; verified with four disposable fixtures. | Download a snapshot from the installed paths and compare the complete member set, byte lengths and hashes. The tested metadata has no version field. | Use recoverable Trash for the four receipt-matched custom directories, then verify fresh discovery; tested with disposable fixtures. |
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

## Managed install inspection

Compare each copy before installing, updating or removing it.

| Previously owned state | Intended state | Current native state |
| --- | --- | --- |
| Prior verified receipt and pinned assets establish ownership. For Grok, require the exact account library, ID, name, scope, decoded description and complete pointer body. For Muse, require the custom-directory identity and every member path, byte length and SHA-256. | The verified intended payload and compatible guide establish the desired values. For Grok, take the decoded description from the intended original and construct the full pointer for the intended pin, retaining the owned ID on update. For Muse, derive the directory layout and complete inventory from the verified ZIP. | Read the same fields through the authoritative native route for the selected target. Verify absence through that route. Missing fields or stale results leave the affected copy unavailable. |

If a legacy receipt lacks a field, reconstruct the prior state only from
exact verified prior assets, independently trusted native readback, and
ownership evidence. A loaded pointer body or synced mirror cannot supply a
missing service catalog field. Preserve the original receipt. If a required
field remains unavailable, report it and hold the affected write.

Classify each copy as verified prior-owned, intended-owned, positively
absent, foreign or unavailable. Same-release recovery reuses exact owned
survivors and installs only positively absent entries through the authorized
route. Preserve foreign copies. For Muse, a receipt-matched old directory in
a verified recoverable location and a positively absent destination can be
the expected intermediate state.

Verify the full set before writing. Use a native conditional write with the
verified expected state when the surface exposes one. Otherwise coordinate
an authorized single-writer window, refresh the exact target and expected
state immediately before each write, and disclose that a concurrent edit
could still occur between read and write. Hold if state, ownership or
permission becomes uncertain.

A mixed, conflicting or unknown outcome pauses writes. Use bounded, fresh
read-only observations to classify every affected copy and report its stage.
Continue only the remaining explicitly authorized transitions once all copies
are classified and their exact preconditions are current. Never replay a write
with an unknown outcome. Preserve prior assets and receipts while reconciling.

Keep private before/after receipts for install and update. Record the guide
revision, source and archive pins, target identity, native route and observed
time, complete observed fields or inventories, per-copy stage and outcome.
Include stage or recovery locations and any missing readback. Keep receipts
and verified assets available outside the managed environment.

## Grok Bot private skill installation

Use this section to install or recover Groundskeeper in a personal Grok Bot.
The four user-scope private skills point to original files in the account’s
shared `/workspace`. Give the selected Bot two explicit pins.

- **Compatible install guide commit** `<full-guide-commit>` at
  https://github.com/chrisrogers37/groundskeeper/blob/<full-guide-commit>/docs/install.md#grok-bot-private-skill-installation
- **Intended payload source commit** `<full-payload-commit>` and release tag
  `<release-tag>` if known. For recovery, use the release established by the
  existing records or saved receipt.

A branch link serves to discover guidance. Resolve it to an immutable revision
and verify that revision before use. If the commits differ, check the guide
against the verified payload for the operation, intended layout and exact
fields. Hold native writes if compatibility cannot be established. If GitHub
access is unavailable, the operator can supply the verified guidance and
matching verified release assets.

1. **Get the pinned release.** Inspect the selected public release, or use
   existing authorized access for a private fork or draft. Download `manifest.json` and
   `groundskeeper-<version>-grok.zip` into fresh staging. Check the exact
   release tag and resolve it to the selected full commit. If a draft has
   release metadata before its tag ref exists, check `targetCommitish` for
   the full commit instead. If an older pointer has the commit but no tag,
   inspect the authenticated release list, including visible drafts. Choose
   a release only if exactly one matches the pinned commit. If none or more
   than one matches, ask for the selected tag or verified release assets.
   Keep the commit pin throughout; a latest-release lookup cannot select it.

   For a published release, its asset links work without authentication:

   ```text
   https://github.com/chrisrogers37/groundskeeper/releases/download/<release-tag>/manifest.json
   https://github.com/chrisrogers37/groundskeeper/releases/download/<release-tag>/groundskeeper-<version>-grok.zip
   ```

   If using the GitHub CLI, use its existing authorized login:

   ```sh
   gh release view '<release-tag>' --repo chrisrogers37/groundskeeper \
     --json tagName,targetCommitish,isDraft
   gh release download '<release-tag>' --repo chrisrogers37/groundskeeper \
     --pattern manifest.json --pattern 'groundskeeper-*-grok.zip' \
     --dir '/absolute/fresh-staging-directory'
   ```

   An authorized GitHub release asset API can also supply the files. If
   private access is required but unavailable, ask the user to sign in through
   GitHub’s normal flow. If the selected release cannot be reached, the user
   can attach the verified ZIP and matching manifest through **Attach files**.
   Verify attached assets against a trusted prior receipt or digest, or
   obtain them from the user’s selected verified source. A local build can
   supply both assets from the user’s verified clean checkout using
   `python3 scripts/build_release.py --rev <full-commit> --output <fresh-directory>`.
   The GitHub tag and release metadata checks apply to GitHub downloads.
2. **Verify the archive and check for collisions.** Require the manifest’s
   `source_commit` to match the selected full commit and compute the ZIP’s
   length and SHA-256 before comparing them with its `artifacts` entry.
   Inspect the ZIP member list before extraction. Require distinct relative
   paths and regular-file entries. Reject links, file/directory collisions,
   absolute paths and `.` or `..` path components. Reject a destination with
   symlinks in its path. Inspect the four canonical names
   below in the native library using the
   [managed install inspection](#managed-install-inspection). Decode YAML
   quoted or folded descriptions before comparing values. For example,
   `>-` denotes folded scalar formatting. Compare the prior description
   and full pointer with the verified old copy when establishing ownership.
   Preserve conflicts and hold if ownership or a required field is uncertain.
   Confirm the intended cloud computer is reachable and consistently identified
   before staging. Stop if its identity or the release path is unverifiable.
3. **Stage the original files and resolve the four records.** If absent,
   extract the verified files to `/workspace/groundskeeper/releases/<commit>/`
   with the original paths and bytes. If that directory already matches
   the complete archive, reuse it. Download a snapshot and compare all
   member paths, byte lengths and SHA-256 hashes with the verified archive.
   Reuse verified owned survivors pointing at that exact release. If both the original directory and the records match,
   verify the existing install and leave its files and records unchanged.
   Within the authorized install,
   use the native private-skill editor (`UpdateSkill`, scope `user`) to create
   only positively absent records. The canonical names are `groundskeeper-accounts`,
   `groundskeeper-connections`, `groundskeeper-hosts` and
   `groundskeeper-sessions`. Copy each original `SKILL.md` frontmatter
   description. Its body should name the commit and direct the Bot to read
   and follow `/workspace/groundskeeper/releases/<commit>/skills/<name>/SKILL.md`.
   Resolve relative references from that original skill’s directory. Include
   the repository, compatible guide commit and immutable URL, and intended
   payload commit and tag when known in new pointers. Reuse verified older
   pointers when the only difference is absent recovery details. If an original or required
   file is missing, report the skill unavailable. Follow the recovery guide only
   when the user asks to install or recover the pack. Keep canonical
   instructions in the pinned files and leave the service-managed workflow
   directory untouched.
4. **Verify catalog state and native loading.** Read back the complete native
   catalog fields before recording a complete install. In the current Bot,
   load all four skills by
   name, report their pinned source paths and compare the bundled references
   with the original hashes. Use an existing authorized second Bot if
   checking cross-Bot discovery. The account library and each Bot’s
   enablement are separate. If needed, use **Connect apps → connected count →
   Private skills**, then verify in that Bot. Read skill and reference files
   as data during installation verification, with no procedure or helper
   execution. Existing operation permissions still apply. Fresh-Bot ordinary
   wording and client restart are separate maintainer qualification checks.
   Keep a private receipt using the
   [managed install inspection](#managed-install-inspection). Include the
   repository, tag if known, archive digest, stage path and exact native IDs
   as observed. Record unresolved fields alongside verified loading.
   [Private skill library](https://docs.x.ai/grok-bot/skills-routines-and-automations#save-a-skill)

### Grok Bot update and removal

The user-scope library is shared across the account. Use distinct disposable
names and verified test stages for tests alongside a live install. Verify test
IDs differ from the live IDs before editing.

The acceptance Bot reported that native `Skill(name)` loading returns name
and body, `Skill(query)` exposes descriptions without scope, and
`UpdateSkill` writes or deletes and returns name and ID on write. No
authoritative exact-ID metadata or scope readback route was established;
the private-skills UI did not finish loading during the bounded check. Treat
the reported results as loader, discovery or write evidence as
appropriate. Hold strict update qualification and any write that requires
missing fields until an authoritative native route can verify them. Synced
workflow files are mirrors.

- **Update.** Verify the new release at a new pinned path. Compare all four
  owned IDs and their complete fields using
  [managed install inspection](#managed-install-inspection). Refresh the
  exact expected state before each write. Use native `UpdateSkill` with
  action `write`, the exact owned ID, the canonical name, scope `user`, the
  intended decoded description from the new original, and the complete new
  pinned body. The prior description is evidence of ownership. Verify all
  resulting catalog fields before recording a complete update. Separately
  verify fresh Bot discovery, loading, the selected pin and reference bytes.
- **Remove.** Match each exact ID and all owned fields before using
  `UpdateSkill` with action `delete`. Verify native absence and confirm
  each name fails to load and is absent from search in a fresh Bot with the
  relevant library enabled. Confirm an unrelated known-good skill loads.
- **Reconcile and retire.** Catalog and loader visibility can lag after a
  save. A partial, stale or unknown result pauses writes. Reconcile each ID
  as described in [managed install inspection](#managed-install-inspection).
  Keep both stages and prior receipts and verify shared consumers before
  retiring any stage. Preserve a stage while any record may need it.

Cloud Reset affects every Bot on the account. With explicit authorization,
checkpoint the Bots and verify off-computer backups before a single Reset
attempt. Once the app reconnects, record the cloud computer identity and
compare the skills and staged files with the backups before making changes.
If the computer is unavailable or successive reads identify different
computers, preserve both observations and stop after that attempt. Leave the
cloud files, skill records and backups intact until the target is verified.
See the [support record](support.md) for the observed lifecycle.

### Gated Grok Bot ZIP plugin picker

The native ZIP plugin installer was unavailable in the tested account. The
archive remains a candidate for the gated **Add plugin** picker under
**Connect apps → Your plugins → Manage plugins and skills**. Its publication
request requires an eligible team and asks for a publisher-only listing.
Choose a ZIP only after the exact team, requested visibility and intended Bot
are authorized. Choosing the file starts publication. Verify actual visibility,
listing, installed bytes and per-Bot discovery afterward.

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
   the release. Use [managed install inspection](#managed-install-inspection)
   to classify all four destinations. A fresh install requires all four to
   be absent. Same-release recovery reuses receipt-matched intended copies
   and copies only positively absent directories. Preserve conflicts and
   unavailable observations. Keep the original files and directory layout.
3. Copy only the verified missing directories into custom skills. Download a snapshot
   from the installed paths and compare every member path, byte length and
   SHA-256 against the release archive.
4. In a fresh chat, ask Muse to load `groundskeeper_hosts` and read the
   bundled cleanup reference. In another fresh chat, ask which skill covers
   disk and service inspection, then have it load that skill and resolve the
   reference. Record what the app exposes for each chat. Retain a private
   install receipt with the target, source pin, original paths, complete
   installed inventory and observed outcomes as defined in managed install
   inspection, including any unresolved fields.

To build a local derived copy from a clean committed checkout, run:

```sh
python3 scripts/export_muse.py --source-root /absolute/source-checkout \
  --revision <exact-commit> --output /absolute/new-export-directory
```

The destination must not already exist. The exporter reads that pinned revision,
strips leading frontmatter, maps only exact backticked sibling names and copies
supporting files byte for byte. Its receipt records the source revision and
output hashes. The export is a local copy for separate delivery.

### Personal Muse update and removal

For isolated testing alongside an installed pack, build fixture ZIPs with
distinct synthetic names. Match folder names to metadata names, update sibling
references before hashing, and use neutral descriptions to avoid routing
ordinary requests to fixtures.

- Use [managed install inspection](#managed-install-inspection) before update
  or removal. Compare each directory's identity, complete member set, byte
  lengths and hashes with the receipt for its recorded stage. Before its
  first update step, require the prior delivery receipt. During recovery,
  classify verified intended copies as complete and leave them in place;
  never move or copy them again. Before removal, require the current verified
  receipt. Hold if a member differs from every expected stage, is extra,
  foreign or unverifiable. Preserve unrelated directories and probes.
- For an update, stage and verify the new ZIP. Move only the receipt-matched
  old directories to a recoverable location outside discovery, then copy into
  the now-absent destinations. Compare the installed snapshot with the new ZIP.
  In a fresh chat, use native `skill_search` and load the actual skill bodies
  to confirm discovery and the new revision.
- For removal, use Muse's recoverable Trash for the exact receipt-matched
  directories. In a fresh chat, confirm all four names are absent from native
  `skill_search` and an unrelated known-good skill is still discoverable.
- Keep private before/after receipts for each folder, including its original
  path, verified inventory, recovery location and observed outcome. If a step
  is partial or unknown, pause and reconcile all relevant paths read-only.
  Mark a folder complete when its inventory matches the intended release.
  With current authority, continue copying when the destination is positively
  absent and its recovery source is verified. Hold for changed, partial or
  unknown destinations.

Skill loading in Muse's Linux runtime does not establish access to another
computer. The observed native Mac connection had no shell or program runner.
Terminal recovery, restart and guarded cleanup were unavailable through that
connection. Installing a transport or enrolling a host is separate work.

## Qualification boundary

For Grok Bot or Muse, a failed known-good discovery control leaves absence
inconclusive, so retain the staging and recovery copies.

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
