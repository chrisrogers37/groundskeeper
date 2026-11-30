"""Cleanup boundaries: all filesystem fixtures are temporary, never real home."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from types import SimpleNamespace
from unittest import mock

MODULE = Path(__file__).resolve().parents[1] / 'skills/groundskeeper-hosts/scripts/cleanup.py'
spec = importlib.util.spec_from_file_location('groundskeeper_cleanup', MODULE)
cleanup = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = cleanup
spec.loader.exec_module(cleanup)


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / 'home'
        self.root.mkdir()
        self.outside = self.base / 'outside'
        self.outside.mkdir()
        self.sentinel = self.outside / 'sentinel'
        self.sentinel.write_bytes(b'outside bytes must survive\x00\xff')
        self.sentinel.chmod(0o640)
        self.sentinel_before = (self.sentinel.read_bytes(), stat.S_IMODE(self.sentinel.stat().st_mode))
        self.addCleanup(self.assert_sentinel)
        self.now = time.time_ns()
        self.probes = cleanup.ProbeSet(
            size=lambda p, link: cleanup.Observation(True, '4.0K'),
            modified_time=lambda p, link: cleanup.Observation(True, 'fixture date'),
            recent_files=cleanup.recent_files,
            activity=lambda p, link_only=False: cleanup.Observation(True, False),
            visibility=lambda: cleanup.Observation(True, True),
            selected_volume=lambda: cleanup.Observation(True, '45Gi available'),
        )

    def assert_sentinel(self):
        self.assertEqual((self.sentinel.read_bytes(), stat.S_IMODE(self.sentinel.stat().st_mode)), self.sentinel_before)

    def tree(self, name='scratch'):
        path = self.root / name
        path.mkdir()
        f = path / 'old.txt'
        f.write_bytes(b'old scratch')
        old = self.now - 2 * 24 * 3600 * 10**9
        os.utime(f, ns=(old, old))
        return path

    def inspect(self, names, protected=None):
        result = cleanup.inspect_candidates(self.root, names, protected or set(), self.probes, self.now)
        self.addCleanup(result.close)
        return result

    def apply(self, names, protected=None):
        return cleanup.apply_inspection(self.inspect(names, protected), self.probes)

    def preserved(self, name, reason=None):
        result = self.apply([name])
        self.assertTrue(os.path.lexists(self.root / name))
        self.assertEqual(result.entries[0].status, 'skipped')
        if reason:
            self.assertIn(reason.lower(), result.entries[0].reason.lower())
        return result

    def test_no_selection_never_enumerates_or_probes(self):
        with mock.patch.object(cleanup.os, 'scandir', side_effect=AssertionError('enumerated')):
            with mock.patch.object(self.probes, 'selected_volume', side_effect=AssertionError('probed')):
                inspection = self.inspect([])
        self.assertEqual(inspection.entries, [])

    def test_literal_names_reject_invalid_ambiguous_and_missing_selections(self):
        self.tree()
        self.tree('  ')
        self.tree('a\\b')
        for names in [[''], ['  '], ['.'], ['..'], ['/tmp'], ['a/b'], ['a\\b'], ['../scratch'], ['scratch/'], ['SCRATCH'], ['*'], ['scratch', 'scratch']]:
            with self.subTest(names=names), self.assertRaises(cleanup.CleanupError):
                self.inspect(names)

    def test_prefix_preview_accepts_dot_prefix_and_apply_refuses_it(self):
        self.tree('.cf-old')
        self.tree('other')
        self.assertEqual(cleanup.select_names(self.root, [], '.cf-'), ['.cf-old'])
        errors = io.StringIO()
        import pwd
        with mock.patch.object(pwd, 'getpwuid', side_effect=AssertionError('real home lookup')), mock.patch.object(cleanup, 'runtime_supported', return_value=True), mock.patch.object(cleanup.os, 'scandir', side_effect=AssertionError('real home enumeration')), contextlib.redirect_stderr(errors), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cleanup.main(['--prefix', '.cf-', '--apply']), 2)
        self.assertIn('apply requires explicit --entry', errors.getvalue())

    def test_frozen_explicit_selection_does_not_delete_later_prefix_match(self):
        first = self.tree('.cf-old')
        inspection = self.inspect(cleanup.select_names(self.root, [], '.cf-'))
        later = self.tree('.cf-later')
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertFalse(first.exists())
        self.assertTrue(later.exists())

    def test_protected_names_and_identity_aliases_survive(self):
        for name in ['.codex', '.claude', '.ssh', '.gnupg', 'Library', '.config', '.local']:
            self.tree(name)
            self.preserved(name, 'protect')
        selected = self.tree('work')
        alias = self.base / 'alias'
        alias.symlink_to(selected, target_is_directory=True)
        result = self.apply(['work'], {alias})
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertTrue(selected.exists())

    def test_filesystem_case_and_unicode_aliases_protect_by_identity(self):
        import unicodedata
        exercised = 0
        for name, alias_name in [('MiXeD', 'mixed'), ('caf\u00e9', unicodedata.normalize('NFD', 'caf\u00e9'))]:
            selected = self.tree(name)
            alias = self.root / alias_name
            if not alias.exists():
                # This filesystem treats the spelling as a different name.
                continue
            self.assertEqual(alias.stat().st_ino, selected.stat().st_ino)
            exact = next(p.name for p in self.root.iterdir() if p.stat().st_ino == selected.stat().st_ino)
            result = self.apply([exact], {alias})
            self.assertEqual(result.entries[0].status, 'skipped')
            self.assertTrue(selected.exists())
            exercised += 1
        if not exercised:
            self.skipTest('fixture filesystem exposes neither case nor Unicode normalization aliases')

    def test_known_protected_symlink_referent_is_preserved(self):
        target = self.tree()
        (self.root / '.codex').symlink_to(target, target_is_directory=True)
        self.preserved('scratch', 'protect')

    def test_broken_known_protected_symlink_aborts_before_candidates(self):
        self.tree()
        (self.root / '.claude').symlink_to(self.base / 'missing')
        with mock.patch.object(self.probes, 'size', side_effect=AssertionError('candidate considered')):
            with self.assertRaises(cleanup.CleanupError):
                self.inspect(['scratch'])

    def test_cwd_inside_selected_tree_survives(self):
        target = self.tree()
        nested = target / 'nested'; nested.mkdir()
        with mock.patch.object(cleanup.Path, 'cwd', return_value=nested):
            self.preserved('scratch', 'protect')

    def test_existing_bracketed_nested_protection_and_cwd_are_literal(self):
        target = self.tree()
        nested = target / 'project [old]'; nested.mkdir()
        for protected, cwd in [({nested}, self.base), (set(), nested)]:
            with self.subTest(protected=protected), mock.patch.object(cleanup.Path, 'cwd', return_value=cwd):
                result = self.apply(['scratch'], protected)
                self.assertEqual(result.entries[0].status, 'skipped')
                self.assertIn('protected filesystem identity', result.entries[0].reason)
                self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    def run_cli(self, arguments, bound_instances=None):
        import pwd
        output, errors = io.StringIO(), io.StringIO()
        account = SimpleNamespace(pw_dir=str(self.root), pw_name='fixture')
        def bind(instance):
            if bound_instances is not None:
                bound_instances.append(instance)
            return self.probes
        with mock.patch.object(pwd, 'getpwuid', return_value=account), mock.patch.object(cleanup.OSProbes, 'bind', autospec=True, side_effect=bind), contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            status = cleanup.main(arguments)
        decoder, objects, rest = json.JSONDecoder(), [], output.getvalue().strip()
        while rest:
            value, end = decoder.raw_decode(rest)
            objects.append(value)
            rest = rest[end:].lstrip()
        return status, objects, errors.getvalue()

    def test_cli_preview_with_control_observes_without_deleting(self):
        target = self.tree()
        bound_instances = []
        self.probes.visibility = lambda: cleanup.Observation(True, True, 'fixture control observed')
        with mock.patch.object(cleanup, 'remove_directory', side_effect=AssertionError('preview deleted')):
            status, output, errors = self.run_cli(['--entry', target.name, '--control-pid', '123', '--control-path', str(self.sentinel)], bound_instances)
        self.assertEqual((status, errors), (0, ''))
        self.assertEqual(len(bound_instances), 1)
        self.assertEqual(bound_instances[0].control_pid, 123)
        self.assertEqual(bound_instances[0].control_path, self.sentinel)
        self.assertEqual(output[-1]['apply_visibility'], {'complete': True, 'value': True, 'reason': 'fixture control observed'})
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    def test_cli_explicit_apply_removes_only_eligible_selection(self):
        eligible, protected = self.tree('eligible'), self.tree('protected')
        nested = protected / 'nested'; nested.mkdir()
        status, output, errors = self.run_cli(['--entry', protected.name, '--protect', str(nested), '--apply'])
        self.assertEqual((status, errors), (1, ''))
        self.assertIn('protected filesystem identity', output[-1]['entries'][0]['reason'])
        self.assertTrue(protected.exists())
        status, output, errors = self.run_cli(['--entry', eligible.name, '--apply'])
        self.assertEqual((status, errors), (0, ''))
        self.assertEqual(output[-1]['entries'][0]['status'], 'deleted')
        self.assertFalse(eligible.exists())

    @unittest.skipUnless(sys.platform == 'darwin', 'native Darwin ACL enforcement')
    def test_native_darwin_acl_presence_preserves_candidates_and_descendants(self):
        target = self.tree()
        nested = target / 'nested'; nested.mkdir()
        sibling = nested / 'sibling'; sibling.write_bytes(b'sibling survives')
        os.utime(sibling, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
        link = target / 'link'; link.symlink_to(self.sentinel)
        for subject in [target, nested, target / 'old.txt', link]:
            with self.subTest(subject=subject.relative_to(self.base)):
                subprocess.run(['/bin/chmod', '-h', '+a', 'everyone deny delete', str(subject)], check=True, capture_output=True)
                try:
                    with mock.patch.object(cleanup, 'remove_directory', side_effect=AssertionError('ACL reached remover')):
                        inspection = self.inspect([target.name])
                        self.assertTrue(any('ACL' in reason for reason in inspection.entries[0].reasons))
                        result = cleanup.apply_inspection(inspection, self.probes)
                        self.assertEqual(result.entries[0].status, 'skipped')
                    self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
                    self.assertEqual(sibling.read_bytes(), b'sibling survives')
                finally:
                    subprocess.run(['/bin/chmod', '-h', '-N', str(subject)], check=True, capture_output=True)

    @unittest.skipUnless(sys.platform == 'darwin', 'native Darwin parent ACL boundary')
    def test_native_parent_delete_only_acl_allows_children_but_other_masks_refuse(self):
        target = self.tree()
        for permissions in ['delete_child', 'delete,delete_child', 'delete,writeattr']:
            with self.subTest(permissions=permissions):
                subprocess.run(['/bin/chmod', '+a', 'everyone deny ' + permissions, str(self.root)], check=True, capture_output=True)
                try:
                    with self.assertRaisesRegex(cleanup.CleanupError, 'ACL'):
                        self.inspect([target.name])
                    self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
                finally:
                    subprocess.run(['/bin/chmod', '-N', str(self.root)], check=True, capture_output=True)
        subprocess.run(['/bin/chmod', '+a', 'everyone deny delete', str(self.root)], check=True, capture_output=True)
        try:
            result = self.apply([target.name])
            self.assertEqual(result.entries[0].status, 'deleted')
            self.assertFalse(target.exists())
        finally:
            subprocess.run(['/bin/chmod', '-N', str(self.root)], check=True, capture_output=True)

    def test_unknown_darwin_acl_preserves_every_candidate_object(self):
        target = self.tree()
        link = target / 'link'; link.symlink_to(self.sentinel)
        for subject in [self.root, target, target / 'old.txt', link]:
            denied = subject.lstat().st_ino
            def unknown(fd, **kwargs):
                if os.fstat(fd).st_ino == denied:
                    raise cleanup.CleanupError('Darwin ACL inspection unavailable')
            with self.subTest(subject=subject.name), mock.patch.object(cleanup.platform, 'system', return_value='Darwin'), mock.patch.object(cleanup, 'darwin_acl', side_effect=unknown), mock.patch.object(cleanup, 'remove_directory', side_effect=AssertionError('unknown ACL reached remover')):
                if subject == self.root:
                    with self.assertRaisesRegex(cleanup.CleanupError, 'ACL'):
                        self.inspect([target.name])
                else:
                    inspection = self.inspect([target.name])
                    self.assertTrue(any('ACL' in reason for reason in inspection.entries[0].reasons))
                    self.assertEqual(cleanup.apply_inspection(inspection, self.probes).entries[0].status, 'skipped')
            self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    def test_missing_or_nonliteral_protection_aborts_before_candidate_probes(self):
        self.tree()
        for protected in [{self.base / 'missing'}, {self.base / '*'}]:
            with mock.patch.object(self.probes, 'size', side_effect=AssertionError('candidate considered')):
                with self.assertRaises(cleanup.CleanupError):
                    self.inspect(['scratch'], protected)

    def test_unsupported_platform_and_runtime_refuse_before_enumeration(self):
        for system, supported in [('Windows', True), ('Darwin', False)]:
            with self.subTest(system=system, supported=supported):
                with mock.patch.dict(sys.modules, {'pwd': None}), mock.patch.object(cleanup.platform, 'system', return_value=system), mock.patch.object(cleanup, 'runtime_supported', return_value=supported), mock.patch.object(cleanup.os, 'scandir', side_effect=AssertionError('enumeration')), mock.patch.object(cleanup.subprocess, 'run', side_effect=AssertionError('probe')):
                    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                        self.assertNotEqual(cleanup.main(['--entry', 'scratch']), 0)

    def test_home_or_ancestor_git_and_partial_bare_layout_block_apply(self):
        self.tree()
        for parent, marker in [(self.root, '.GiT'), (self.base, '.git'), (self.root, 'HEAD'), (self.base, 'objects')]:
            with self.subTest(parent=parent.name, marker=marker):
                path = parent / marker
                path.write_bytes(b'fixture')
                self.preserved('scratch', 'git')
                path.unlink()

    def test_incomplete_home_gate_preserves(self):
        self.tree()
        original = cleanup.os.scandir
        def denied(path):
            if isinstance(path, int) and os.fstat(path).st_ino == self.base.stat().st_ino:
                raise PermissionError('fixture ancestor denied')
            return original(path)
        with mock.patch.object(cleanup.os, 'scandir', side_effect=denied):
            self.preserved('scratch')

    def test_git_and_worktree_markers_at_depth_are_never_deleted(self):
        for index, marker in enumerate(['.git', '.GiT', 'gitdir', 'commondir', 'HEAD', 'objects', 'refs']):
            target = self.tree('scratch' + str(index))
            nested = target / 'nested'
            nested.mkdir()
            (nested / marker).write_bytes(b'fixture metadata')
            self.preserved(target.name, 'git')
        target = self.tree('git-directory')
        (target / '.git').mkdir()
        self.preserved(target.name, 'git')

    def test_partial_git_packed_refs_and_other_metadata_are_preserved(self):
        markers = ['packed-refs', 'shallow', 'FETCH_HEAD', 'ORIG_HEAD', 'MERGE_HEAD', 'REBASE_HEAD', 'rebase-merge', 'rebase-apply', 'sequencer']
        for index, marker in enumerate(markers):
            target = self.tree('partial-' + str(index))
            (target / marker).write_bytes(b'fixture Git metadata')
            if marker == 'packed-refs':
                (target / 'config').write_text('[core]\nrepositoryformatversion = 0\nbare = true\n')
            for item in target.iterdir():
                os.utime(item, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
            self.preserved(target.name, 'git')
        ambiguous = self.tree('ambiguous-layout')
        (ambiguous / 'config').write_text('[core]\n')
        (ambiguous / 'index').write_bytes(b'DIRC fixture')
        for item in ambiguous.iterdir():
            os.utime(item, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
        self.preserved(ambiguous.name, 'git')
        target = self.tree('bare')
        (target / 'HEAD').write_text('ref: refs/heads/main\n')
        (target / 'objects').mkdir()
        (target / 'refs').mkdir()
        self.preserved(target.name, 'git')

    def test_recent_file_matters_even_with_old_directory_mtime(self):
        target = self.tree()
        (target / 'new').write_bytes(b'recent')
        old = self.now - 3 * 24 * 3600 * 10**9
        os.utime(target, ns=(old, old))
        self.preserved('scratch', 'recent')

    def test_newest_file_summary_is_bounded_preserves_full_walk_and_inclusive_cutoff(self):
        cases = [
            ('empty', [], False),
            ('old', [-cleanup.DAY_NS - 1, -2 * cleanup.DAY_NS], False),
            ('exact', [-cleanup.DAY_NS, -2 * cleanup.DAY_NS], True),
            ('newest-first', [-cleanup.DAY_NS + 1, -2 * cleanup.DAY_NS, -cleanup.DAY_NS - 1], True),
            ('newest-last', [-2 * cleanup.DAY_NS, -cleanup.DAY_NS - 1, -cleanup.DAY_NS + 1], True),
        ]
        fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for name, offsets, recent in cases:
                with self.subTest(name=name):
                    directory = self.root / name; directory.mkdir()
                    for index, offset in enumerate(offsets):
                        path = directory / ('file-' + str(index)); path.write_bytes(b'fixture')
                        os.utime(path, ns=(self.now + offset,) * 2)
                    kind, tree, files = cleanup.scan_entry(fd, name, set())
                    self.assertEqual(kind, 'directory')
                    self.assertEqual(len(tree), len(offsets) + 1)
                    self.assertLessEqual(len(files), 1)
                    if offsets:
                        self.assertEqual(files[0].st_mtime_ns, self.now + max(offsets))
                    self.assertEqual(cleanup.recent_files(files, self.now).value, recent)
        finally:
            os.close(fd)

    def test_external_hard_link_and_special_objects_survive(self):
        hard = self.tree('hard')
        os.link(self.sentinel, hard / 'linked')
        self.preserved('hard', 'hard')
        fifo = self.tree('fifo')
        os.mkfifo(fifo / 'pipe')
        self.preserved('fifo', 'type')
        socktree = self.tree('socket')
        with socket.socket(socket.AF_UNIX) as sock:
            sock.bind(str(socktree / 'sock'))
            self.preserved('socket', 'type')

    def test_selected_regular_files_and_fifos_survive(self):
        (self.root / 'file').write_bytes(b'keep')
        os.mkfifo(self.root / 'fifo')
        self.preserved('file', 'type')
        self.preserved('fifo', 'type')

    def test_non_removable_subdirectory_survives_without_permission_repair(self):
        target = self.tree()
        sub = target / 'locked'
        sub.mkdir()
        sub.chmod(0o555)
        self.addCleanup(sub.chmod, 0o755)
        self.preserved('scratch', 'permission')
        self.assertEqual(stat.S_IMODE(sub.stat().st_mode), 0o555)

    def test_foreign_owned_sticky_directory_preserves_selected_tree(self):
        target = self.tree()
        nested = target / 'shared'
        nested.mkdir()
        child = nested / 'protected.txt'
        child.write_bytes(b'foreign child')
        os.utime(child, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
        real_fstat = os.fstat
        foreign_uid = os.geteuid() + 1
        for sticky in (nested, self.root):
            with self.subTest(sticky=sticky):
                sticky.chmod(0o1777)
                foreign_inodes = {sticky.stat().st_ino, child.stat().st_ino}

                def mixed_ownership(fd):
                    metadata = real_fstat(fd)
                    if metadata.st_ino in foreign_inodes:
                        metadata = SimpleNamespace(**{
                            field: getattr(metadata, field) for field in dir(metadata)
                            if field.startswith('st_')
                        })
                        metadata.st_uid = foreign_uid
                    return metadata

                try:
                    with mock.patch.object(os, 'fstat', side_effect=mixed_ownership), \
                            mock.patch.object(cleanup, 'remove_directory') as remover:
                        if sticky == self.root:
                            with self.assertRaisesRegex(cleanup.CleanupError, 'sticky'):
                                self.apply([target.name])
                        else:
                            self.preserved(target.name, 'sticky')
                        remover.assert_not_called()
                    self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
                    self.assertEqual(child.read_bytes(), b'foreign child')
                finally:
                    sticky.chmod(0o755)

    def test_immutable_regular_file_and_unavailable_attributes_preserve(self):
        path = self.tree()
        regular = (path / 'old.txt').stat()
        checked = cleanup.restricted_flags
        def restricted(metadata):
            if metadata.st_ino == regular.st_ino:
                metadata = mock.Mock(st_flags=0x2)
            checked(metadata)
        with mock.patch.object(stat, 'UF_IMMUTABLE', 0x2, create=True), mock.patch.object(cleanup, 'restricted_flags', side_effect=restricted):
            self.preserved(path.name, 'flags')
        def unavailable(fd):
            if os.fstat(fd).st_ino == regular.st_ino:
                raise cleanup.CleanupError('attributes unavailable')
        with mock.patch.object(self.probes, 'attributes', side_effect=unavailable):
            self.preserved(path.name, 'attributes')

    def test_linux_mount_added_at_final_boundary_preserves_tree(self):
        target = self.tree()
        with mock.patch.object(self.probes, 'boundary', side_effect=[
                None, None, cleanup.CleanupError('mount boundary')]):
            self.preserved(target.name, 'mount boundary')
        self.assertTrue((target / 'old.txt').exists())

    def test_final_boundary_permission_error_is_preflight(self):
        target = self.tree()
        with mock.patch.object(self.probes, 'boundary', side_effect=[
                None, None, PermissionError(13, 'Permission denied')]), mock.patch.object(cleanup, 'remove_directory') as remover:
            self.preserved(target.name, 'Permission denied')
            remover.assert_not_called()
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
        self.assert_sentinel()

    def test_device_boundary_survives(self):
        self.tree()
        original = cleanup.os.stat
        def changed(path, *args, **kwargs):
            result = original(path, *args, **kwargs)
            if path == 'old.txt':
                values = list(result)
                values[2] = result.st_dev + 1
                return os.stat_result(values)
            return result
        with mock.patch.object(cleanup.os, 'stat', side_effect=changed), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
            self.preserved('scratch', 'boundary')

    def test_open_file_partial_blind_or_failed_data_probe_preserves(self):
        self.tree()
        for field, value in [('activity', cleanup.Observation(True, True)), ('activity', cleanup.Observation(False, None, 'timeout')), ('visibility', cleanup.Observation(True, False)), ('visibility', cleanup.Observation(False, None, 'partial')), ('selected_volume', cleanup.Observation(False, None, 'df failed'))]:
            with self.subTest(field=field, value=value), mock.patch.object(self.probes, field, return_value=value):
                self.preserved('scratch')

    def test_large_walk_exceeding_deadline_preserves(self):
        self.tree()
        original = cleanup.scan_entry
        def expired(*args):
            with mock.patch.object(cleanup.time, 'monotonic', side_effect=range(0, 100000, 100)):
                return original(*args)
        with mock.patch.object(cleanup, 'scan_entry', side_effect=expired):
            self.preserved('scratch', 'timeout')

    def test_selection_listing_is_bounded_too(self):
        self.tree()
        with mock.patch.object(cleanup.time, 'monotonic', side_effect=range(0, 100000, 100)):
            with self.assertRaises(cleanup.CleanupError):
                cleanup.select_names(self.root, [], 'scratch')

    def test_final_visibility_loss_preserves_selected_entry(self):
        self.tree()
        with mock.patch.object(self.probes, 'visibility', side_effect=[cleanup.Observation(True, True), cleanup.Observation(False, False, 'control disappeared')]):
            self.preserved('scratch', 'control')

    def test_top_level_symlink_is_preview_only_and_never_checks_target_activity(self):
        link = self.root / 'link'
        link.symlink_to(self.outside, target_is_directory=True)
        def link_metadata(path, is_link):
            self.assertEqual(path, link)
            self.assertTrue(is_link)
            return cleanup.Observation(True, 'link metadata')
        def link_activity(path, link_only=False):
            self.assertEqual(path, link)
            self.assertTrue(link_only)
            return cleanup.Observation(True, False)
        with mock.patch.object(self.probes, 'size', side_effect=link_metadata), mock.patch.object(self.probes, 'modified_time', side_effect=link_metadata), mock.patch.object(self.probes, 'activity', side_effect=link_activity):
            result = self.apply(['link'])
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertIn('unavailable', result.entries[0].reason)
        self.assertTrue(link.is_symlink())

    def test_top_level_symlink_final_unlink_swap_cannot_delete_replacement_bytes(self):
        link = self.root / 'link'
        link.symlink_to(self.outside, target_is_directory=True)
        later = self.tree('later')
        native_unlink = cleanup.os.unlink
        swapped = False
        def swap_at_unlink(name, *args, **kwargs):
            nonlocal swapped
            if name == 'link' and not swapped:
                link.rename(self.base / 'saved-link')
                self.sentinel.rename(link)
                self.sentinel = link
                swapped = True
            return native_unlink(name, *args, **kwargs)
        with mock.patch.object(cleanup.os, 'unlink', side_effect=swap_at_unlink), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
            result = self.apply(['link', 'later'])
        self.assertTrue(self.sentinel.exists(), 'replacement sentinel bytes were deleted')
        self.assert_sentinel()
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertTrue(link.is_symlink())
        self.assertEqual(result.entries[1].status, 'deleted')
        self.assertFalse(later.exists())

    def test_top_level_symlink_command_activity_preserves_link(self):
        link = self.root / 'link'
        link.symlink_to(self.outside, target_is_directory=True)
        with mock.patch.object(self.probes, 'activity', return_value=cleanup.Observation(True, True)):
            self.preserved('link', 'activity')

    def test_descendant_symlink_is_removed_without_following_referent(self):
        target = self.tree()
        (target / 'outside-link').symlink_to(self.outside, target_is_directory=True)
        result = self.apply(['scratch'])
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertFalse(target.exists())

    @unittest.skipUnless(sys.platform == 'darwin', 'native Darwin symlink flags')
    def test_native_restricted_descendant_symlink_flags_preserve_sibling_bytes(self):
        target = self.tree()
        link = target / 'link'; link.symlink_to(self.sentinel)
        original_flags = link.lstat().st_flags
        for flag, mask in [('uchg', stat.UF_IMMUTABLE), ('uappnd', stat.UF_APPEND)]:
            with self.subTest(flag=flag):
                subprocess.run(['/usr/bin/chflags', '-h', flag, str(link)], check=True, capture_output=True)
                try:
                    self.assertTrue(link.lstat().st_flags & mask)
                    # Confirm the native prohibition without touching any
                    # sibling or referent; a failure leaves the link intact.
                    with self.assertRaises(PermissionError):
                        link.unlink()
                    with mock.patch.object(cleanup, 'remove_directory', side_effect=AssertionError('flagged link reached remover')):
                        inspection = self.inspect([target.name])
                        self.assertTrue(any('flags prevent removal' in reason for reason in inspection.entries[0].reasons))
                        result = cleanup.apply_inspection(inspection, self.probes)
                        self.assertEqual(result.entries[0].status, 'skipped')
                    self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
                    self.assertTrue(link.is_symlink())
                    self.assert_sentinel()
                finally:
                    # Restore only this test-owned symlink for teardown.
                    subprocess.run(['/usr/bin/chflags', '-h', format(original_flags, 'o'), str(link)], check=True, capture_output=True)

    @unittest.skipUnless(sys.platform == 'darwin', 'Darwin symlink descriptor safety')
    def test_symlink_acl_open_cannot_block_on_concurrent_fifo_replacement(self):
        target = self.tree()
        link = target / 'link'; link.symlink_to(self.sentinel)
        native_open = os.open
        def replace_at_open(path, flags, *args, **kwargs):
            if path == link.name:
                link.unlink()
                os.mkfifo(link)
                self.assertTrue(flags & os.O_NONBLOCK, 'substituted FIFO could block inspection')
            return native_open(path, flags, *args, **kwargs)
        with mock.patch.object(cleanup.os, 'open', side_effect=replace_at_open):
            inspection = self.inspect([target.name])
        self.assertIn('symlink changed during inspection', inspection.entries[0].reasons)
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    def test_replaced_target_before_apply_aborts_remaining_entries(self):
        first = self.tree('a')
        later = self.tree('b')
        inspection = self.inspect(['a', 'b'])
        first.rename(self.base / 'saved')
        first.symlink_to(self.outside, target_is_directory=True)
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertTrue(first.is_symlink())
        self.assertTrue(later.exists())
        self.assertTrue(all(row.status == 'skipped' for row in result.entries))

    def test_replaced_parent_before_apply_does_not_follow_replacement(self):
        self.tree()
        inspection = self.inspect(['scratch'])
        self.root.rename(self.base / 'saved-home')
        self.root.symlink_to(self.outside, target_is_directory=True)
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertTrue((self.base / 'saved-home/scratch').exists())

    def test_added_file_after_inspection_aborts_remaining_work(self):
        first = self.tree('a')
        second = self.tree('b')
        inspection = self.inspect(['a', 'b'])
        (first / 'late').write_bytes(b'late writer')
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertTrue(first.exists())
        self.assertTrue(second.exists())
        self.assertTrue(all(row.status == 'skipped' for row in result.entries))
        self.assertTrue(result.entries[1].reason.startswith('not attempted: stopped after a: '))

    def test_stale_file_moved_into_nested_directory_after_preview_is_preserved(self):
        target = self.tree()
        nested = target / 'nested'; nested.mkdir()
        incoming = self.base / 'incoming'
        incoming.write_bytes(b'stale incoming bytes')
        os.utime(incoming, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
        inspection = self.inspect([target.name])
        self.assertEqual(inspection.entries[0].reasons, [])
        incoming = incoming.rename(nested / 'incoming')
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertEqual(result.entries[0].reason, 'entry identity or contents changed')
        self.assertEqual(incoming.read_bytes(), b'stale incoming bytes')
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    def test_protected_symlink_retargeted_into_candidate_after_preview_preserves(self):
        target = self.tree()
        nested = target / 'nested'; nested.mkdir()
        guard = self.root / '.codex'
        guard.symlink_to(self.outside, target_is_directory=True)
        inspection = self.inspect([target.name])
        self.assertEqual(inspection.entries[0].reasons, [])
        guard.unlink()
        guard.symlink_to(nested, target_is_directory=True)
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertEqual(result.entries[0].reason, 'protected identity changed')
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')
        self.assertTrue(nested.is_dir())
        self.assertEqual(guard.resolve(), nested)

    def test_stopped_entries_keep_their_own_preview_reasons(self):
        first, second = self.tree('a'), self.tree('b')
        (second / 'recent').write_text('new')
        inspection = self.inspect(['a', 'b'])
        (first / 'late').write_text('new')
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertIn('not attempted: stopped after a:', result.entries[1].reason)
        self.assertIn('recent regular file', result.entries[1].reason)

    def test_final_inspection_failure_reason_precedes_incomplete_tree_comparison(self):
        target = self.tree()
        inspection = self.inspect([target.name])
        with mock.patch.object(self.probes, 'boundary', side_effect=cleanup.CleanupError('mount inventory unavailable')):
            result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertIn('mount inventory unavailable', result.entries[0].reason)
        self.assertNotIn('contents changed', result.entries[0].reason)

    def test_target_open_failure_before_rmtree_is_skipped_not_partial(self):
        target = self.tree()
        inspection = self.inspect([target.name])
        native_open = os.open
        calls = 0
        def denied_at_removal(path, flags, *args, **kwargs):
            nonlocal calls
            if path == target.name:
                calls += 1
                if calls == 2:
                    raise PermissionError(13, 'fixture pre-removal open denied')
            return native_open(path, flags, *args, **kwargs)
        with mock.patch.object(cleanup.os, 'open', side_effect=denied_at_removal), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
            result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertEqual((target / 'old.txt').read_bytes(), b'old scratch')

    @unittest.skipUnless(sys.platform == 'darwin', 'Darwin unlinked-directory link count')
    def test_unrelated_home_entry_disappearance_after_removal_rescans_once(self):
        target = self.tree()
        transient = self.root / 'vanishing'; transient.write_text('unrelated')
        native_stat = os.stat
        def vanished(path, *args, **kwargs):
            if path == transient.name and not target.exists():
                transient.unlink()
                raise FileNotFoundError(2, 'unrelated home churn')
            return native_stat(path, *args, **kwargs)
        with mock.patch.object(cleanup.os, 'stat', side_effect=vanished), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
            result = self.apply([target.name])
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertFalse(target.exists())

    def test_home_git_added_between_deletions_preserves_remaining_entry(self):
        self.tree('a')
        second = self.tree('b')
        original = cleanup.shutil.rmtree
        def add_git(name, **kwargs):
            original(name, **kwargs)
            (self.root / '.git').mkdir()
        with mock.patch.object(cleanup.shutil, 'rmtree', side_effect=add_git):
            result = self.apply(['a', 'b'])
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertTrue(second.exists())
        self.assertEqual(result.entries[1].status, 'skipped')

    def test_parent_swapped_during_inspection_never_deletes_replacement(self):
        self.tree()
        def replace_parent(path, link):
            self.root.rename(self.base / 'saved-home')
            self.root.symlink_to(self.outside, target_is_directory=True)
            return cleanup.Observation(True, '4K')
        with mock.patch.object(self.probes, 'size', side_effect=replace_parent):
            inspection = self.inspect(['scratch'])
        result = cleanup.apply_inspection(inspection, self.probes)
        self.assertEqual(result.entries[0].status, 'skipped')
        self.assertTrue((self.base / 'saved-home/scratch').exists())

    def test_descendant_swap_inside_rmtree_cannot_follow_outside_link(self):
        target = self.tree()
        nested = target / 'nested'; nested.mkdir()
        old = nested / 'old'; old.write_bytes(b'old fixture')
        os.utime(old, ns=(self.now - 2 * cleanup.DAY_NS,) * 2)
        original = cleanup.os.open
        def swap_on_delete(path, flags, *args, **kwargs):
            if path == 'nested' and not flags & os.O_NOFOLLOW:
                nested.rename(self.base / 'saved-nested')
                nested.symlink_to(self.outside, target_is_directory=True)
            return original(path, flags, *args, **kwargs)
        with mock.patch.object(cleanup.os, 'open', side_effect=swap_on_delete), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
            result = self.apply(['scratch'])
        self.assertEqual(result.entries[0].status, 'partial')
        self.assertTrue(nested.is_symlink())

    def test_target_symlink_swap_at_rmtree_entry_preserves_outside(self):
        target = self.tree('a')
        second = self.tree('b')
        original = cleanup.shutil.rmtree
        def swapped(name, **kwargs):
            target.rename(self.base / 'saved-target')
            target.symlink_to(self.outside, target_is_directory=True)
            return original(name, **kwargs)
        with mock.patch.object(cleanup.shutil, 'rmtree', side_effect=swapped):
            result = self.apply(['a', 'b'])
        self.assertEqual(result.entries[0].status, 'partial')
        self.assertTrue(second.exists())
        self.assertTrue(target.is_symlink())

    def test_different_directory_swap_at_rmtree_entry_preserves_replacement_and_stops(self):
        target = self.tree('a')
        second = self.tree('b')
        replacement = self.base / 'real-replacement'; replacement.mkdir()
        guard = replacement / 'outside-sentinel'; guard.write_bytes(b'preserve moved outside bytes')
        guard.chmod(0o640)
        before = guard.read_bytes(), stat.S_IMODE(guard.stat().st_mode)
        original = cleanup.shutil.rmtree
        swapped = False
        def swap(name, **kwargs):
            nonlocal swapped
            if not swapped:
                target.rename(self.base / 'saved-target')
                replacement.rename(target)
                swapped = True
            return original(name, **kwargs)
        with mock.patch.object(cleanup.shutil, 'rmtree', side_effect=swap):
            result = self.apply(['a', 'b'])
        moved_guard = target / guard.name
        self.assertTrue(moved_guard.exists(), 'replacement sentinel was deleted')
        self.assertEqual((moved_guard.read_bytes(), stat.S_IMODE(moved_guard.stat().st_mode)), before)
        self.assertEqual(result.entries[0].status, 'partial')
        self.assertTrue(second.exists())
        self.assertEqual(result.entries[1].status, 'skipped')

    def test_final_empty_name_swap_reports_partial_and_stops_remaining(self):
        for index, saved_parent in enumerate([self.base, self.root]):
            with self.subTest(moved_within_home=saved_parent == self.root):
                target = self.tree('a' + str(index))
                second = self.tree('b' + str(index))
                replacement = self.base / ('empty-replacement' + str(index)); replacement.mkdir()
                saved = saved_parent / ('saved-original' + str(index))
                original = cleanup.os.rmdir
                swapped = False
                def swap_final_name(name, *args, **kwargs):
                    nonlocal swapped
                    if name == target.name and not swapped:
                        target.rename(saved)
                        replacement.rename(target)
                        swapped = True
                    return original(name, *args, **kwargs)
                with mock.patch.object(cleanup.os, 'rmdir', side_effect=swap_final_name), mock.patch.object(cleanup, 'runtime_supported', return_value=True):
                    result = self.apply([target.name, second.name])
                self.assertTrue(saved.exists())
                self.assertGreater(saved.stat().st_nlink, 0)
                self.assertEqual(result.entries[0].status, 'partial')
                self.assertTrue(second.exists())
                self.assertEqual(result.entries[1].status, 'skipped')

    def test_parent_symlink_swap_at_rmtree_entry_uses_retained_descriptor(self):
        self.tree('a')
        self.tree('b')
        original = cleanup.shutil.rmtree
        def swapped(name, **kwargs):
            self.root.rename(self.base / 'saved-home')
            self.root.symlink_to(self.outside, target_is_directory=True)
            return original(name, **kwargs)
        with mock.patch.object(cleanup.shutil, 'rmtree', side_effect=swapped):
            result = self.apply(['a', 'b'])
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertTrue((self.base / 'saved-home/b').exists())
        self.assertEqual(result.entries[1].status, 'skipped')

    def test_permission_error_reports_possible_partial_deletion_and_stops(self):
        first = self.tree('a')
        second = self.tree('b')
        def partial(name, **kwargs):
            (first / 'old.txt').unlink()
            raise PermissionError('fixture deletion denied')
        with mock.patch.object(cleanup.shutil, 'rmtree', side_effect=partial):
            result = self.apply(['a', 'b'])
        self.assertEqual(result.entries[0].status, 'partial')
        self.assertTrue(first.exists())
        self.assertFalse((first / 'old.txt').exists())
        self.assertTrue(second.exists())

    def test_eligible_tree_disappears_and_actual_space_is_separate(self):
        target = self.tree()
        with mock.patch.object(self.probes, 'selected_volume', side_effect=[cleanup.Observation(True, '45Gi before'), cleanup.Observation(True, '46Gi before apply'), cleanup.Observation(True, '47Gi after')]):
            result = self.apply(['scratch'])
        self.assertFalse(target.exists())
        self.assertEqual(result.entries[0].status, 'deleted')
        self.assertEqual(result.entries[0].original_size, '4.0K')
        self.assertEqual(result.before.value, '46Gi before apply')
        self.assertEqual(result.after.value, '47Gi after')


class ProbeTests(unittest.TestCase):
    def test_darwin_acl_native_errors_cannot_establish_absence(self):
        import ctypes
        import errno
        # Only Darwin's observed ENOENT absence result is accepted. Failures
        # remain unknown even when the descriptor itself is valid.
        with tempfile.TemporaryFile() as stream:
            for error in [errno.ENOENT, errno.EACCES, errno.EINVAL, errno.EIO, 0]:
                library = SimpleNamespace(acl_get_fd_np=mock.Mock(return_value=None), acl_free=mock.Mock())
                with self.subTest(error=error), mock.patch.object(cleanup.platform, 'system', return_value='Darwin'), mock.patch.object(ctypes, 'CDLL', return_value=library), mock.patch.object(ctypes, 'get_errno', return_value=error):
                    if error == errno.ENOENT:
                        cleanup.darwin_acl(stream.fileno())
                    else:
                        with self.assertRaisesRegex(cleanup.CleanupError, 'ACL inspection unavailable'):
                            cleanup.darwin_acl(stream.fileno())
            with mock.patch.object(cleanup.platform, 'system', return_value='Darwin'), mock.patch.object(ctypes, 'CDLL', side_effect=OSError('native API unavailable')):
                with self.assertRaisesRegex(cleanup.CleanupError, 'ACL inspection unavailable'):
                    cleanup.darwin_acl(stream.fileno())

    def test_non_ascii_activity_is_unknown_when_process_rendering_is_ambiguous(self):
        probes = cleanup.OSProbes()
        row = cleanup.Process(123, 1, os.getuid(), 'start', r'tool /tmp/caf\M-C\M-)')
        with mock.patch.dict(os.environ, {'LC_ALL': 'C'}), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, {123: row})), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [])):
            observation = probes.activity(Path('/tmp/café'))
        self.assertFalse(observation.complete)
        self.assertIn('non-ASCII', observation.reason)

    def test_nonprintable_ascii_basename_activity_is_unknown(self):
        probes = cleanup.OSProbes()
        with mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, {})), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [])):
            for character in ['\t', '\n', '\r', '\x1b', '\x7f']:
                with self.subTest(character=repr(character)):
                    observation = probes.activity(Path('/tmp/name' + character + 'suffix'))
                    self.assertFalse(observation.complete)
                    self.assertIn('nonprintable', observation.reason)
            # Only the selected basename needs literal command rendering.
            observation = probes.activity(Path('/tmp/café\n/printable-name'))
            self.assertTrue(observation.complete)
            self.assertFalse(observation.value)

    def test_shell_operator_boundaries_preserve_command_references(self):
        for delimiter in ['&&', '|', '||', '&', '<', '>', '`', ';']:
            with self.subTest(delimiter=delimiter):
                self.assertTrue(cleanup.command_references('cd .scratch-a' + delimiter + 'other', Path('/tmp/.scratch-a')))
        self.assertFalse(cleanup.command_references('tool .scratch-ab', Path('/tmp/.scratch-a')))

    def test_linux_namespace_root_names_preserve_mount_safety(self):
        root = b'10 1 8:1 / / rw - ext4 /dev/example rw\n'
        ns = b'11 10 0:4 net:[4026531840] /run/netns/example rw - nsfs nsfs rw\n'
        cleanup.linux_mount_scope(root + ns, Path('/home/work'), 10)
        for bad in [ns.replace(b'/run/netns/example', b'relative'), ns.replace(b'/run/netns/example', b'/home/work/nested'), ns.replace(b'11 10', b'11 99'), ns.replace(b'nsfs nsfs', b'ext4 /dev/example')]:
            with self.subTest(bad=bad), self.assertRaises(cleanup.CleanupError):
                cleanup.linux_mount_scope(root + bad, Path('/home/work'), 10)

    def test_linux_ioctl_flags_and_mount_mismatch_refuse(self):
        import fcntl
        probes = cleanup.OSProbes()
        probes.home_mount_id = 9
        for value in [0, 0x10, 0x20]:
            def ioctl(fd, request, flags, mutate):
                self.assertTrue(mutate)
                flags[0] = value
            with self.subTest(value=value), mock.patch.object(cleanup, 'descriptor_mount_id', return_value=9), mock.patch.object(fcntl, 'ioctl', side_effect=ioctl):
                if value:
                    with self.assertRaisesRegex(cleanup.CleanupError, 'immutable or append-only'):
                        probes.attributes(123)
                else:
                    probes.attributes(123)
        with mock.patch.object(cleanup, 'descriptor_mount_id', return_value=9), mock.patch.object(fcntl, 'ioctl', side_effect=OSError('denied')):
            with self.assertRaisesRegex(cleanup.CleanupError, 'attributes unavailable'):
                probes.attributes(123)
        with mock.patch.object(cleanup, 'descriptor_mount_id', return_value=10), mock.patch.object(fcntl, 'ioctl', side_effect=AssertionError('cross-mount ioctl')):
            with self.assertRaisesRegex(cleanup.CleanupError, 'mount boundary'):
                probes.attributes(123)

    def test_bind_preserves_linux_boundary_and_attributes_gates(self):
        for linux in [True, False]:
            probes = cleanup.OSProbes()
            probes.linux = linux
            bound = probes.bind()
            if linux:
                with mock.patch.object(cleanup, 'bounded_read', return_value=b'malformed inventory'), mock.patch.object(cleanup, 'descriptor_mount_id', return_value=9):
                    with self.assertRaisesRegex(cleanup.CleanupError, 'mount inventory'):
                        bound.boundary(Path('/fixture'), 123)
                with mock.patch.object(cleanup, 'descriptor_mount_id', return_value=10):
                    with self.assertRaisesRegex(cleanup.CleanupError, 'mount boundary'):
                        bound.attributes(123)
            else:
                self.assertIsNone(bound.boundary)
                self.assertIsNone(bound.attributes)

    def test_signed_uid_and_other_identity_columns(self):
        p = cleanup.OSProbes()
        foreign_pid = os.getpid() + 1
        row = f'{foreign_pid} 1 -2 Sat Nov 28 12:00:00 2026 tool /tmp/café'
        for text, valid in [(row, True), (row.replace('-2', '−2'), False),
                            ('-' + row, False), (row.replace(f'{foreign_pid} 1', f'{foreign_pid} -1'), False),
                            (row + '\n' + row, False), (f'{foreign_pid} 1 -2 Sat', False)]:
            with self.subTest(text=text), mock.patch.object(p, 'run', return_value=subprocess.CompletedProcess([], 0, text, '')):
                self.assertEqual(p.processes().complete, valid)
                if valid:
                    self.assertEqual(p.processes().value[foreign_pid].uid, -2)
                    self.assertFalse(p.activity(Path('/tmp/café'), True).complete)
                    self.assertFalse(p.activity(Path('/tmp/quiet'), True).value)

    def test_time_locale_preserves_character_locale(self):
        p = cleanup.OSProbes()
        with mock.patch.dict(os.environ, {'LC_ALL': 'en_US.UTF-8'}), mock.patch.object(subprocess, 'run') as run:
            p.run(['/bin/ps'])
            env = run.call_args.kwargs['env']
            self.assertNotIn('LC_ALL', env)
            self.assertEqual(env['LC_CTYPE'], 'en_US.UTF-8')
            self.assertEqual(env['LC_TIME'], 'C')

    def test_volume_probe_uses_selected_root(self):
        root = Path('/fixture/example')
        p = cleanup.OSProbes(root=root)
        with mock.patch.object(p, 'text_probe') as run:
            p.selected_volume()
            self.assertEqual(run.call_args.args[0][-1], str(root))

    def test_linux_mount_inventory_and_boundaries(self):
        root = b'10 1 8:1 / / rw - ext4 /dev/example rw\n'
        bind = b'11 10 8:1 /source /home/work/file rw - ext4 /dev/example rw\n'
        sibling = bind.replace(b'/home/work/file', b'/other')
        for data in [root.replace(b'10 1 ', b'10 11 ') + sibling,
                     root + sibling.replace(b'/source', rb'/source\123'),
                     b'', root[:-1], root + b'bad\n', root + root, root + bind,
                     root.replace(b'ext4', b'overlay'), root + bind.replace(b'11 10', b'11 99')]:
            with self.subTest(data=data), self.assertRaises(cleanup.CleanupError):
                cleanup.linux_mount_scope(data, Path('/home/work'), 10)
        cleanup.linux_mount_scope(root, Path('/home/work'), 10)
        cleanup.linux_mount_scope(root.replace(b'10 1 ', b'10 10 '), Path('/home/work'), 10)

    @unittest.skipUnless(sys.platform == 'linux', 'Linux ext4 descriptor checks')
    def test_native_linux_ext4_boundaries_and_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp).resolve()
            p = cleanup.OSProbes(root=path)
            fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
            try:
                mount_id = cleanup.descriptor_mount_id(fd)
                inventory = cleanup.bounded_read('/proc/self/mountinfo', 4 * 1024 * 1024)
                matching = [row for row in inventory.splitlines() if row.split(b' ', 1)[0] == str(mount_id).encode()]
                self.assertEqual(len(matching), 1, 'fixture mount identity missing or ambiguous')
                fields = matching[0].split()
                filesystem = fields[fields.index(b'-') + 1]
                if filesystem != b'ext4':
                    self.skipTest('positively identified fixture filesystem: ' + filesystem.decode('ascii'))
                p.boundary(path / 'example', fd)
                p.attributes(fd)
            finally:
                os.close(fd)

    def test_observed_macos_lsof_exit_codes_do_not_hide_use(self):
        cases = [(1, '', '', True, False), (1, 'p123\ncPython\nf3\nn/tmp/fixture\n', '', True, True), (0, 'p123\ncPython\nfcwd\nn/tmp/fixture\n', '', True, True), (1, '', 'warning', False, None), (0, '', '', False, None), (2, '', '', False, None), (1, 'unrecognized\n', '', False, None)]
        for code, out, err, complete, value in cases:
            with self.subTest(code=code, out=out, err=err):
                result = cleanup.parse_lsof(subprocess.CompletedProcess([], code, out, err))
                self.assertEqual((result.complete, bool(result.value) if result.complete else None), (complete, value))

    def test_partial_or_repeated_lsof_fields_cannot_certify_coverage(self):
        for output in ['p123\ncPython\nf3\nn/tmp/fixture\np124\ncPython\n', 'p123\ncPython\nf3\nn/tmp/fixture\ncOther\n', 'p123\ncPython\nf3\nf4\nn/tmp/fixture\n']:
            self.assertFalse(cleanup.parse_lsof(subprocess.CompletedProcess([], 1, output, '')).complete)

    def test_ancestor_command_reference_is_not_blanket_excluded(self):
        probes = cleanup.OSProbes()
        rows = {os.getpid(): cleanup.Process(os.getpid(), os.getppid(), os.getuid(), 'now', 'helper /tmp/target'), os.getppid(): cleanup.Process(os.getppid(), 1, os.getuid(), 'then', 'parent /tmp/target')}
        with mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [])), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)):
            self.assertTrue(probes.activity(Path('/tmp/target')).value)

    def test_lsof_holder_activity_needs_no_command_reference(self):
        probes = cleanup.OSProbes()
        path = Path('/fixture/held-directory')
        rows = {20: cleanup.Process(20, 1, 1000, 'own', 'inspector'), 30: cleanup.Process(30, 1, 1000, 'other', 'holder')}
        for descriptor in ['cwd', '3']:
            with self.subTest(descriptor=descriptor), mock.patch.object(cleanup.os, 'getpid', return_value=20), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [(30, descriptor, str(path))])):
                observation = probes.activity(path)
                self.assertTrue(observation.complete)
                self.assertTrue(observation.value)
                self.assertEqual(observation.reason, 'open file or cwd activity')

    def test_independent_control_requires_matching_lsof_pid_and_canonical_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp).resolve() / 'control'; path.write_bytes(b'control')
            rows = {1: cleanup.Process(1, 0, 0, 'boot', 'init'), 20: cleanup.Process(20, 1, 1000, 'own', 'inspector'), 30: cleanup.Process(30, 1, 1000, 'other', 'holder')}
            for records in [[], [(31, '3', str(path))], [(30, '3', str(path.with_name('other')))]]:
                probes = cleanup.OSProbes(30, path)
                with self.subTest(records=records), mock.patch.object(cleanup.os, 'getpid', return_value=20), mock.patch.object(cleanup.os, 'getuid', return_value=1000), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, records)):
                    result = probes.visibility()
                    self.assertFalse(result.complete)
                    self.assertFalse(result.value)
                    self.assertEqual(result.reason, 'control not seen by lsof at canonical control path')
                    with mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [(30, '3', str(path))])):
                        visible = probes.visibility()
                        self.assertTrue(visible.complete)
                        self.assertTrue(visible.value)

    def test_changed_control_file_cannot_reuse_previous_visibility(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp).resolve() / 'control'; path.write_bytes(b'control')
            own, parent, other = os.getpid(), os.getppid(), os.getpid() + 1000000
            rows = {own: cleanup.Process(own, parent, os.getuid(), 'own-start', 'helper'), parent: cleanup.Process(parent, 1, os.getuid(), 'parent-start', 'parent'), 1: cleanup.Process(1, 0, 0, 'boot', 'launchd'), other: cleanup.Process(other, 1, os.getuid(), 'control-start', 'other')}
            probes = cleanup.OSProbes(other, path)
            with mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [(other, '3', str(path))])):
                self.assertTrue(probes.visibility().value)
                path.rename(path.with_name('saved'))
                path.write_bytes(b'replacement')
                self.assertFalse(probes.visibility().value)

    def test_path_matching_requires_a_boundary_but_includes_child_paths(self):
        for command, expected in [('tool /tmp/target', True), ('tool /tmp/target/a', True), ('tool --file=/tmp/target', True), ('tool /tmp/target-other', False)]:
            self.assertEqual(cleanup.command_references(command, Path('/tmp/target')), expected)

    def test_relative_quoted_and_option_path_components_preserve_active_entries(self):
        for command, expected in [('python .cf-example/script.py', True), ('tool "./.cf-example/script.py"', True), ('tool --cwd=.cf-example', True), ("tool --file='.cf-example/script.py'", True), ('tool .cf-example-other/script.py', False), ('tool x.cf-example/script.py', False)]:
            self.assertEqual(cleanup.command_references(command, Path('/fixture/home/.cf-example')), expected, command)

    def test_link_activity_reads_process_text_without_lsof_target_probe(self):
        probes = cleanup.OSProbes()
        rows = {os.getpid(): cleanup.Process(os.getpid(), os.getppid(), os.getuid(), 'own', 'helper'), os.getppid(): cleanup.Process(os.getppid(), 1, os.getuid(), 'parent', 'tool --file=link/script.py')}
        with mock.patch.object(probes, 'lsof', side_effect=AssertionError('link target probed')), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)):
            self.assertTrue(probes.activity(Path('/fixture/home/link'), link_only=True).value)

    def test_timeout_stderr_and_unknown_results_are_incomplete(self):
        probes = cleanup.OSProbes()
        for response in [subprocess.TimeoutExpired('lsof', 1), subprocess.CompletedProcess([], 0, '', 'warning'), subprocess.CompletedProcess([], 9, '', '')]:
            with self.subTest(response=response):
                kwargs = {'side_effect': response} if isinstance(response, Exception) else {'return_value': response}
                with mock.patch.object(cleanup.subprocess, 'run', **kwargs):
                    self.assertFalse(probes.activity(Path('/disposable-not-enumerated')).complete)
                    self.assertFalse(probes.processes().complete)

    def test_self_ancestor_and_descendant_controls_cannot_prove_visibility(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp).resolve() / 'control'
            path.write_text('control')
            for current, parent, inspector_uid in [(302, 301, 1000), (2, 1, 0)]:
                other = current + 1
                cases = [(current, parent, inspector_uid), (parent, 0 if parent == 1 else 1, inspector_uid), (other, current, inspector_uid), (other, 1, inspector_uid + 1), (other, 1, -2)]
                for pid, ppid, uid in cases:
                    rows = {1: cleanup.Process(1, 0, 0, 'start', 'init'), current: cleanup.Process(current, parent, inspector_uid, 'start', 'helper')}
                    if parent != 1:
                        rows[parent] = cleanup.Process(parent, 1, inspector_uid, 'start', 'parent')
                    # Self/ancestor controls keep their existing process row.
                    # Replacing init with ppid=1 would manufacture a cycle.
                    if pid not in rows:
                        rows[pid] = cleanup.Process(pid, ppid, uid, 'start', 'control')
                    probes = cleanup.OSProbes(pid, path)
                    with self.subTest(current=current, parent=parent, uid=inspector_uid, control=pid, control_uid=uid), mock.patch.object(cleanup.os, 'getpid', return_value=current), mock.patch.object(cleanup.os, 'getuid', return_value=inspector_uid), mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [(pid, '3', str(path))])):
                        result = probes.visibility()
                        self.assertFalse(result.value)
                        self.assertIn('ownership' if uid != inspector_uid else 'invocation ancestry', result.reason)

    def test_control_canonicalizes_parent_alias_and_reports_path_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            real = base / 'real'; real.mkdir()
            path = real / 'control'; path.write_text('fixture')
            alias = base / 'alias'; alias.symlink_to(real, target_is_directory=True)
            own, other = os.getpid(), os.getpid() + 1000000
            rows = {own: cleanup.Process(own, 1, os.getuid(), 'own', 'helper'), 1: cleanup.Process(1, 0, 0, 'boot', 'init'), other: cleanup.Process(other, 1, os.getuid(), 'control', 'holder')}
            probes = cleanup.OSProbes(other, alias / 'control')
            with mock.patch.object(probes, 'processes', return_value=cleanup.Observation(True, rows)), mock.patch.object(probes, 'lsof', return_value=cleanup.Observation(True, [(other, '3', str(path))])):
                self.assertTrue(probes.visibility().value)
                probes.control_path = Path('relative')
                self.assertIn('absolute', probes.visibility().reason)
                probes.control_path = alias
                self.assertIn('direct file or directory', probes.visibility().reason)

    @unittest.skipUnless(sys.platform in ('darwin', 'linux'), 'native Unix probes unavailable')
    def test_real_quiet_open_cwd_recent_and_independent_positive_control(self):
        lsof = '/usr/bin/lsof' if sys.platform == 'linux' else '/usr/sbin/lsof'
        if not os.access(lsof, os.X_OK):
            self.skipTest('native lsof unavailable')
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            # The production process matcher conservatively recognizes a
            # basename anywhere in argv. Concurrent suite runs need unique
            # names so their probe processes do not mark each other active.
            quiet = base / ('quiet-' + base.name); quiet.mkdir()
            held = base / ('held-' + base.name); held.mkdir()
            file = held / 'file'; file.write_text('fixture')
            holder_code = "import json,os,sys,time; paths=json.load(sys.stdin); f=open(paths[0]); os.chdir(paths[1]); print('ready',flush=True); time.sleep(60)"
            holder = subprocess.Popen([sys.executable, '-c', holder_code], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            try:
                holder.stdin.write(json.dumps([str(file), str(held)]))
                holder.stdin.close()
                self.assertEqual(holder.stdout.readline().strip(), 'ready')
                code = """import importlib.util,json,pathlib,sys
