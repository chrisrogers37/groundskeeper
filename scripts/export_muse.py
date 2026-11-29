#!/usr/bin/env python3
"""Export one pinned clean source revision to a fresh local Muse directory."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

SKILLS = {
    'groundskeeper-accounts': ('groundskeeper_accounts', 'Groundskeeper Accounts'),
    'groundskeeper-sessions': ('groundskeeper_sessions', 'Groundskeeper Sessions'),
    'groundskeeper-connections': ('groundskeeper_connections', 'Groundskeeper Connections'),
    'groundskeeper-hosts': ('groundskeeper_hosts', 'Groundskeeper Hosts'),
}


DESCRIPTOR_FUNCTIONS = {os.open, os.mkdir}
DESCRIPTOR_FLAGS = ('O_DIRECTORY', 'O_NOFOLLOW', 'O_NONBLOCK')


class ExportError(Exception):
    pass


def git(root: Path, *arguments: str) -> bytes:
    environment = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    try:
        result = subprocess.run(
            ['git', '--no-optional-locks', '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=/dev/null', '-C', str(root), *arguments],
            capture_output=True, env=environment, timeout=30, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ExportError('local Git read unavailable or timed out') from exc
    if result.returncode or result.stderr:
        raise ExportError('local Git read failed or returned a warning')
    return result.stdout


def require_clean_revision(root: Path, revision: str):
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ExportError('revision must be a full lowercase 40-character commit')
    if Path(git(root, 'rev-parse', '--show-toplevel').decode().strip()).resolve() != root:
        raise ExportError('source root must be the checkout root')
    if git(root, 'rev-parse', '--verify', 'HEAD').decode().strip() != revision:
        raise ExportError('revision must equal current HEAD')
    if git(root, 'status', '--porcelain=v1', '--untracked-files=all', '--ignore-submodules=none'):
        raise ExportError('source must be clean, including staged, unstaged and untracked files')


def portable_path(path: str):
    parts = path.split('/')
    if (not path or path.startswith('/') or '\\' in path or ':' in path
            or any(ord(char) < 32 or ord(char) == 127 for char in path)
            or any(part in ('', '.', '..') or part.endswith((' ', '.')) for part in parts)):
        raise ExportError('nonportable or escaping distributable path')


def validate_source(root: Path):
    # Use this exporter's bundled, read-only validator, never executable code
    # from the selected source checkout.
    specification = importlib.util.spec_from_file_location('_groundskeeper_pack_validator', Path(__file__).with_name('validate_pack.py'))
    validator = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(validator)
    if SKILLS.keys() != validator.PROCEDURES.keys():
        raise ExportError('exporter and validator canonical skill IDs disagree')
    errors = validator.validate(root)
    if errors:
        raise ExportError('canonical packaging validation failed: ' + '; '.join(errors))
    return validator.LEGACY_ID


def committed_skills(root: Path, revision: str) -> dict[str, bytes]:
    files = {}
    entries = git(root, 'ls-tree', '-r', '-z', '--full-tree', revision).split(b'\x00')
    for entry in entries:
        if not entry:
            continue
        try:
            metadata, raw_path = entry.split(b'\t', 1)
            mode, kind, object_id = metadata.decode('ascii').split()
            path = raw_path.decode('utf-8')
        except (ValueError, UnicodeError) as exc:
            raise ExportError('unrecognized committed tree entry') from exc
        if mode not in ('100644', '100755') or kind != 'blob':
            raise ExportError('source contains a symlink, submodule or unsupported tree mode')
        portable_path(path)
        if not path.startswith('skills/'):
            continue
        parts = path.split('/')
        if len(parts) < 3 or parts[1] not in SKILLS:
            raise ExportError('unexpected canonical skill root')
        if not re.fullmatch(r'[0-9a-f]{40}', object_id):
            raise ExportError('unrecognized committed blob identity')
        files[path] = git(root, 'cat-file', 'blob', object_id)
    if any('skills/' + skill + '/SKILL.md' not in files for skill in SKILLS):
        raise ExportError('all four committed canonical skills are required')
    return files


def entry_body(data: bytes, domain: str) -> tuple[str, bytes]:
    match = re.match(rb'\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)', data, re.DOTALL)
    if not match:
        raise ExportError('missing leading skill frontmatter')
    fields = {}
    for line in match[1].decode('utf-8').splitlines():
        field = re.fullmatch(r'(name|description): (.+)', line)
        if not field or field[1] in fields:
            raise ExportError('frontmatter requires only single-line name and description')
        value = field[2].strip()
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except ValueError as exc:
                raise ExportError('invalid quoted frontmatter scalar') from exc
        elif value.startswith("'"):
            if not value.endswith("'") or len(value) < 2:
                raise ExportError('invalid quoted frontmatter scalar')
            value = value[1:-1].replace("''", "'")
        if not isinstance(value, str):
            raise ExportError('frontmatter scalar must be text')
        fields[field[1]] = value
    if (set(fields) != {'name', 'description'} or fields['name'] != domain
            or not fields['description'].startswith('Use when')
            or sum(map(len, fields.values())) > 1024):
        raise ExportError('invalid canonical skill frontmatter')
    body = data[match.end():]
    for sibling, (mapped, _) in SKILLS.items():
        if sibling != domain:
            body = re.sub(rb'(?<!`)`' + sibling.encode() + rb'`(?!`)', b'`' + mapped.encode() + b'`', body)
    return fields['description'], body


def validate_output(files: dict[str, bytes], legacy_id: re.Pattern):
    aliases = {}
    normalized_files = {unicodedata.normalize('NFC', path).casefold() for path in files}
    inverse = {mapped: source for source, (mapped, _) in SKILLS.items()}
    for path, data in files.items():
        portable_path(path)
        parts = path.split('/')
        for length in range(1, len(parts) + 1):
            prefix = '/'.join(parts[:length])
            alias = unicodedata.normalize('NFC', prefix).casefold()
            if alias in aliases and aliases[alias] != prefix:
                raise ExportError('case or Unicode output path collision')
            if length < len(parts) and alias in normalized_files:
                raise ExportError('output file and directory paths collide')
            aliases[alias] = prefix
        owner = path.split('/')[0]
        if owner not in inverse:
            raise ExportError('output escaped its mapped skill')
        try:
            text = data.decode('utf-8')
        except UnicodeError:
            continue  # Supporting binary bytes are opaque and unchanged.
        if legacy_id.search(text):
            raise ExportError('stale identity in exported body or supporting text')
        for sibling in SKILLS:
            if sibling != inverse[owner] and re.search(r'(?<![\w-])' + re.escape(sibling) + r'(?![\w-])', text):
                raise ExportError('unmapped sibling ID in exported body or supporting text')
        if not path.endswith('.md'):
            continue
        links = re.findall(r'\[[^\]]*\]\(([^)]+)\)', text)
        links += re.findall(r'^\s*\[[^\]]+\]:\s*(\S+)', text, re.MULTILINE)
        for raw in links:
            target = raw[1:raw.index('>')] if raw.startswith('<') and '>' in raw else raw.split()[0]
            parsed = urlsplit(target)
            if parsed.scheme in ('http', 'https', 'mailto'):
                continue
            decoded = unquote(parsed.path)
            if parsed.scheme or parsed.netloc or decoded.startswith(('/', '\\')) or '\\' in decoded:
                raise ExportError('escaping exported reference')
            if not decoded:
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), decoded))
            if resolved.split('/')[0] != owner:
                raise ExportError('escaping exported reference')
            if resolved not in files and not any(name.startswith(resolved + '/') for name in files):
                raise ExportError('missing exported reference')


def output_mapping(source: dict[str, bytes], legacy_id: re.Pattern) -> dict[str, bytes]:
    output = {}
    for domain, (mapped, title) in SKILLS.items():
        prefix = 'skills/' + domain + '/'
        description, body = entry_body(source[prefix + 'SKILL.md'], domain)
        output[mapped + '/SKILL.md'] = body
        metadata = {'name': mapped, 'title': title, 'description': description,
                    'category': 'Learning and customization', 'include_in_prompt': False}
        output[mapped + '/skill.yaml'] = ''.join(key + ': ' + json.dumps(value, ensure_ascii=False) + '\n' for key, value in metadata.items()).encode('utf-8')
        for path, data in source.items():
            if path.startswith(prefix) and path != prefix + 'SKILL.md':
                destination = mapped + '/' + path[len(prefix):]
                if destination in output:
                    raise ExportError('supporting file collides with generated skill metadata')
                output[destination] = data
    validate_output(output, legacy_id)
    return dict(sorted(output.items()))


def parent_descriptor(root_fd: int, relative: str, create: bool) -> tuple[int, str]:
    parts = PurePosixPath(relative).parts
    fd = os.dup(root_fd)
    try:
        for part in parts[:-1]:
            if create:
                try:
                    os.mkdir(part, mode=0o700, dir_fd=fd)
                except FileExistsError:
                    pass
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        return fd, parts[-1]
    except BaseException:
        os.close(fd)
        raise


def export_muse(source_root: Path, output: Path, revision: str) -> dict:
    created = False
    parent_fd = root_fd = None
    try:
        if (os.name != 'posix' or not DESCRIPTOR_FUNCTIONS <= os.supports_dir_fd
                or not all(hasattr(os, flag) for flag in DESCRIPTOR_FLAGS)):
            raise ExportError('unsupported runtime: POSIX descriptor-relative file operations are required')
        if source_root.is_symlink():
            raise ExportError('source root may not be a symlink')
        source_root = source_root.resolve(strict=True)
        require_clean_revision(source_root, revision)
        legacy_id = validate_source(source_root)
        files = output_mapping(committed_skills(source_root, revision), legacy_id)
        if os.path.lexists(output):
            raise ExportError('output already exists; it will not be changed')
        output = output.parent.resolve(strict=True) / output.name
        if output.is_relative_to(source_root):
            raise ExportError('output must be outside the source checkout')
        require_clean_revision(source_root, revision)
        parent_fd = os.open(output.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        os.mkdir(output.name, mode=0o700, dir_fd=parent_fd)
        created = True
        root_fd = os.open(output.name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)
        for relative, data in files.items():
            fd, name = parent_descriptor(root_fd, relative, create=True)
            try:
                file_fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
                with os.fdopen(file_fd, 'wb') as stream:
                    stream.write(data)
            finally:
                os.close(fd)
        hashes = {}
        for relative, expected in files.items():
            fd, name = parent_descriptor(root_fd, relative, create=False)
            try:
                file_fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=fd)
                with os.fdopen(file_fd, 'rb') as stream:
                    if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                        raise ExportError('written output changed object type')
                    actual = stream.read(len(expected) + 1)
                if actual != expected:
                    raise ExportError('written output readback mismatch')
                hashes[relative] = hashlib.sha256(actual).hexdigest()
            finally:
                os.close(fd)
        return {'source_revision': revision, 'files': hashes}
    except (OSError, UnicodeError, ValueError, ExportError) as exc:
        state = 'partial local export; output was retained, do not retry into it' if created else 'export refused before output creation'
        raise ExportError(state + ': ' + str(exc)) from exc
    finally:
        if root_fd is not None:
            os.close(root_fd)
        if parent_fd is not None:
            os.close(parent_fd)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--revision', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(export_muse(args.source_root, args.output, args.revision), sort_keys=True))
        return 0
    except (ExportError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
