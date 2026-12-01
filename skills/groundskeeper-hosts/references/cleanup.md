# Guarded scratch cleanup

**V1 preserves all Git/worktree data, including clean pushed clones.** It does not classify clean repositories for deletion. Home or ancestor Git metadata also blocks apply. Partial/ambiguous Git layouts and incomplete discovery preserve.

This is an explicitly requested cleanup procedure, never an automatic response to low disk space. Use only the bundled [Python helper](../scripts/cleanup.py). If it is unavailable, report cleanup unavailable and preserve entries. There is no raw `rm`, Trash, UI deletion, permission-repair or manual-checklist substitute, including instructions to perform such a fallback elsewhere.

## Host, selection and preview

Resolve the hosts skill directory from the actual loaded installation. Invoke the helper with Python 3.11 or later. The platform/runtime guard accepts Darwin or Linux with the required fd/no-follow/symlink-resistant operations. Unsupported platforms, including Windows, are refused before enumeration. Linux apply requires a verified local ext4 mount containing the selected home. Before apply, use the non-deleting qualification below in the actual target runtime. Evidence from another runtime or an ext4 label alone does not qualify it. The helper reports actual hostname, user and canonical passwd home; confirm these match the requested host/user. The production CLI has no root override. A controller's home is a different target.

A verified target copy means readback of the actual `scripts/cleanup.py` bytes or SHA-256 matches that file at the exact selected source commit. A matching reference, filename or version establishes no helper identity. A fresh copy/transfer requires separate authorization and a fresh destination that preserves unknown existing files, followed by readback. Matching bytes does not qualify process visibility.

Preview example, using the resolved installed package path:

```sh
python3 /absolute/hosts-skill-directory/scripts/cleanup.py --prefix .scratch-example-
```

No selection means no action. Use repeated literal `--entry NAME` or one `--prefix PREFIX`, never both. Prefixes, including `.scratch-example-`, are preview-only. Apply requires explicit repeated names from a preview; newly appearing prefix matches remain unselected. Each name must exactly match a top-level listing entry. Empty/whitespace, dot/dot-dot, absolute, traversal and separator names are rejected rather than normalized.

Preview reports each selected entry's no-follow type, du-reported disk usage, modification time and skip reasons. Native probes observe the filesystem containing the selected home. The preview reports `selected_volume_before`. A preview-only run also emits `selected_volume_after`. Apply emits a result with `before` and `after` observations. Report the observed path and filesystem where available. Apply requires complete prerun volume evidence and repeats eligibility checks. Report before/after free space separately from du-reported disk usage.

The helper preserves `.codex`, `.claude`, `.ssh`, `.gnupg`, `.config`, `.local`, `Library`, the helper invocation cwd and supplied `--protect PATH` entries by name and filesystem identity. Before preview, supply a verified `--protect PATH` for each selected session workspace other than the invocation cwd, as well as other relevant application-state roots and durable work in scope. Preserve candidates with uncertain ownership. Missing or ambiguous supplied protections abort.

## Eligibility and process visibility

The bounded no-follow walk preserves a candidate for Git/worktree/bare/partial metadata, hard-linked objects, mount/device boundaries, sockets/FIFOs/devices, unknown types, any regular file modified in the preceding 24 hours, protected/current-session ownership, foreseeable permission problems, identity changes or incomplete checks. Immutable and append-only attributes preserve candidates. Darwin preserves ACL-bearing candidate roots and descendants. The retained home parent permits only known allow/deny ACL entries whose entire permission is deleting that parent itself; child-removal, mixed, unknown or unreadable ACLs refuse. No permission repair is performed. Linux checks mount information and descriptor mount identity, refusing mount points at or under the candidate, including same-device bind mount points. It does not map a source inside the candidate to bind mounts elsewhere: protect known bind sources with `--protect PATH` before preview. Filesystem attributes are checked separately. It runs no Git command. Top-level regular/special files are preserved.

