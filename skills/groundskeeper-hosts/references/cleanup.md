# Guarded scratch cleanup

**V1 preserves all Git/worktree data, including clean pushed clones.** It does not classify clean repositories for deletion. Home or ancestor Git metadata also blocks apply. Partial/ambiguous Git layouts and incomplete discovery preserve.

This is an explicitly requested cleanup procedure, never an automatic response to low disk space. Use only the bundled [Python helper](../scripts/cleanup.py). If it is unavailable, report cleanup unavailable and preserve entries. There is no raw `rm`, Trash, UI deletion, permission-repair or manual-checklist substitute, including instructions to perform such a fallback elsewhere.

## Host, selection and preview

Resolve the package path from the actual loaded installation. Invoke the helper with Python 3.11 or later. The platform/runtime guard accepts Darwin or Linux with the required fd/no-follow/symlink-resistant operations. Unsupported platforms, including Windows, are refused before enumeration. Linux apply requires a verified local ext4 mount containing the selected home. Before apply, qualify the actual target runtime with real non-deleting probes that observe a held file, a held cwd and an independently identified same-user control outside the helper's process tree and invocation ancestry. Evidence from another runtime or an ext4 label alone does not qualify the target. It reports actual hostname, user and canonical passwd home; the caller must confirm these match the requested host/user before apply. The production CLI has no root override. Run a verified copy on the requested target itself. A controller's home is a different target.

Preview example, using the resolved installed package path:

```sh
python3 /absolute/installed-pack/skills/groundskeeper-hosts/scripts/cleanup.py --prefix .scratch-example-
```

No selection means no action. Use repeated literal `--entry NAME` or one `--prefix PREFIX`, never both. Prefixes, including `.scratch-example-`, are preview-only. Apply requires explicit repeated names from a preview; newly appearing prefix matches remain unselected. Each name must exactly match a top-level listing entry. Empty/whitespace, dot/dot-dot, absolute, traversal and separator names are rejected rather than normalized.

Preview reports each selected entry's no-follow type, logical size, modification time and skip reasons. Native probes observe the filesystem containing the selected home. The preview reports `selected_volume_before`. A preview-only run also emits `selected_volume_after`. Apply emits a result with `before` and `after` observations. The preview keys replace the earlier Data-volume names. Report the observed path and filesystem where available. Apply requires complete prerun volume evidence and repeats eligibility checks. Report before/after free space separately from logical sizes.

The helper preserves `.codex`, `.claude`, `.ssh`, `.gnupg`, `.config`, `.local`, `Library`, the current workspace and supplied `--protect PATH` entries by name and filesystem identity. Identify other relevant application-state roots and durable work in scope before preview and supply their verified paths explicitly. Preserve candidates with uncertain ownership. Missing or ambiguous protections abort.

## Eligibility and process visibility

The bounded no-follow walk preserves a candidate for Git/worktree/bare/partial metadata, hard-linked objects, mount/device boundaries, sockets/FIFOs/devices, unknown types, any regular file modified in the preceding 24 hours, protected/current-session ownership, foreseeable directory permission problems, identity changes or incomplete checks. Immutable and append-only attributes preserve candidates. Linux checks mount information and descriptor mount identity, including same-device bind mounts, and reads filesystem attributes. It runs no Git command. Top-level regular/special files are preserved.

The helper uses bounded `lsof` and `ps axww` probes, preserving any open file, cwd or command reference. No broad ancestor exclusion is allowed. Only its own positively identified inspector PID is excluded. Failure, warning, timeout, truncated/malformed output or blind visibility is not “idle.”

On the tested Darwin lsof 4.91, `lsof -nP -Fpcfn +D <fixture>` returned exit **1 both for empty results and valid held-file/cwd records**. Complete recognized records with exit 0 or 1 mean observed use. Exit 1 with empty stdout/stderr means observed none, subject to the separate visibility gate. Exit 0 with empty output was unqualified. Any stderr, other status, malformed or partial records means incomplete. These interpretations were exercised on disposable trees, not inferred from exit status alone.

Disposable native Linux testing on ext4 with kernel 6.12 (aarch64), Python 3.11.2 and lsof 4.95 observed selected stale deletion, preservation of recent, held-file and held-cwd entries, same-device file and directory bind mounts, and unchanged outside sentinel bytes and mode. Native attribute reads were exercised; setting immutable flags was unavailable, with flag refusal covered by injected tests. The isolated test runtime does not qualify a different host/app. On ordinary Docker mounts lsof warnings produced a refusal. Preserve that refusal; the disposable namespace is test infrastructure.

Apply needs an independently identified same-user positive control outside the helper's descendants and invocation ancestry. Supply its PID and the absolute file or cwd it is known to hold:

```sh
python3 /absolute/installed-pack/skills/groundskeeper-hosts/scripts/cleanup.py \
  --entry .scratch-example-a --entry .scratch-example-b --protect /absolute/active-workspace \
  --control-pid 12345 --control-path /absolute/known-control-file --apply
```

Those names/PID are examples, not targets to copy. Establish the real control and its ownership first. The helper verifies UID, process/start identity, ancestry, expected lsof path and rechecks visibility before deletion. No control, failed control or changed control means preserve. Seeing one control proves limited visibility, not complete visibility or continuing quiescence. Do not weaken a sandbox or broaden permissions to make it pass.

## Links, deletion and outcomes

A selected top-level symlink is identified before directory probes and preserved: v1 has no identity-bound unlink primitive, so apply is unavailable for that entry. Preview still reports no-follow metadata and link-only process checks. No `find`, `lsof +D` or walk may target its referent. Do not substitute a manual unlink. Descendant symlinks inside an eligible directory are not followed; outside bytes and modes remain outside the operation.

Deletion uses retained directory descriptors and the standard library's symlink-resistant primitive, with final identity and eligibility checks. It is not literal `rm -rf`, a transaction or a guarantee against arbitrary concurrent writers. Observable changes stop remaining work. Report partial original-tree deletion honestly if a replacement or permission failure occurs after some children were removed. Never repair permissions or retry blindly.

The final removal of an emptied top-level name is not atomic with its identity check. An empty replacement arriving at that exact call may be removed; retained-descriptor checks then detect a still-linked original, report partial and stop later entries. Recursive deletion stays bound to the inspected directory. Do not describe this as safe against arbitrary hostile concurrent renames.

Results are `deleted`, `skipped`, `partial` or `failed`, with each original size and reason. Confirm actual selected removal and report remaining entries and free-space observations. A successful test on disposable roots does not qualify the helper inside another app: that runtime separately needs a non-deleting real probe test with an independently visible control. H3 apply stays unavailable until that evidence exists.
