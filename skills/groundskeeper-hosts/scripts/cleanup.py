#!/usr/bin/env python3
"""Explicit, fail-closed scratch cleanup. Production CLI is Darwin or Linux ext4, passwd-home only.

Git-containing trees are never eligible. The retained descriptor and Python's
symlink-resistant rmtree bound path substitution; deletion is not a transaction
or a guarantee against arbitrary concurrent writers. No permission repair.
Top-level symlinks are preview-only: name-based unlink cannot bind their identity.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, field
import errno
import json
import os
from pathlib import Path
import platform
import re
import shutil
import socket
import stat
import subprocess
import sys
import time
from typing import Any, Callable

DAY_NS = 24 * 3600 * 10**9
WALK_SECONDS = 10
PROTECTED = ('.codex', '.claude', 'Library', '.ssh', '.gnupg', '.config', '.local')
GIT_MARKERS = {
    '.git', '.gitmodules', 'gitdir', 'commondir', 'config.worktree', 'worktrees',
    'head', 'objects', 'refs', 'packed-refs', 'packed-refs.lock', 'shallow',
    'fetch_head', 'orig_head', 'merge_head', 'rebase_head', 'cherry_pick_head',
    'revert_head', 'bisect_head', 'auto_merge', 'rebase-merge', 'rebase-apply',
    'sequencer',
}
GIT_LAYOUT_PARTS = {'config', 'index', 'description', 'hooks', 'info', 'logs', 'branches'}
SYMLINK_UNAVAILABLE = 'top-level symlink apply unavailable: final unlink cannot bind the inspected object identity'


class CleanupError(Exception):
    pass


@dataclass
class Observation:
    complete: bool
    value: Any = None
    reason: str = ''


@dataclass
class ProbeSet:
    size: Callable
    modified_time: Callable
    recent_files: Callable
    activity: Callable
    visibility: Callable
    selected_volume: Callable
    boundary: Callable | None = None
    attributes: Callable | None = None


@dataclass(frozen=True)
class Process:
    pid: int
    ppid: int
    uid: int
    started: str
    command: str


def runtime_supported() -> bool:
    return (sys.version_info >= (3, 11)
            and hasattr(os, 'O_NOFOLLOW') and hasattr(os, 'O_DIRECTORY')
            and shutil.rmtree.avoids_symlink_attacks
            and {os.open, os.stat, os.unlink, os.rmdir, os.access} <= os.supports_dir_fd
            and os.stat in os.supports_follow_symlinks
            and os.access in os.supports_effective_ids
            and os.scandir in os.supports_fd)


def recent_files(files: list[os.stat_result], now_ns: int) -> Observation:
    return Observation(True, any(s.st_mtime_ns >= now_ns - DAY_NS for s in files))


def command_references(command: str, path: Path) -> bool:
    # Also preserve bounded relative/basename references: the process may have
    # released its script FD. False positives are preferable to missed use.
    # Reject longer filename components sharing only a prefix. No process text
    # is included in the returned evidence.
    end = r'(?=$|[\s/\x22\x27:,;)\]}])'
    component = r'(?<![\w.\-])' + re.escape(path.name) + end
    return re.search(component, command) is not None


def parse_lsof(result: subprocess.CompletedProcess) -> Observation:
    """Observed macOS 4.91: rc1 occurs for both empty and nonempty results."""
    if result.stderr or result.returncode not in (0, 1):
        return Observation(False, reason='lsof warning or unrecognized exit status')
    if not result.stdout:
        return Observation(result.returncode == 1, [] if result.returncode == 1 else None,
                           '' if result.returncode == 1 else 'unrecognized empty lsof success')
    records = []
    pid = descriptor = None
    command_seen = False
    process_records = 0
    for line in result.stdout.splitlines():
        if not line:
            return Observation(False, reason='malformed lsof output')
        field_name, value = line[0], line[1:]
        if field_name == 'p' and value.isdecimal() and int(value) > 0:
            if pid is not None and (not process_records or descriptor is not None):
                return Observation(False, reason='incomplete lsof process records')
            pid, descriptor = int(value), None
            command_seen, process_records = False, 0
        elif field_name == 'c' and pid is not None and value and not command_seen:
            command_seen = True
        elif field_name == 'f' and command_seen and descriptor is None and re.fullmatch(r'[A-Za-z0-9]+', value):
            descriptor = value
        elif field_name == 'n' and pid is not None and descriptor and value.startswith('/'):
            records.append((pid, descriptor, value))
            process_records += 1
            descriptor = None
        else:
            return Observation(False, reason='malformed lsof output')
    if not records or not process_records or descriptor is not None:
        return Observation(False, reason='incomplete lsof records')
    return Observation(True, records)


class OSProbes:
    """Bounded native probes. No shell interpolation and no raw process output."""
    def __init__(self, control_pid: int | None = None, control_path: Path | None = None, timeout: float = 10, *, root: Path | None = None):
        self.root = root
        self.linux = platform.system() == "Linux"
        self.control_pid = control_pid
        self.control_path = control_path
        self.timeout = timeout
        self.control_identity = None
        self.home_mount_id = None

    def run(self, args: list[str]) -> subprocess.CompletedProcess | Observation:
        try:
            env = os.environ.copy()
            if env.get('LC_ALL'):
                env['LC_CTYPE'] = env['LC_ALL']
            env.pop('LC_ALL', None)
            env['LC_TIME'] = 'C'
            return subprocess.run(args, env=env, capture_output=True, text=True, timeout=self.timeout, check=False)
        except subprocess.TimeoutExpired:
            return Observation(False, reason='native probe timeout')
        except (OSError, UnicodeError):
            return Observation(False, reason='native probe unavailable or unreadable')

    def text_probe(self, args: list[str]) -> Observation:
        result = self.run(args)
        if isinstance(result, Observation):
            return result
        if result.returncode != 0 or result.stderr or not result.stdout.strip():
            return Observation(False, reason='metadata or selected-volume probe incomplete')
        return Observation(True, result.stdout.strip())

    def size(self, path: Path, is_link: bool) -> Observation:
        result = self.text_probe(['/usr/bin/du', '-sh', '-P', str(path)])
        if result.complete:
            result.value = result.value.split('\t', 1)[0].strip()
        return result

    def modified_time(self, path: Path, is_link: bool) -> Observation:
        # Darwin stat does not follow links without -L; du explicitly uses -P.
        flags = ['-c', '%y'] if self.linux else ['-f', '%Sm']
        return self.text_probe(['/usr/bin/stat', *flags, str(path)])

    def selected_volume(self) -> Observation:
        if self.root is None:
            return Observation(False, reason='selected home unavailable')
        return self.text_probe(['/bin/df', '-h', str(self.root)])

    def boundary(self, path: Path, root_fd: int):
        inventory = bounded_read('/proc/self/mountinfo', 4 * 1024 * 1024)
        home_id = descriptor_mount_id(root_fd)
        linux_mount_scope(inventory, path, home_id)
        self.home_mount_id = home_id

    def attributes(self, fd: int):
        if descriptor_mount_id(fd) != self.home_mount_id:
            raise CleanupError('descriptor crosses selected mount boundary')
        import array
        import fcntl
        # Linux FS_IOC_GETFLAGS encodes sizeof(long), returns an int mask.
        import struct
        request = 0x80006601 | (struct.calcsize('l') << 16)
        flags = array.array('i', [0])
        try:
            fcntl.ioctl(fd, request, flags, True)
        except OSError as exc:
            raise CleanupError('filesystem attributes unavailable') from exc
        if flags[0] & (0x10 | 0x20):
            raise CleanupError('immutable or append-only filesystem attributes')

    def lsof(self, args: list[str]) -> Observation:
        executable = '/usr/bin/lsof' if self.linux else '/usr/sbin/lsof'
        result = self.run([executable, '-nP', '-Fpcfn', *args])
        return result if isinstance(result, Observation) else parse_lsof(result)

    def processes(self) -> Observation:
        result = self.run(['/bin/ps', 'axww', '-o', 'pid=,ppid=,uid=,lstart=,command='])
        if isinstance(result, Observation):
            return result
        if result.returncode or result.stderr or not result.stdout.strip():
            return Observation(False, reason='process coverage incomplete')
        rows = {}
        for line in result.stdout.splitlines():
            parts = line.split(None, 8)
            if len(parts) != 9 or not all(re.fullmatch(r'[0-9]+', x) for x in parts[:2]) or not re.fullmatch(r'-?[0-9]+', parts[2]):
                return Observation(False, reason='unrecognized process output')
            pid, ppid, uid = map(int, parts[:3])
            if pid in rows or pid <= 0:
                return Observation(False, reason='ambiguous process output')
            rows[pid] = Process(pid, ppid, uid, ' '.join(parts[3:8]), parts[8])
        return Observation(True, rows)

    def activity(self, path: Path, link_only: bool = False) -> Observation:
        # A selected link gets process-text checks only, never a target lsof
        # traversal. Top-level links receive metadata/activity preview only.
        opened = Observation(True, []) if link_only else self.lsof(['+D', str(path)])
        if not opened.complete:
            return opened
        processes = self.processes()
        if not processes.complete:
            return processes
        own_pid = os.getpid()
        # Only this positively identified inspector is excluded. Ancestors,
        # sibling agents, and all other processes retain their evidence.
        use = any(pid != own_pid for pid, _, _ in opened.value)
        use = use or any(p.pid != own_pid and command_references(p.command, path)
                         for p in processes.value.values())
        return Observation(True, use)

    def visibility(self) -> Observation:
        if not self.control_pid or self.control_pid <= 0 or self.control_path is None:
            return Observation(False, False, 'independent positive control required')
        snapshot = self.processes()
        if not snapshot.complete:
            return Observation(False, False, snapshot.reason)
        rows = snapshot.value
        own_pid, control_pid = os.getpid(), self.control_pid
        control = rows.get(control_pid)
        if not control or control.uid != os.getuid() or own_pid not in rows:
            return Observation(False, False, 'control ownership or inspector identity unverified')
        def ancestry(pid):
            chain = set()
            while pid:
                if pid in chain or pid not in rows:
                    raise CleanupError('process ancestry incomplete')
                chain.add(pid)
                pid = rows[pid].ppid
            return chain
        try:
            if control_pid in ancestry(own_pid) or own_pid in ancestry(control_pid):
                return Observation(False, False, 'control belongs to helper or invocation ancestry')
            path = self.control_path
            if not path.is_absolute():
                raise CleanupError('control path must be absolute')
            before = path.lstat()
            if not (stat.S_ISDIR(before.st_mode) or stat.S_ISREG(before.st_mode)):
                raise CleanupError('control path must be a direct file or directory')
            opened = self.lsof(['-a', '-p', str(control_pid), str(path)])
            if not opened.complete:
                return Observation(False, False, opened.reason)
            if not any(pid == control_pid and name == str(path) for pid, _, name in opened.value):
                return Observation(False, False, 'control not seen by lsof')
            after = path.lstat()
            current = self.processes()
            if not current.complete or current.value.get(control_pid) != control:
                return Observation(False, False, 'control changed or process recheck incomplete')
            token = (control.pid, control.uid, control.started, identity(before))
            if identity(before) != identity(after) or (self.control_identity is not None and token != self.control_identity):
                return Observation(False, False, 'control identity changed')
            self.control_identity = token
            return Observation(True, True, 'same-user independent control observed; visibility is not complete quiescence')
        except (OSError, CleanupError):
            return Observation(False, False, 'control path or process ancestry incomplete')

    def bind(self) -> ProbeSet:
        return ProbeSet(self.size, self.modified_time, recent_files, self.activity, self.visibility, self.selected_volume,
                        self.boundary if self.linux else None, self.attributes if self.linux else None)


def bounded_read(path: str, limit: int) -> bytes:
    with open(path, 'rb') as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise CleanupError('mount inventory exceeds bound')
    return data


def descriptor_mount_id(fd: int) -> int:
    info = bounded_read(f'/proc/self/fdinfo/{fd}', 4096)
    ids = re.findall(rb'^mnt_id:[ \t]+([0-9]+)$', info, re.MULTILINE)
    if len(ids) != 1:
        raise CleanupError('descriptor mount identity unavailable')
    return int(ids[0])


def linux_mount_scope(data: bytes, candidate: Path, home_id: int):
    """Reject ambiguous or truncated namespace inventories and all nested mounts."""
    mounts = {}
    if not data.endswith(b'\n'):
        raise CleanupError('incomplete mount inventory')
    for line in data[:-1].split(b'\n'):
        fields = line.split(b' ')
        try:
            separator = fields.index(b'-', 6)
            if (len(fields) != separator + 4 or not all(fields)
                    or not all(re.fullmatch(rb'[0-9]+', n) for n in fields[:2])
                    or not re.fullmatch(rb'[0-9]+:[0-9]+', fields[2])
                    or not all(x.startswith(b'/') for x in fields[3:5])
                    or any(re.search(rb'\\(?!040|011|012|134)', path) for path in fields[3:5])):
                raise ValueError
            point = re.sub(rb'\\(040|011|012|134)', lambda m: bytes([int(m[1], 8)]), fields[4])
            mount_id, parent = map(int, fields[:2])
            if mount_id in mounts:
                raise ValueError
            mounts[mount_id] = (parent, Path(os.fsdecode(point)), fields[separator + 1])
        except (ValueError, IndexError):
            raise CleanupError('malformed mount inventory') from None
    home = mounts.get(home_id)
    if not home or home[2] != b'ext4' or not candidate.parent.is_relative_to(home[1]):
        raise CleanupError('selected home mount is unverified or not ext4')
    covering = [(len(point.parts), key) for key, (_, point, _) in mounts.items()
                if candidate.parent.is_relative_to(point)]
    longest = max(depth for depth, _ in covering)
    if [key for depth, key in covering if depth == longest] != [home_id]:
        raise CleanupError('ambiguous selected home mount')
    roots = {key for key, (_, point, _) in mounts.items() if point == Path('/')}
    if len(roots) != 1:
        raise CleanupError('incomplete mount inventory root')
    # A namespace has a connected mount tree. A cycle or missing parent can
    # hide boundaries even when the affected ext4 device number agrees.
    root_id, = roots
    root_parent = mounts[root_id][0]
    if root_parent != root_id and root_parent in mounts:
        raise CleanupError('malformed mount inventory root parent')
    connected = roots.copy()
    for key in mounts:
        pending = set()
        while key not in connected:
            if key in pending or key not in mounts:
                raise CleanupError('incomplete mount inventory ancestry')
            pending.add(key)
            key = mounts[key][0]
        connected.update(pending)
    for _, point, _ in mounts.values():
        if point.is_relative_to(candidate):
            raise CleanupError('mount boundary in selected entry')


def identity(s: os.stat_result) -> tuple:
    return s.st_dev, s.st_ino, stat.S_IFMT(s.st_mode)


def fingerprint(s: os.stat_result) -> tuple:
    return identity(s) + (s.st_mode, s.st_nlink, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def valid_name(name: str) -> None:
    if not isinstance(name, str) or not name.strip() or name in ('.', '..') or any(x in name for x in ('/', '\\', '\x00')):
        raise CleanupError('selection must be a literal top-level name')


def select_names(root: Path, entries: list[str], prefix: str | None = None) -> list[str]:
    if prefix is not None and entries:
        raise CleanupError('entry and prefix selections are mutually exclusive')
    if prefix is not None:
        valid_name(prefix)
    for name in entries:
        valid_name(name)
    if len(set(entries)) != len(entries):
        raise CleanupError('duplicate entry selection is ambiguous')
    if prefix is None and not entries:
        return []
    try:
        available = set(directory_names(root, time.monotonic() + WALK_SECONDS))
    except OSError as exc:
        raise CleanupError('home listing incomplete') from exc
    if prefix is not None:
        return sorted(name for name in available if name.startswith(prefix))
    if any(name not in available for name in entries):
        raise CleanupError('entry does not exactly match the home listing')
    return list(entries)


@dataclass
class Entry:
    name: str
    kind: str
    original_size: str = 'unknown'
    modified_time: str = 'unknown'
    reasons: list[str] = field(default_factory=list)
    tree: dict = field(default_factory=dict, repr=False)


@dataclass
class Inspection:
    root: Path
    root_fd: int
    root_identity: tuple
    names: list[str]
    protected: set[Path]
    protected_ids: set[tuple]
    entries: list[Entry]
    before: Observation
    home_reasons: list[str]

    def close(self):
        if self.root_fd >= 0:
            os.close(self.root_fd)
            self.root_fd = -1


@dataclass
class EntryResult:
    name: str
    status: str
    original_size: str
    reason: str = ''


@dataclass
class CleanupResult:
    entries: list[EntryResult]
    before: Observation
    after: Observation


def deadline_check(deadline: float):
    if time.monotonic() > deadline:
        raise CleanupError('filesystem walk timeout')


def directory_permission(fd: int):
    metadata = os.fstat(fd)
    mode = metadata.st_mode
    if mode & stat.S_ISVTX and metadata.st_uid != os.geteuid():
        raise CleanupError('foreign-owned sticky directory may prevent child removal')
    if not mode & 0o222 or not mode & 0o111 or not mode & 0o444:
        raise CleanupError('directory permission prevents complete traversal or removal')
    if not os.access('.', os.R_OK | os.W_OK | os.X_OK, dir_fd=fd, effective_ids=True):
        raise CleanupError('directory permission prevents complete traversal or removal')
    if os.fstatvfs(fd).f_flag & getattr(os, 'ST_RDONLY', 1):
        raise CleanupError('read-only directory permission')
    restricted_flags(metadata)


def restricted_flags(metadata):
    restricted = sum(getattr(stat, name, 0) for name in ('UF_IMMUTABLE', 'SF_IMMUTABLE', 'UF_APPEND', 'SF_APPEND'))
    if getattr(metadata, 'st_flags', 0) & restricted:
        raise CleanupError('filesystem flags prevent removal; no permission repair')


def directory_names(fd: int, deadline: float) -> list[str]:
    names = []
    with os.scandir(fd) as scan:
        for item in scan:
            deadline_check(deadline)
            names.append(item.name)
    return names


def git_reason(names: list[str]) -> bool:
    lowered = {name.casefold() for name in names}
    return bool(lowered & GIT_MARKERS) or len(lowered & GIT_LAYOUT_PARTS) >= 2


def home_gate(root_fd: int) -> list[str]:
    deadline = time.monotonic() + WALK_SECONDS
    fd = os.dup(root_fd)
    try:
        while True:
            deadline_check(deadline)
            if git_reason(directory_names(fd, deadline)):
                return ['Git or partial bare/worktree metadata at home or an ancestor']
            parent = os.open('..', os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            if identity(os.fstat(parent)) == identity(os.fstat(fd)):
                os.close(parent)
                return []
            os.close(fd)
            fd = parent
    except (OSError, CleanupError):
        return ['home/ancestor Git detection incomplete or timeout']
    finally:
        os.close(fd)


def protected_identities(root: Path, protected: set[Path]) -> set[tuple]:
    identities = set()
    for path in [Path.cwd(), *sorted(protected)]:
        if any(char in str(path) for char in ('*', '?', '[', '\x00')):
            raise CleanupError('protect path is ambiguous or nonliteral')
        try:
            identities.add(identity(path.stat()))
            identities.add(identity(path.lstat()))
        except OSError as exc:
            raise CleanupError('protect path is missing or cannot be identified') from exc
    for name in PROTECTED:
        path = root / name
        try:
            identities.add(identity(path.lstat()))
        except FileNotFoundError:
            continue
        except OSError as exc:
            raise CleanupError('known protected path cannot be identified') from exc
        try:
            # Only these explicit protected paths may contribute referent
            # identities. A broken/unknown protection aborts rather than
            # silently dropping its target from the protection set.
            identities.add(identity(path.stat()))
        except OSError as exc:
            raise CleanupError('known protected target cannot be identified') from exc
    return identities


def scan_entry(root_fd: int, name: str, protected_ids: set[tuple], attributes=None) -> tuple[str, dict, list[os.stat_result]]:
    deadline = time.monotonic() + WALK_SECONDS
    device = os.fstat(root_fd).st_dev
    tree, files = {}, []
    top = os.stat(name, dir_fd=root_fd, follow_symlinks=False)
    kind = 'symlink' if stat.S_ISLNK(top.st_mode) else 'directory' if stat.S_ISDIR(top.st_mode) else 'unsupported'
    if kind == 'unsupported':
        raise CleanupError('unsupported top-level object type')
    def visit(parent_fd, child, relative):
        deadline_check(deadline)
        before = os.stat(child, dir_fd=parent_fd, follow_symlinks=False)
        tree[relative] = fingerprint(before)
        if identity(before) in protected_ids:
            raise CleanupError('protected filesystem identity or current workspace')
        if before.st_dev != device:
            raise CleanupError('mount or device boundary')
        if not stat.S_ISDIR(before.st_mode) and before.st_nlink > 1:
            raise CleanupError('hard-linked object')
        if stat.S_ISLNK(before.st_mode):
            return
        if stat.S_ISREG(before.st_mode):
            restricted_flags(before)
            if attributes:
                fd = os.open(child, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent_fd)
                try:
                    if fingerprint(os.fstat(fd)) != fingerprint(before):
                        raise CleanupError('file changed during inspection')
                    attributes(fd)
                finally:
                    os.close(fd)
            # The newest timestamp suffices for the inclusive recent-file
            # gate; the complete per-entry fingerprints still remain above.
            if not files:
                files.append(before)
            elif before.st_mtime_ns > files[0].st_mtime_ns:
                files[0] = before
            return
        if not stat.S_ISDIR(before.st_mode):
            raise CleanupError('unsupported descendant object type')
        fd = os.open(child, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)
        try:
            if identity(os.fstat(fd)) != identity(before):
                raise CleanupError('directory identity changed')
            directory_permission(fd)
            if attributes:
                attributes(fd)
            names = directory_names(fd, deadline)
            if git_reason(names):
                raise CleanupError('Git or partial bare/worktree metadata')
            for nested in names:
                visit(fd, nested, relative + '/' + nested)
            if fingerprint(os.fstat(fd)) != fingerprint(before):
                raise CleanupError('directory changed during inspection')
        finally:
            os.close(fd)
    visit(root_fd, name, name)
    return kind, tree, files


def inspect_entry(inspection: Inspection, name: str, probes: ProbeSet, now_ns: int) -> Entry:
    entry = Entry(name, 'unknown')
    path = inspection.root / name
    try:
        if not root_matches(inspection):
            raise CleanupError('home identity changed')
        top = os.stat(name, dir_fd=inspection.root_fd, follow_symlinks=False)
        entry.kind = 'symlink' if stat.S_ISLNK(top.st_mode) else 'directory' if stat.S_ISDIR(top.st_mode) else 'unsupported'
        if probes.boundary:
            probes.boundary(path, inspection.root_fd)
        if probes.attributes:
            probes.attributes(inspection.root_fd)
        # Link detection precedes probes; both metadata commands are no-follow.
        for attr, probe in [('original_size', probes.size), ('modified_time', probes.modified_time)]:
            observation = probe(path, entry.kind == 'symlink')
            if observation.complete:
                setattr(entry, attr, str(observation.value))
            else:
                entry.reasons.append(observation.reason or 'metadata probe incomplete')
        if name in PROTECTED:
            raise CleanupError('protected top-level name')
        if not root_matches(inspection):
            raise CleanupError('home identity changed during metadata probes')
        entry.kind, entry.tree, files = scan_entry(inspection.root_fd, name, inspection.protected_ids, probes.attributes)
        recent = probes.recent_files(files, now_ns)
        if not recent.complete or recent.value:
            entry.reasons.append(recent.reason or 'recent regular file')
        activity = probes.activity(path, entry.kind == 'symlink')
        if not activity.complete or activity.value:
            entry.reasons.append(activity.reason or 'open file, cwd or command-line activity')
        if entry.kind == 'symlink':
            entry.reasons.append(SYMLINK_UNAVAILABLE)
        if fingerprint(os.stat(name, dir_fd=inspection.root_fd, follow_symlinks=False)) != entry.tree[name]:
            entry.reasons.append('entry identity or metadata changed during inspection')
    except (OSError, CleanupError, RecursionError) as exc:
        entry.reasons.append(str(exc) if isinstance(exc, CleanupError) else 'filesystem inspection incomplete')
    return entry


def root_matches(inspection: Inspection) -> bool:
    try:
        return identity(inspection.root.lstat()) == inspection.root_identity == identity(os.fstat(inspection.root_fd))
    except OSError:
        return False


def inspect_candidates(root: Path, names: list[str], protected: set[Path], probes: ProbeSet, now_ns: int) -> Inspection:
    root = Path(root).absolute()
    for name in names:
        valid_name(name)
    if len(set(names)) != len(names):
        raise CleanupError('duplicate entry selection is ambiguous')
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    inspection = Inspection(root, fd, identity(os.fstat(fd)), list(names), set(protected), set(), [], Observation(True, 'not probed'), [])
    try:
        if not names:
            return inspection
        inspection.protected_ids = protected_identities(root, protected)
        available = set(directory_names(fd, time.monotonic() + WALK_SECONDS))
        if any(name not in available for name in names):
            raise CleanupError('entry does not exactly match the home listing')
        directory_permission(fd)
        inspection.before = probes.selected_volume()
        inspection.home_reasons = home_gate(fd)
        inspection.entries = [inspect_entry(inspection, name, probes, now_ns) for name in names]
        return inspection
    except BaseException:
        inspection.close()
        raise


def remove_directory(root_fd: int, name: str, expected: tuple):
    """Use public resistant rmtree on the retained *target*, not its name.

    rmtree('.') removes children of that exact descriptor; POSIX then rejects
    removal of dot itself. Only the qualified terminal EINVAL is handled. The
    separately named root is removed only after its identity is rechecked.
    Replacements can never redirect recursive deletion into a different root.
    Concurrent mutation is still not a transaction or race-free guarantee.
    """
    target_fd = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=root_fd)
    try:
        if fingerprint(os.fstat(target_fd)) != expected:
            raise CleanupError('selected directory changed before deletion')
        def terminal_dot_removal(function, path, exc_info):
            error = exc_info[1]
            if (function is os.rmdir and path == '.' and isinstance(error, OSError)
                    and error.errno == errno.EINVAL
                    and identity(os.fstat(target_fd)) == expected[:3]):
                return
            raise error
        # onerror is public and available on the supported Python 3.11+ range.
        shutil.rmtree('.', dir_fd=target_fd, onerror=terminal_dot_removal)
        if identity(os.stat(name, dir_fd=root_fd, follow_symlinks=False)) != expected[:3]:
            raise CleanupError('selected name changed during deletion; original contents may be partially deleted')
        os.rmdir(name, dir_fd=root_fd)
        # The final name-based rmdir cannot atomically compare an inode. A
        # concurrently substituted empty directory may already be removed.
        # Darwin/APFS keeps st_nlink=2 on an unlinked open directory, so a
        # nonzero count needs bounded identity evidence, not a success claim.
        if os.fstat(target_fd).st_nlink:
            home_id = identity(os.fstat(root_fd))
            if identity(os.stat('..', dir_fd=target_fd, follow_symlinks=False)) != home_id:
                raise CleanupError('original directory moved outside home during removal; possible partial deletion')
            for child in directory_names(root_fd, time.monotonic() + WALK_SECONDS):
                if identity(os.stat(child, dir_fd=root_fd, follow_symlinks=False)) == expected[:3]:
                    raise CleanupError('original directory remains linked after removal; possible partial deletion or final name replacement')
            if identity(os.stat('..', dir_fd=target_fd, follow_symlinks=False)) != home_id:
                raise CleanupError('original directory parent changed after removal; possible partial deletion')
    finally:
        os.close(target_fd)


def apply_inspection(inspection: Inspection, probes: ProbeSet) -> CleanupResult:
    if not inspection.names:
        return CleanupResult([], inspection.before, inspection.before)
    before = probes.selected_volume()
    results = []
    abort = ''
    if not runtime_supported():
        abort = 'runtime lacks required descriptor/symlink resistance'
    elif not root_matches(inspection):
        abort = 'home identity changed'
    elif not before.complete or not inspection.before.complete:
        abort = 'selected-volume probe incomplete'
    else:
        reasons = inspection.home_reasons + home_gate(inspection.root_fd)
        if reasons:
            abort = '; '.join(reasons)
    for original in inspection.entries:
        reason = abort or '; '.join(original.reasons)
        if original.kind == 'symlink':
            reason = reason or SYMLINK_UNAVAILABLE
        if not reason:
            deletion_started = False
            try:
                if not root_matches(inspection):
                    raise CleanupError('home identity changed')
                if protected_identities(inspection.root, inspection.protected) != inspection.protected_ids:
                    raise CleanupError('protected identity changed')
                directory_permission(inspection.root_fd)
                home_reasons = home_gate(inspection.root_fd)
                if home_reasons:
                    raise CleanupError('; '.join(home_reasons))
                visible = probes.visibility()
                if not visible.complete or not visible.value:
                    raise CleanupError(visible.reason or 'process visibility unverified')
                final = inspect_entry(inspection, original.name, probes, time.time_ns())
                if final.tree != original.tree:
                    raise CleanupError('entry identity or contents changed')
                if final.reasons:
                    raise CleanupError('; '.join(final.reasons))
                visible = probes.visibility()
                if not visible.complete or not visible.value:
                    raise CleanupError(visible.reason or 'final process visibility unverified')
                if not root_matches(inspection):
                    raise CleanupError('home identity changed')
                if fingerprint(os.stat(original.name, dir_fd=inspection.root_fd, follow_symlinks=False)) != original.tree[original.name]:
                    raise CleanupError('entry identity changed before deletion')
                if probes.boundary:
                    probes.boundary(inspection.root / original.name, inspection.root_fd)
                deletion_started = True
                remove_directory(inspection.root_fd, original.name, original.tree[original.name])
                results.append(EntryResult(original.name, 'deleted', original.original_size))
                if not root_matches(inspection):
                    abort = 'home identity changed during deletion; remaining entries preserved'
                continue
            except CleanupError as exc:
                reason = abort = str(exc)
                if deletion_started:
                    results.append(EntryResult(original.name, 'partial', original.original_size, reason))
                    continue
            except OSError as exc:
                if deletion_started:
                    results.append(EntryResult(original.name, 'partial', original.original_size, 'deletion failed; possible partial deletion; no repair or retry'))
                    abort = 'previous deletion failed; remaining entries preserved'
                    continue
                reason = abort = f'filesystem preflight failed: {exc.strerror or type(exc).__name__}'
        results.append(EntryResult(original.name, 'skipped', original.original_size, reason))
    return CleanupResult(results, before, probes.selected_volume())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--entry', action='append', default=[])
    selection.add_argument('--prefix')
    parser.add_argument('--protect', action='append', default=[], type=Path)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--control-pid', type=int)
    parser.add_argument('--control-path', type=Path)
    try:
        args = parser.parse_args(argv)
        if platform.system() not in ('Darwin', 'Linux') or not runtime_supported():
            raise CleanupError('unsupported environment: Darwin or Linux ext4 and Python 3.11+ with fd/symlink resistance required')
        if args.apply and (args.prefix is not None or not args.entry):
            raise CleanupError('apply requires explicit --entry names from a preview')
        if bool(args.control_pid) != (args.control_path is not None):
            raise CleanupError('control requires both --control-pid and --control-path')
        import pwd
        account = pwd.getpwuid(os.getuid())
        root = Path(account.pw_dir).resolve(strict=True)
        print(json.dumps({'host': socket.gethostname(), 'user': account.pw_name, 'home': str(root), 'mode': 'apply' if args.apply else 'preview'}), flush=True)
        names = select_names(root, args.entry, args.prefix)
        if not names:
            print(json.dumps({'entries': [], 'result': 'no selection or no prefix matches; no action'}))
            return 0
        probes = OSProbes(args.control_pid, args.control_path, root=root).bind()
        inspection = inspect_candidates(root, names, set(args.protect), probes, time.time_ns())
        try:
            print(json.dumps({'preview': [dict(name=e.name, kind=e.kind, original_size=e.original_size, modified_time=e.modified_time, reasons=e.reasons) for e in inspection.entries], 'home_reasons': inspection.home_reasons, 'selected_volume_before': asdict(inspection.before)}, indent=2), flush=True)
            if args.apply:
                result = apply_inspection(inspection, probes)
                print(json.dumps(asdict(result), indent=2))
                return 0 if all(e.status == 'deleted' for e in result.entries) and result.after.complete else 1
            print(json.dumps({'selected_volume_after': asdict(probes.selected_volume()), 'apply_visibility': 'not qualified by preview'}))
            return 0
        finally:
            inspection.close()
    except (CleanupError, OSError) as exc:
        print(json.dumps({'error': str(exc) if isinstance(exc, CleanupError) else 'filesystem operation incomplete; no retry'}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