The helper uses bounded `lsof` and `ps axww` probes, preserving any open file, cwd or command reference. No broad ancestor exclusion is allowed. Only its own positively identified inspector PID is excluded. A surviving launcher/wrapper command containing a selected name intentionally counts as a command-line reference. Invoke the helper directly from a separate terminal so target names are not left in a parent wrapper's arguments; do not exclude ancestors to force eligibility. Non-ASCII or nonprintable selected basenames make activity incomplete because process rendering may hide their spelling; such characters in a parent path alone are not this refusal. Failure, warning, timeout, truncated/malformed output or blind visibility is not “idle.”

Historical Darwin lsof 4.91 testing found `lsof -nP -Fpcfn +D <fixture>` returned exit **1 both for empty results and valid held-file/cwd records**. Complete recognized records with exit 0 or 1 mean observed use. Exit 1 with empty stdout/stderr means observed none, subject to the separate visibility gate. Exit 0 with empty output was unqualified. Any stderr, other status, malformed or partial records means incomplete. These interpretations were exercised on disposable trees, not inferred from exit status alone; they do not qualify this revised helper in a new runtime.

Historical disposable Linux testing on ext4 with kernel 6.12 (aarch64), Python 3.11.2 and lsof 4.95 observed selected stale deletion, preservation of recent, held-file and held-cwd entries, same-device file and directory bind mounts, and unchanged outside sentinel bytes and mode. Native attribute reads were exercised; setting immutable or append-only flags was unavailable. This isolated test runtime does not qualify the revised source or a different host/app. On ordinary Docker mounts lsof warnings produced a refusal. Preserve that refusal; the disposable namespace was test infrastructure.

## Non-deleting runtime qualification

Use the verified helper through the intended runtime, in the stable host process/mount view needed for the eventual operation. A same-user sibling visible only inside a private PID namespace proves nothing about processes outside it. If relevant holders may be hidden by namespaces or runtime restrictions, apply remains unavailable; do not weaken permissions or sandboxing.

1. In a separate authorized terminal on the target, create two fresh disposable top-level entries in canonical passwd home and keep one same-user process holding both a file and a cwd. The control must be outside the helper's descendants and invocation ancestry. Each invocation allocates unique names, prints those names and the control identity/paths, and leaves the fixtures in place. For another qualification or an expired control, invoke it again and use the newly printed names; do not reuse earlier fixtures:

   ```sh
   python3 - <<'PY'
   import os, pwd, tempfile, time
   from pathlib import Path
   home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
   file_dir = Path(tempfile.mkdtemp(prefix='.scratch-qualification-file-', dir=home))
   cwd_dir = Path(tempfile.mkdtemp(prefix='.scratch-qualification-cwd-', dir=home))
   with (file_dir / 'held').open('x') as held:
       os.chdir(cwd_dir)
       print(f'pid={os.getpid()} uid={os.getuid()}', flush=True)
       print(f'file_entry={file_dir.name} control_file={held.name}', flush=True)
       print(f'cwd_entry={cwd_dir.name} control_cwd={os.getcwd()}', flush=True)
       time.sleep(900)
   PY
   ```

2. Independently identify that live same-user control and its actual file/cwd. From another terminal through the intended helper runtime, run these two previews directly. Replace `FILE_ENTRY`, `CWD_ENTRY`, `CONTROL_PID` and the control paths with the names, PID and absolute paths printed by this holder invocation, and resolve the verified helper directory and protected workspace:

   ```sh
   python3 /absolute/hosts-skill-directory/scripts/cleanup.py \
     --entry FILE_ENTRY --entry CWD_ENTRY \
     --protect /absolute/active-workspace \
     --control-pid CONTROL_PID --control-path /absolute/printed-control-file
   python3 /absolute/hosts-skill-directory/scripts/cleanup.py \
     --entry FILE_ENTRY --entry CWD_ENTRY \
     --protect /absolute/active-workspace \
     --control-pid CONTROL_PID --control-path /absolute/printed-control-cwd
   ```

3. Each preview with both control arguments emits `apply_visibility: {complete, value, reason}`. Require complete, positive visibility for the held file and held cwd observations. Check each entry's activity reason for `open file or cwd activity`; a recent-file skip or `command-line reference (including invocation ancestors)` alone does not establish holder visibility. Verify fixture bytes remain unchanged, and record helper hash, runtime/process-view scope, source/time and both observations. Do not use `--apply` during qualification. End the control through its own terminal when finished; retain the fixtures unless their later cleanup is separately requested.

