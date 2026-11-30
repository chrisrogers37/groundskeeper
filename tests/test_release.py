"""Exercise release packaging against a disposable, committed fixture."""

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile

from test_packaging import ROOT, make_pack, write


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="groundskeeper-release-test-")
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name).resolve()
        self.source = self.base / "source"
        self.output = self.base / "release"
        make_pack(self.source)
        write(self.source / ".gitignore", "ignored/\n")
        write(self.source / ".github/workflows/ci.yml", "name: Synthetic CI\n")
        write(self.source / "SECURITY.md", "Synthetic security policy.\n")
        write(self.source / "docs/release.md", "Synthetic release instructions.\n")
        self.design = "docs/designs/2026-11-28-remote-host-discovery.md"
        write(self.source / self.design, "[Support](../support.md)\n")
        self.script = "skills/groundskeeper-hosts/scripts/cleanup.py"
        write(self.source / self.script, "# Inert executable fixture.\n")
        (self.source / self.script).chmod(0o755)
        self.git("-c", "init.templateDir=", "init", "-q", "--object-format=sha1")
        self.revision = self.commit()

    def git(self, *args):
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        command = ["git", "-C", str(self.source), "-c", "core.hooksPath=/dev/null",
                   "-c", "core.fsmonitor=false", "-c", "commit.gpgsign=false",
                   "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args]
        return subprocess.run(command, capture_output=True, check=True, env=env).stdout

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Synthetic fixture")
        return self.git("rev-parse", "HEAD").decode().strip()

    def build(self, *, output=None, revision=None, timezone="UTC"):
        command = [sys.executable, str(ROOT / "scripts/build_release.py"), "--source-root",
                   str(self.source), "--rev", revision or self.revision,
                   "--output", str(output or self.output)]
        env = {**os.environ, "TZ": timezone}
        return subprocess.run(command, text=True, capture_output=True, check=False, env=env)

    def refused(self, message, **kwargs):
        result = self.build(**kwargs)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def verify_delivery(self, *, tag="v0.2.0-rc.2", revision=None):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts/verify_release.py"), "--rev",
             revision or self.revision, "--tag", tag, str(self.output)],
            capture_output=True, text=True, check=False,
        )

    def test_delivery_accepts_exact_builder_outputs(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.verify_delivery()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_delivery_rejects_wrong_commit_or_tag(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        for tag, revision in (("v0.2.0-rc.2", "0" * 40),
                              ("v0.2.1", self.revision),
                              ("v0.2.0-rc.2\nextra", self.revision)):
            with self.subTest(tag=tag, revision=revision):
                result = self.verify_delivery(tag=tag, revision=revision)
                self.assertEqual(result.returncode, 1, result.stderr)

    def test_delivery_rejects_changed_files(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, contents in (("groundskeeper-0.2.0-muse.zip", b"substituted"),
                               ("SHA256SUMS", b""), ("extra.zip", b"unexpected")):
            with self.subTest(name=name):
                path = self.output / name
                original = path.read_bytes() if path.exists() else None
                path.write_bytes(contents)
                result = self.verify_delivery()
                self.assertEqual(result.returncode, 1, result.stderr)
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

    def test_reproducible_archives_exact_members_and_manifest(self):
        write(self.source / "ignored/private.txt", "Must stay outside all archives.\n")
        other = self.base / "other-release"
        for output, timezone in ((self.output, "UTC"), (other, "Pacific/Auckland")):
            result = self.build(output=output, timezone=timezone)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        files = {p.name: p.read_bytes() for p in self.output.iterdir()}
        self.assertEqual(files, {p.name: p.read_bytes() for p in other.iterdir()})
        archive_names = {f"groundskeeper-0.2.0-{target}.zip" for target in ("source", "grok", "muse")}
        self.assertEqual(set(files), archive_names | {"SHA256SUMS", "manifest.json"})
        self.assertEqual(json.loads(files["manifest.json"]), {
            "package": "Groundskeeper", "version": "0.2.0", "source_commit": self.revision,
            "artifacts": {name: {"sha256": hashlib.sha256(files[name]).hexdigest(),
                                 "bytes": len(files[name])} for name in archive_names},
        })
        self.assertEqual(files["SHA256SUMS"].decode().splitlines(), [
            f"{hashlib.sha256(files[name]).hexdigest()}  {name}" for name in sorted(archive_names)
        ])
        tracked = set(self.git("ls-tree", "-r", "--name-only", self.revision).decode().splitlines())
        allowlist = {"README.md", "LICENSE", "UPSTREAM.md", "docs/install.md", "docs/support.md", self.design}
        grok = {p for p in tracked if p in allowlist or p.startswith((".cursor-plugin/", "skills/"))}
        for name, expected in (("source", tracked), ("grok", grok)):
            with zipfile.ZipFile(self.output / f"groundskeeper-0.2.0-{name}.zip") as archive:
                entries = archive.infolist()
                self.assertEqual({e.filename for e in entries if not e.is_dir()}, expected)
                self.assertEqual(len({e.filename for e in entries}), len(entries))
                for entry in entries:
                    self.assertFalse(stat.S_ISLNK(entry.external_attr >> 16))
                    if not entry.is_dir():
                        self.assertEqual(archive.read(entry), self.git("show", f"{self.revision}:{entry.filename}"))
                self.assertEqual(stat.S_IMODE(archive.getinfo(self.script).external_attr >> 16), 0o755)
        export = self.base / "export"
        result = subprocess.run([sys.executable, str(ROOT / "scripts/export_muse.py"),
                                 "--source-root", str(self.source), "--revision", self.revision,
                                 "--output", str(export)], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with zipfile.ZipFile(self.output / "groundskeeper-0.2.0-muse.zip") as archive:
            hashes = {e.filename: hashlib.sha256(archive.read(e)).hexdigest()
                      for e in archive.infolist() if not e.is_dir()}
            self.assertEqual(hashes, json.loads(result.stdout)["files"])
        self.assertEqual(self.git("status", "--porcelain"), b"")

    def test_rejects_ref_abbreviation_other_revision_and_dirty_tree(self):
        for revision in ("HEAD", self.revision[:12], "0" * 40):
            with self.subTest(revision=revision):
                self.refused("revision", revision=revision)
        write(self.source / "untracked.txt", "Fixture change.\n")
        self.refused("source must be clean")
        self.assertFalse(self.output.exists())

    def test_ignores_active_git_commit_and_blob_replacements(self):
        original = (self.source / "README.md").read_bytes()
        original_id = self.git("rev-parse", self.revision + ":README.md").decode().strip()
        write(self.source / "README.md", "Replacement fixture.\n")
        replacement_revision = self.commit()
        replacement_id = self.git("rev-parse", replacement_revision + ":README.md").decode().strip()
        self.git("reset", "--hard", self.revision)
        self.git("replace", self.revision, replacement_revision)
        self.git("replace", original_id, replacement_id)
        self.assertEqual(self.git("show", "HEAD:README.md"), b"Replacement fixture.\n")
        self.assertEqual(self.git("cat-file", "blob", original_id), b"Replacement fixture.\n")
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for name in ("source", "grok"):
            with zipfile.ZipFile(self.output / f"groundskeeper-0.2.0-{name}.zip") as archive:
                self.assertEqual(archive.read("README.md"), original)

    def test_refuses_existing_destination_and_symlinks(self):
        self.output.mkdir()
        sentinel = self.output / "sentinel"
        sentinel.write_bytes(b"Keep this.")
        self.refused("already exists")
        self.assertEqual(list(self.output.iterdir()), [sentinel])
        self.assertEqual(sentinel.read_bytes(), b"Keep this.")
        self.refused("already exists", output=sentinel)
        self.assertEqual(sentinel.read_bytes(), b"Keep this.")

        link = self.base / "link"
        for target in (self.output, self.base / "absent"):
            with self.subTest(target=target):
                link.symlink_to(target, target_is_directory=True)
                self.refused("already exists", output=link)
                self.assertEqual(link.readlink(), target)
                link.unlink()
        self.assertFalse((self.base / "absent").exists())

    def test_refuses_direct_and_aliased_destinations_inside_source(self):
        protected = self.source / "ignored"
        protected.mkdir()
        alias = self.base / "alias"
        alias.symlink_to(protected, target_is_directory=True)
        case_alias = self.source.with_name(self.source.name.upper()) / "ignored"
        parents = [protected, alias]
        if case_alias.exists():
            parents.append(case_alias)
        for parent in parents:
            with self.subTest(parent=parent):
                self.refused("outside the source checkout", output=parent / "release")
        self.assertEqual(list(protected.iterdir()), [])

    def test_rejects_archive_attributes_that_drop_or_rewrite_committed_bytes(self):
        write(self.source / "README.md", "$Format:%H$\n")
        for attribute in ("export-ignore", "export-subst"):
            with self.subTest(attribute=attribute):
                write(self.source / ".gitattributes", f"README.md {attribute}\n")
                self.revision = self.commit()
                self.refused("committed", output=self.output)
                self.assertFalse(self.output.exists())

    def test_rejects_grok_link_to_file_present_only_in_source_archive(self):
        write(self.source / "README.md", "[Release](docs/release.md)\n")
        self.revision = self.commit()
        self.refused("Grok archive")
        self.assertFalse(self.output.exists())

    def test_rejects_inexact_case_in_archive_link(self):
        write(self.source / self.design, "[Support](../SUPPORT.md)\n")
        self.revision = self.commit()
        self.refused("missing reference: 2026-11-28-remote-host-discovery.md -> ../SUPPORT.md")
        self.assertFalse(self.output.exists())

    def test_rejects_committed_symlinks(self):
        link = self.source / "docs/alias.md"
        link.symlink_to("support.md")
        self.revision = self.commit()
        self.refused("committed tree contains a symlink")
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
