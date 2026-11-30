#!/usr/bin/env python3
"""Build and verify local Groundskeeper release archives from an exact clean HEAD."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import tarfile
import tempfile
import unicodedata
import zipfile

import validate_pack
from export_muse import ExportError, git, output_mapping, portable_path, require_clean_revision


GROK_PATHS = (
    ".cursor-plugin/", "skills/", "README.md", "LICENSE", "UPSTREAM.md",
    "docs/install.md", "docs/support.md", "docs/designs/2026-11-28-remote-host-discovery.md",
)
GIT_MODES = {"100644": 0o644, "100755": 0o755}


def checked_output(source, output):
    if os.path.lexists(output):
        raise ExportError("output already exists")
    parent = output.parent.resolve(strict=True)
    if any(source.samefile(directory) for directory in (parent, *parent.parents)):
        raise ExportError("output must be outside the source checkout")
    return parent / output.name


def committed_files(source, revision):
    files = {}
    tree = git(source, "ls-tree", "-r", "-z", "--full-tree", revision)
    for entry in tree.rstrip(b"\x00").split(b"\x00"):
        metadata, raw_path = entry.split(b"\t", 1)
        mode, kind, object_id = metadata.decode("ascii").split()
        if kind != "blob" or mode not in GIT_MODES:
            raise ExportError("committed tree contains a symlink, submodule or unsupported mode")
        path = raw_path.decode("utf-8")
        portable_path(path)
        files[path] = (git(source, "cat-file", "blob", object_id), GIT_MODES[mode])

    dirs = {p.as_posix() for path in files for p in PurePosixPath(path).parents}
    names = files.keys() | dirs
    if files.keys() & dirs or len(names) != len({unicodedata.normalize("NFC", p).casefold() for p in names}):
        raise ExportError("committed tree contains colliding paths")

    # Git's tar preserves committed content without a local-time ZIP header.
    # Verify the archive against the tree to catch export-ignore or export-subst.
    archived = {}
    with tarfile.open(fileobj=io.BytesIO(git(source, "archive", "--format=tar", revision)), mode="r:") as archive:
        for entry in archive:
            if entry.isdir():
                if entry.name not in dirs:
                    raise ExportError("unexpected directory in committed archive")
                continue
            if not entry.isfile() or entry.name in archived or entry.name not in files:
                raise ExportError("unexpected entry in committed archive")
            with archive.extractfile(entry) as stream:
                archived[entry.name] = (stream.read(), files[entry.name][1])
    if archived != files:
        raise ExportError("Git archive membership or bytes differ from the committed tree")
    return archived


def verify_and_zip(files, staging=None):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_STORED) as archive:
        for path, (data, mode) in sorted(files.items()):
            entry = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | mode) << 16
            archive.writestr(entry, data)
    with zipfile.ZipFile(stream) as archive:
        if sorted(archive.namelist()) != sorted(files):
            raise ExportError("ZIP membership mismatch")
        for entry in archive.infolist():
            data, mode = files[entry.filename]
            payload = archive.read(entry)
            if (entry.orig_filename != entry.filename
                    or entry.external_attr >> 16 != (stat.S_IFREG | mode)
                    or payload != data):
                raise ExportError("ZIP entry type, mode or bytes mismatch")
            if staging is not None:
                target = staging / entry.filename
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    output.write(payload)
    return stream.getvalue()


def release_archives(source, revision, staging):
    files = committed_files(source, revision)
    source_zip = verify_and_zip(files, staging / "source")
    errors = validate_pack.validate(staging / "source") + validate_pack.validate_archive(staging / "source")
    if errors:
        raise ExportError("source archive: " + "; ".join(errors))
    version = json.loads(files[validate_pack.MANIFESTS[0]][0])["version"]

    grok = {}
    for allowed in GROK_PATHS:
        included = {path: payload for path, payload in files.items()
                    if path == allowed or (allowed.endswith("/") and path.startswith(allowed))}
        if not included:
            raise ExportError(f"Grok archive requires committed path {allowed}")
        grok.update(included)
    grok_zip = verify_and_zip(grok, staging / "grok")
    errors = validate_pack.validate_archive(staging / "grok")
    if errors:
        raise ExportError("Grok archive: " + "; ".join(errors))

    muse = output_mapping({path: data for path, (data, _) in files.items()
                           if path.startswith("skills/")}, validate_pack.LEGACY_ID)
    muse_zip = verify_and_zip({path: (data, 0o644) for path, data in muse.items()})
    archives = {f"groundskeeper-{version}-{target}.zip": archive for target, archive in
                (("source", source_zip), ("grok", grok_zip), ("muse", muse_zip))}
    artifacts = {name: {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
                 for name, data in sorted(archives.items())}
    manifest = {"package": "Groundskeeper", "version": version, "source_commit": revision, "artifacts": artifacts}
    archives["SHA256SUMS"] = "".join(f"{info['sha256']}  {name}\n" for name, info in artifacts.items()).encode()
    archives["manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    return archives


def write_release(output, contents):
    # Keep writes scoped to the new directory, even if a final path is replaced.
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    parent_fd = os.open(output.parent, flags)
    try:
        os.mkdir(output.name, mode=0o700, dir_fd=parent_fd)
        try:
            output_fd = os.open(output.name, flags, dir_fd=parent_fd)
            try:
                for name, data in contents.items():
                    fd = os.open(name, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=output_fd)
                    with os.fdopen(fd, "w+b") as stream:
                        stream.write(data)
                        stream.seek(0)
                        if stream.read() != data:
                            raise ExportError(f"release readback mismatch: {name}")
            finally:
                os.close(output_fd)
        except (OSError, ExportError) as exc:
            raise ExportError(f"partial release directory retained: {exc}") from exc
    finally:
        os.close(parent_fd)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--rev", required=True, help="full lowercase 40-character SHA equal to HEAD")
    parser.add_argument("--output", type=Path, required=True, help="fresh directory outside the checkout")
    args = parser.parse_args(argv)
    try:
        if (os.name != "posix" or not {os.open, os.mkdir} <= os.supports_dir_fd
                or not all(hasattr(os, flag) for flag in ("O_DIRECTORY", "O_NOFOLLOW"))):
            raise ExportError("release build requires POSIX descriptor-relative file operations")
        if args.source_root.is_symlink():
            raise ExportError("source root may not be a symlink")
        source = args.source_root.resolve(strict=True)
        require_clean_revision(source, args.rev)
        output = checked_output(source, args.output)
        with tempfile.TemporaryDirectory(prefix="groundskeeper-release-", dir=output.parent) as scratch:
            archives = release_archives(source, args.rev, Path(scratch))
        require_clean_revision(source, args.rev)
        if checked_output(source, args.output) != output:
            raise ExportError("output parent changed during build")
        write_release(output, archives)
        print(f"Verified local archives from {args.rev} in {output}")
    except (ExportError, OSError, ValueError, tarfile.TarError, zipfile.BadZipFile) as exc:
        print(f"Release build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
