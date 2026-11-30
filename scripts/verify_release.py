"""Verify an exact Groundskeeper release directory after download."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def verify_release(directory, revision, tag):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("expected a full lowercase commit SHA")
    tag_parts = re.fullmatch(r"v([0-9]+\.[0-9]+\.[0-9]+)(?:-rc\.[1-9][0-9]*)?", tag)
    if not tag_parts:
        raise ValueError("expected a release tag vX.Y.Z or vX.Y.Z-rc.N")

    version = tag_parts[1]
    names = sorted(f"groundskeeper-{version}-{target}.zip" for target in ("source", "grok", "muse"))
    files = {entry.name: entry for entry in directory.iterdir()}
    if files.keys() != {*names, "manifest.json", "SHA256SUMS"}:
        raise ValueError("unexpected release file set")
    if any(path.is_symlink() or not path.is_file() for path in files.values()):
        raise ValueError("release files must be regular files")

    artifacts = {}
    for name in names:
        data = files[name].read_bytes()
        artifacts[name] = {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
    manifest = {"package": "Groundskeeper", "version": version, "source_commit": revision, "artifacts": artifacts}
    if json.loads(files["manifest.json"].read_bytes()) != manifest:
        raise ValueError("manifest disagrees with the expected commit, version or archive bytes")

    sums = "".join(f"{info['sha256']}  {name}\n" for name, info in artifacts.items()).encode()
    if files["SHA256SUMS"].read_bytes() != sums:
        raise ValueError("SHA256SUMS disagrees with the downloaded archives")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rev", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        verify_release(args.directory, args.rev, args.tag)
    except (OSError, ValueError) as exc:
        print(f"Release verification failed: {exc}", file=sys.stderr)
        return 1
    print(f"Verified five release files for {args.tag} at {args.rev}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