The entry names, PID and paths in the preview commands are placeholders, not real targets. Preview without the control pair reports `not qualified by preview; independent control not supplied`. A failed, changed or incomplete control preserves entries. The control path's final component must be a direct file/directory; parent paths are canonicalized and identity is checked. Successful controls prove bounded visibility, not complete visibility or continuing quiescence. Ordinary-host lsof warnings still refuse apply.

## Authorized apply

Before apply, confirm explicit user authorization for the selected literal entries, match the reported host and user to the request, verify the actual helper hash against the pinned source, review the selection preview and require both positive qualification previews in the intended target runtime. The operator establishes these prerequisites. The CLI reports its actual target and performs its current checks without validating prior receipts or user authority.

Supply the previewed literal `--entry` names, the same complete verified `--protect` set, and one independent same-user control pair. Keep the verified invocation cwd protection as well. The CLI rebuilds protections on every invocation; it does not retain them from preview. If the cwd, protected paths or selection changes, repeat preview with the complete intended protection set before apply. Give the PID and absolute file or cwd held by a process outside the helper's descendants and invocation ancestry.

```sh
python3 /absolute/hosts-skill-directory/scripts/cleanup.py \
  --entry .scratch-example-a --entry .scratch-example-b --protect /absolute/active-workspace \
  --control-pid 12345 --control-path /absolute/known-control-file --apply
```

Those names/PID are examples, not targets to copy. Establish the real control and its ownership first. The helper verifies UID, process/start identity, ancestry, expected lsof path and rechecks visibility before deletion. No control, failed control or changed control means preserve. Seeing one control proves limited visibility, not complete visibility or continuing quiescence. Do not weaken a sandbox or broaden permissions to make it pass.

## Links, deletion and outcomes

A selected top-level symlink is identified before directory probes and preserved: v1 has no identity-bound unlink primitive, so apply is unavailable for that entry. Preview still reports no-follow metadata and link-only process checks. No `find`, `lsof +D` or walk may target its referent. Do not substitute a manual unlink. Descendant symlinks inside an eligible directory are not followed; outside bytes and modes remain outside the operation.

Deletion uses retained directory descriptors and the standard library's symlink-resistant primitive, with final identity and eligibility checks. It is not literal `rm -rf`, a transaction or a guarantee against arbitrary concurrent writers. Observable changes stop remaining work. Report partial original-tree deletion honestly if a replacement or permission failure occurs after some children were removed. Never repair permissions or retry blindly.

The final removal of an emptied top-level name is not atomic with its identity check. An empty replacement arriving at that exact call may be removed; retained-descriptor checks then detect a still-linked original, report partial and stop later entries. Recursive deletion stays bound to the inspected directory. Do not describe this as safe against arbitrary hostile concurrent renames.

Results are `deleted`, `skipped` or `partial`, with each original du-reported disk usage and reason. `partial` means recursive removal began and may have removed some content; a refusal before removal is `skipped`. Later entries retain their own preview reasons and report `not attempted: stopped after <entry>: <cause>`. Confirm actual selected removal and report remaining entries and free-space observations. A disposable test does not qualify another app/runtime; H3 apply stays unavailable there until its separate non-deleting qualification succeeds.

## Reporting preserved entries

Preserve entries whenever a required check is incomplete or detects a blocker.
Give the requested host and include these fields in a row or bullet for each preserved entry.

- Exact requested path, or literal entry name if the path could not be resolved.
- `Preserved` or `skipped`, with the original `du`-reported usage or `unknown`.
- The concrete failed check and what it showed, such as an observed process cwd
  or an incomplete `lsof` check that leaves activity unknown.
- Observation source and time, or `unavailable` for missing evidence.

Ask whether to leave the entries preserved or make a bounded read-only check of
ownership, activity or inventory through the existing authorized route. Any
stop, restart or reconfiguration requires its own authorization. A request to
“delete anyway” leaves the helper's eligibility and visibility checks in force.