s=importlib.util.spec_from_file_location('bound_cleanup',sys.argv[1]); m=importlib.util.module_from_spec(s); sys.modules[s.name]=m; s.loader.exec_module(m)
p=m.OSProbes(int(sys.argv[2]),pathlib.Path(sys.argv[3]))
v=p.visibility(); q=p.activity(pathlib.Path(sys.argv[4])); h=p.activity(pathlib.Path(sys.argv[5])); raw=p.lsof(['+D',sys.argv[5]])
print(json.dumps({'visibility':[v.complete,v.value,v.reason],'quiet':[q.complete,q.value,q.reason],'held':[h.complete,h.value,h.reason],'raw':[raw.complete,raw.value,raw.reason]}))
"""
                proc = subprocess.run([sys.executable, '-c', code, str(MODULE), str(holder.pid), str(file), str(quiet), str(held)], capture_output=True, text=True, timeout=30)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                data = json.loads(proc.stdout)
                if not data['visibility'][0] or not data['visibility'][1]:
                    raw = subprocess.run([lsof, '-nP', '-Fpcfn', '-a', '-p', str(holder.pid), str(file)], capture_output=True, text=True, timeout=10)
                    if raw.stderr or ('p' + str(holder.pid) + '\n') not in raw.stdout:
                        self.skipTest('actual runtime process visibility unavailable: ' + str(data['visibility'][2]))
                    self.fail('native control visible but helper did not qualify it: ' + str(data))
                self.assertEqual(data['quiet'][:2], [True, False], data)
                self.assertEqual(data['held'][:2], [True, True], data)
                self.assertEqual(data['held'][2], 'open file or cwd activity', data)
                self.assertTrue(data['raw'][0], data)
                self.assertTrue(any(p == holder.pid and fd == 'cwd' and name == str(held) for p, fd, name in data['raw'][1]), data)
                self.assertTrue(any(p == holder.pid and fd.isdecimal() and name == str(file) for p, fd, name in data['raw'][1]), data)
                stats = [file.stat()]
                self.assertTrue(cleanup.recent_files(stats, time.time_ns()).value)
            finally:
                holder.terminate()
                holder.wait(timeout=5)
                holder.stdout.close()


if __name__ == '__main__':
    unittest.main()
