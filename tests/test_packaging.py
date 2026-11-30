"""Read-only validator contracts exercised on disposable synthetic packs."""

import json
import hashlib
import importlib.util
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zipfile


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_pack.py"
EXPORTER = ROOT / "scripts" / "export_muse.py"
PIN = "22f0b463e7a5e579904dd6211a520321035526f7"
MANIFESTS = (
    ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
)
CATALOGS = (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")
DOMAINS = {
    "groundskeeper-accounts": ["A1", "A2", "A3", "A4"],
    "groundskeeper-sessions": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"],
    "groundskeeper-connections": ["C1", "C2", "C3"],
    "groundskeeper-hosts": ["H1", "H2", "H3"],
}
SURFACES = (
    "Claude Code CLI", "Claude Desktop Code", "Codex CLI", "Codex app",
    "Cursor", "Grok Bot", "Muse personal app", "Muse Code",
)
SUPPORT_COLUMNS = (
    "Surface/version", "Controller/runtime OS", "Package revision/source", "Installed", "Discovered by name",
    "Discovered by ordinary wording", "Invoked", "Supporting files resolved",
    "Target access", "Harmless operation result", "Guarded cleanup apply",
    "Observation time", "Limitation", "Earlier evidence", "Evidence receipt",
)
MIT = '''MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path, value):
    write(path, json.dumps(value, indent=2) + "\n")


def support_table(claim=None):
    rows = ["| " + " | ".join(SUPPORT_COLUMNS) + " |",
            "| " + " | ".join(["---"] * len(SUPPORT_COLUMNS)) + " |"]
    for surface in SURFACES:
        cells = [surface] + ["unverified"] * (len(SUPPORT_COLUMNS) - 1)
        if claim and surface == "Cursor":
            for key, value in claim.items():
                cells[SUPPORT_COLUMNS.index(key)] = value
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows) + "\n"


def make_pack(root):
    """Independent minimal fixture; no production guidance is copied or authored."""
    for path in MANIFESTS:
        manifest = {"name": "groundskeeper", "version": "0.2.0", "description": "Synthetic pack",
                    "author": {"name": "Groundskeeper contributors"}, "license": "MIT"}
        if path != MANIFESTS[0]:
            manifest["skills"] = "./skills/"
        if path == MANIFESTS[1]:
            manifest["hooks"] = {}
        write_json(root / path, manifest)
    for path in CATALOGS:
        entry = {"name": "groundskeeper", "version": "0.2.0", "source": "./"}
        catalog = {"name": "groundskeeper-dev", "plugins": [entry]}
        if path == CATALOGS[1]:
            entry.update(source={"source": "url", "url": "./"},
                         policy={"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                         category="Developer Tools")
        write_json(root / path, catalog)
    for domain, ids in DOMAINS.items():
        body = (f"---\nname: {domain}\ndescription: Use when testing a synthetic fixture.\n---\n\n"
                "[Fixture reference](references/example.md)\n\n| ID | Fixture |\n| --- | --- |\n")
        body += "".join(f"| {pid} | Synthetic row. |\n" for pid in ids)
        write(root / "skills" / domain / "SKILL.md", body)
        write(root / "skills" / domain / "references" / "example.md", "Synthetic reference.\n")
    write(root / "LICENSE", MIT)
    write(root / "UPSTREAM.md", "https://github.com/obra/superpowers\n7.0.2\n" + PIN + "\n"
          + "\n".join((*MANIFESTS, *CATALOGS, "LICENSE")) + "\n")
    write(root / "README.md", "[Install](docs/install.md) [Support](docs/support.md)\n")
    write(root / "docs/install.md", "Synthetic installation fixture.\n")
    write(root / "docs/support.md", support_table())


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="groundskeeper-pack-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "pack"
        make_pack(self.root)

    def validate(self):
        self.assertTrue(VALIDATOR.is_file(), "packaging validator is not implemented")
        return subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)],
                              text=True, capture_output=True, check=False)

    def rejected(self, message):
        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stdout + result.stderr)

    def change_json(self, path, change):
        value = json.loads((self.root / path).read_text())
        change(value)
        write_json(self.root / path, value)

    def test_valid_pack_is_read_only(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_missing_declared_skills_path(self):
        self.change_json(MANIFESTS[1], lambda m: m.update(skills="./missing/"))
        self.rejected("skills path")

    def test_orphan_legacy_reference_directory_is_rejected(self):
        write(self.root / "skills/mini-host/references/orphan.md", "Orphaned supporting file.\n")
        self.rejected("unexpected skill directory")

    def test_file_directly_under_canonical_skills_tree_is_rejected(self):
        write(self.root / "skills/notes.md", "Unowned supporting file.\n")
        self.rejected("unexpected skill file: skills/notes.md")

    def test_legacy_skill_token_is_rejected_even_in_backticks(self):
        entry = self.root / "skills" / next(iter(DOMAINS)) / "SKILL.md"
        write(entry, entry.read_text() + "See `mini-sessions` for a checkpoint.\n")
        self.rejected("stale identity")

    def test_legacy_identity_is_rejected_in_descriptive_metadata(self):
        for path in (*MANIFESTS, *CATALOGS):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                self.change_json(path, lambda m: m.update(description="Load mini-ops@mini-ops-dev."))
                self.rejected(f"stale identity mini-ops: {path}")
                write(self.root / path, original)

        self.change_json(MANIFESTS[1], lambda m: m.update(
            interface={"shortDescription": "Custom skill\nmini_host"}))
        self.rejected(f"stale identity mini_host: {MANIFESTS[1]}")

    def test_legacy_identity_is_rejected_after_historical_sections(self):
        sections = {
            "docs/install.md": "Historical migration from Mini Ops",
            "docs/support.md": "Historical operations",
        }
        for relative, heading in sections.items():
            with self.subTest(path=relative):
                path = self.root / relative
                original = path.read_text()
                history = original + f"\n## {heading}\n\n### Former package\n\nUse `mini-ops@mini-ops-dev`.\n"
                write(path, history)
                result = self.validate()
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                write(path, history + "\n## Current package\n\nUse `mini-ops@mini-ops-dev`.\n")
                self.rejected(f"stale identity mini-ops: {relative}")
                write(path, original)

    def test_missing_skill_is_incomplete(self):
        (self.root / "skills/groundskeeper-hosts/SKILL.md").unlink()
        self.rejected("SKILL.md")

    def test_extra_skill_is_rejected(self):
        write(self.root / "skills/extra/SKILL.md", "---\nname: extra\ndescription: Use when testing.\n---\n")
        self.rejected("exactly four")

    def test_duplicate_skill_id(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text().replace("name: groundskeeper-hosts", "name: groundskeeper-accounts"))
        self.rejected("duplicate skill ID")

    def test_duplicate_procedure_id(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text() + "| S1 | Duplicate synthetic row. |\n")
        self.rejected("duplicate procedure ID")

    def test_missing_procedure_id(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text().replace("| H3 | Synthetic row. |\n", ""))
        self.rejected("missing procedure ID")

    def test_missing_reference(self):
        (self.root / "skills/groundskeeper-hosts/references/example.md").unlink()
        self.rejected("missing reference")

    def test_reference_cannot_escape_owning_skill(self):
        for destination in ("../../groundskeeper-accounts/SKILL.md", "../../../README.md", "/tmp/example.md", "file:///tmp/example.md"):
            with self.subTest(destination=destination):
                write(self.root / "skills/groundskeeper-hosts/references/example.md", f"[Bad]({destination})\n")
                self.rejected("escaping reference")

    def test_supporting_reference_cannot_name_sibling(self):
        write(self.root / "skills/groundskeeper-hosts/references/example.md", "See `groundskeeper-sessions`.\n")
        self.rejected("sibling skill")

    def test_entry_sibling_reference_requires_exact_backticks(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text() + "See groundskeeper-sessions.\n")
        self.rejected("sibling skill")

    def test_double_backticks_are_not_a_sibling_token(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text() + "See ``groundskeeper-sessions``.\n")
        self.rejected("sibling skill")

    def test_exact_sibling_token_is_allowed_in_entry_body(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(path, path.read_text() + "See `groundskeeper-sessions`, checkpoint procedure.\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_internal_external_and_dangling_symlinks_rejected(self):
        outside = Path(self.temporary.name) / "outside.txt"
        outside.write_text("outside sentinel")
        for name, target in (("internal", "example.md"), ("external", str(outside)), ("dangling", "absent")):
            with self.subTest(name=name):
                link = self.root / "skills/groundskeeper-hosts/references" / name
                link.symlink_to(target)
                self.rejected("symlink")
                link.unlink()
        self.assertEqual(outside.read_text(), "outside sentinel")

    def test_symlink_outside_skills_rejected(self):
        (self.root / "docs/extra.md").symlink_to("install.md")
        self.rejected("symlink")

    def test_directory_symlink_rejected(self):
        (self.root / "docs/linked").symlink_to(self.root / "skills", target_is_directory=True)
        self.rejected("symlink")

    def test_nested_git_name_does_not_hide_distributable_symlink(self):
        nested = self.root / "skills/groundskeeper-hosts/references/.git"
        nested.mkdir()
        (nested / "link").symlink_to("../example.md")
        self.rejected("symlink")

    def test_inconsistent_manifest_and_catalog_versions(self):
        for path in (*MANIFESTS, *CATALOGS):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                self.change_json(path, lambda m: (m["plugins"][0] if "plugins" in m else m).update(version="0.3.0"))
                self.rejected("version")
                write(self.root / path, original)

    def test_catalog_identity_and_source_consistency(self):
        for change in (lambda m: m.update(name="other-dev"),
                       lambda m: m["plugins"][0].update(name="other"),
                       lambda m: m["plugins"][0].update(source="../outside")):
            original = (self.root / CATALOGS[0]).read_text()
            self.change_json(CATALOGS[0], change)
            self.rejected("catalog")
            write(self.root / CATALOGS[0], original)

    def test_duplicate_catalog_id(self):
        self.change_json(CATALOGS[1], lambda m: m["plugins"].append(dict(m["plugins"][0])))
        self.rejected("duplicate")

    def test_inherited_hooks_rejected(self):
        for path, value in ((MANIFESTS[0], {"SessionStart": []}),
                            (MANIFESTS[1], {"SessionStart": []}),
                            (MANIFESTS[2], "./hooks/hooks-cursor.json")):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                self.change_json(path, lambda m: m.update(hooks=value))
                self.rejected("hooks")
                write(self.root / path, original)

    def test_codex_requires_explicit_empty_hooks(self):
        self.change_json(MANIFESTS[1], lambda m: m.pop("hooks"))
        self.rejected("hooks")

    def test_inherited_hook_directory_rejected(self):
        write(self.root / "hooks/session-start", "synthetic inert hook")
        self.rejected("hooks")

    def test_empty_hook_directory_rejected(self):
        (self.root / "hooks").mkdir()
        self.rejected("hooks")

    def test_manifest_scope_rejects_mcp_and_muse_code(self):
        self.change_json(MANIFESTS[0], lambda m: m.update(mcpServers={}))
        self.rejected("manifest scope")
        self.change_json(MANIFESTS[0], lambda m: m.pop("mcpServers"))
        write_json(self.root / ".muse-plugin/plugin.json", {"name": "groundskeeper"})
        self.rejected("manifest scope")

    def test_invalid_frontmatter_is_rejected(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        original = path.read_text()
        for text in (original.replace("Use when testing a synthetic fixture.", "Workflow summary"),
                     original.replace("description: Use when testing a synthetic fixture.", "description: |\n  Use when testing."),
                     original.replace("name: groundskeeper-hosts\n", "")):
            write(path, text)
            self.rejected("frontmatter")

    def test_missing_or_changed_upstream_pin(self):
        path = self.root / "UPSTREAM.md"
        write(path, path.read_text().replace(PIN, "0000000000000000000000000000000000000000"))
        self.rejected("upstream pin")

    def test_missing_attribution_or_license_text(self):
        for text in (MIT.replace("Copyright (c) 2025 Jesse Vincent\n", ""), "MIT License\n"):
            write(self.root / "LICENSE", text)
            self.rejected("MIT attribution")

    def test_adapted_file_list_is_required(self):
        path = self.root / "UPSTREAM.md"
        write(path, path.read_text().replace(CATALOGS[1], ""))
        self.rejected("adapted-file")

    def test_acceptance_claim_requires_named_revision_and_evidence(self):
        write(self.root / "docs/support.md", support_table({"Invoked": "passed"}))
        self.rejected("unsupported host claim")

    def test_observed_row_with_revision_receipt_and_time_is_allowed(self):
        write(self.root / "docs/support.md", support_table({"Invoked": "passed",
              "Package revision/source": "commit " + "a" * 40,
              "Evidence receipt": "synthetic-receipt-001", "Observation time": "2026-01-01T00:00:00Z"}))
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_generic_support_prose_is_not_linted(self):
        path = self.root / "docs/support.md"
        write(path, path.read_text() + "\nA parsed manifest is not proof the host is supported.\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_support_requires_separate_personal_muse_row(self):
        path = self.root / "docs/support.md"
        write(path, "\n".join(line for line in path.read_text().splitlines() if not line.startswith("| Muse personal app |")))
        self.rejected("support row")

    def test_malformed_json_fails_cleanly(self):
        write(self.root / MANIFESTS[0], "{")
        self.rejected("JSON")


class MuseExportTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="groundskeeper-export-test-")
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name).resolve()
        self.root = self.base / "source"
        make_pack(self.root)
        write(self.root / "skills/groundskeeper-hosts/scripts/cleanup.py", "# Inert synthetic helper fixture.\nprint('fixture')\n")
        asset = self.root / "skills/groundskeeper-hosts/references/opaque.bin"
        asset.write_bytes(b"\x00\xff\x80opaque\r\n")
        write(self.root / "skills/groundskeeper-hosts/references/unicode.txt", "Fixture caf\u00e9 \u2014 unchanged.\n")
        self.git("-c", "init.templateDir=", "init", "-q")
        self.revision = self.commit()
        self.output = self.base / "export"
        self.sentinel = self.base / "sentinel"
        self.sentinel.write_bytes(b"outside unchanged\x00\xff")
        self.sentinel.chmod(0o640)
        self.addCleanup(self.check_sentinel)

    def check_sentinel(self):
        self.assertEqual(self.sentinel.read_bytes(), b"outside unchanged\x00\xff")
        self.assertEqual(stat.S_IMODE(self.sentinel.stat().st_mode), 0o640)

    def git(self, *args):
        environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        command = ["git", "--no-optional-locks", "-c", "core.hooksPath=/dev/null", "-c", "core.fsmonitor=false", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "-C", str(self.root), *args]
        return subprocess.run(command, capture_output=True, check=True, env=environment).stdout

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Synthetic fixture")
        return self.git("rev-parse", "HEAD").decode().strip()

    def run_export(self, output=None, revision=None, source=None):
        return subprocess.run([sys.executable, str(EXPORTER), "--source-root", str(source or self.root), "--revision", revision or self.revision, "--output", str(output or self.output)], text=True, capture_output=True, check=False)

    def rejected(self, **kwargs):
        output = kwargs.get("output", self.output)
        result = self.run_export(**kwargs)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse(os.path.lexists(output), result.stdout + result.stderr)

    def read_tree(self, path):
        return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}

    def test_two_exports_are_identical_supporting_bytes_match_and_source_stays_clean(self):
        before = self.git("status", "--porcelain=v1", "--untracked-files=all")
        first = self.run_export()
        self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
        other = self.base / "other-export"
        second = self.run_export(output=other)
        self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
        self.assertEqual(first.stdout, second.stdout)
        files = self.read_tree(self.output)
        self.assertEqual(files, self.read_tree(other))
        self.assertEqual({path.split('/')[0] for path in files}, {"groundskeeper_accounts", "groundskeeper_sessions", "groundskeeper_connections", "groundskeeper_hosts"})
        for domain in DOMAINS:
            for source in (self.root / "skills" / domain).rglob("*"):
                if source.is_file() and source.name != "SKILL.md":
                    relative = source.relative_to(self.root / "skills" / domain).as_posix()
                    self.assertEqual(files[domain.replace('-', '_') + '/' + relative], source.read_bytes())
        receipt = json.loads(first.stdout)
        self.assertEqual(receipt, {"source_revision": self.revision, "files": {path: hashlib.sha256(data).hexdigest() for path, data in sorted(files.items())}})
        self.assertEqual(self.git("status", "--porcelain=v1", "--untracked-files=all"), before)

    def test_only_leading_frontmatter_and_exact_other_sibling_tokens_change(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"
        original_body = path.read_bytes().split(b"---\n", 2)[2]
        body = b"\r\n\r\n" + original_body.replace(b"\n", b"\r\n") + b"\r\nOwn `groundskeeper-hosts`; other `groundskeeper-sessions`; unrelated `hello`.\r\n---\r\nInterior text.\r\n"
        description = 'Use when testing "quotes": caf\u00e9 and colon: value.'
        path.write_bytes(("---\nname: groundskeeper-hosts\ndescription: " + json.dumps(description, ensure_ascii=False) + "\n---\n").encode() + body)
        self.revision = self.commit()
        result = self.run_export()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual((self.output / "groundskeeper_hosts/SKILL.md").read_bytes(), body.replace(b"`groundskeeper-sessions`", b"`groundskeeper_sessions`"))
        metadata = (self.output / "groundskeeper_hosts/skill.yaml").read_text().splitlines()
        self.assertEqual([line.split(":", 1)[0] for line in metadata], ["name", "title", "description", "category", "include_in_prompt"])
        values = {key: json.loads(value.strip()) for key, value in (line.split(":", 1) for line in metadata)}
        self.assertEqual(values, {"name": "groundskeeper_hosts", "title": "Groundskeeper Hosts", "description": description, "category": "Learning and customization", "include_in_prompt": False})

    def test_blob_replacement_cannot_change_pinned_export_bytes(self):
        relative = "skills/groundskeeper-hosts/references/unicode.txt"
        original = "Fixture caf\u00e9 \u2014 unchanged.\n".encode()
        replacement = self.base / "replacement.txt"
        replacement.write_bytes(b"Replacement content must not be exported.\n")
        original_id = self.git("rev-parse", self.revision + ":" + relative).decode().strip()
        replacement_id = self.git("hash-object", "-w", str(replacement)).decode().strip()
        self.git("replace", original_id, replacement_id)
        self.assertEqual(self.git("status", "--porcelain=v1", "--untracked-files=all"), b"")
        self.assertEqual(self.git("cat-file", "blob", original_id), replacement.read_bytes())

        result = self.run_export()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["source_revision"], self.revision)
        self.assertEqual((self.output / "groundskeeper_hosts/references/unicode.txt").read_bytes(), original)
        self.assertEqual(self.git("status", "--porcelain=v1", "--untracked-files=all"), b"")

    def test_simple_markdown_targets_validate_and_export_unchanged(self):
        reference = self.root / "skills/groundskeeper-hosts/references/example.md"
        for index, body in enumerate([
            "[Empty]() [Whitespace]( ) [Fragment](#section)\n",
            "[Angle]( <unicode.txt> )\n",
            '[Titled]( <unicode.txt> "Fixture title")\n',
            '[Reference][target]\n[target]: <unicode.txt> "Fixture title"\n',
        ]):
            with self.subTest(body=body):
                write(reference, body)
                self.revision = self.commit()
                validation = subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)],
                                            capture_output=True, text=True)
                self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
                output = self.base / f"links-{index}"
                result = self.run_export(output=output)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual((output / "groundskeeper_hosts/references/example.md").read_bytes(), body.encode())

    def test_whitespace_angle_links_retain_source_and_committed_output_boundaries(self):
        reference = self.root / "skills/groundskeeper-hosts/references/example.md"
        for target in ("../../../README.md", "%2Ftmp/elsewhere", "../missing.md"):
            with self.subTest(target=target):
                write(reference, f"[Invalid]( <{target}> )\n")
                self.revision = self.commit()
                self.rejected()
        write(self.root / ".gitignore", "skills/groundskeeper-hosts/references/ignored.md\n")
        write(reference, "[Ignored]( <ignored.md> )\n")
        self.revision = self.commit()
        write(reference.parent / "ignored.md", "Present only in the worktree.\n")
        validation = subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)],
                                    capture_output=True, text=True)
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        self.rejected()

    def test_existing_directory_file_and_dangling_output_link_are_never_changed(self):
        for kind in ["directory", "file", "link"]:
            with self.subTest(kind=kind):
                output = self.base / kind
                if kind == "directory":
                    output.mkdir(); (output / "keep").write_bytes(b"keep")
                elif kind == "file":
                    output.write_bytes(b"keep")
                else:
                    output.symlink_to(self.base / "absent")
                result = self.run_export(output=output)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                if kind == "directory": self.assertEqual(self.read_tree(output), {"keep": b"keep"})
                elif kind == "file": self.assertEqual(output.read_bytes(), b"keep")
                else: self.assertTrue(output.is_symlink())

    def test_dirty_unstaged_source_is_refused(self):
        write(self.root / "README.md", "dirty\n")
        self.rejected()

    def test_dirty_staged_source_is_refused(self):
        write(self.root / "README.md", "dirty\n")
        self.git("add", "README.md")
        self.rejected()

    def test_untracked_source_is_refused(self):
        write(self.root / "untracked", "not distributed")
        self.rejected()

    def test_malformed_and_non_head_revisions_are_refused(self):
        previous = self.revision
        write(self.root / "README.md", "[Install](docs/install.md)\nNew fixture commit.\n")
        self.revision = self.commit()
        for revision in [previous, "HEAD", "a" * 39, "g" * 40]:
            with self.subTest(revision=revision): self.rejected(revision=revision)

    def test_committed_internal_external_and_dangling_symlinks_are_refused(self):
        link = self.root / "skills/groundskeeper-hosts/references/link"
        for target in ["example.md", str(self.sentinel), "missing"]:
            with self.subTest(target=target):
                link.symlink_to(target)
                self.revision = self.commit()
                self.rejected()
                link.unlink(); self.revision = self.commit()

    def test_source_root_symlink_is_refused(self):
        alias = self.base / "source-alias"; alias.symlink_to(self.root, target_is_directory=True)
        self.rejected(source=alias)

    def test_missing_skill_and_invalid_frontmatter_are_refused_before_writes(self):
        path = self.root / "skills/groundskeeper-hosts/SKILL.md"; original = path.read_bytes()
        path.unlink(); self.revision = self.commit(); self.rejected()
        path.write_bytes(original.replace(b"name: groundskeeper-hosts\n", b""))
        self.revision = self.commit(); self.rejected()

    def test_invalid_references_and_unmapped_siblings_are_refused(self):
        path = self.root / "skills/groundskeeper-hosts/references/example.md"
        for body in ["[Missing](missing.md)\n", "[Escape](../../../sentinel)\n", "See `groundskeeper-sessions`.\n"]:
            write(path, body); self.revision = self.commit(); self.rejected()
        write(path, "Synthetic reference.\n")
        entry = self.root / "skills/groundskeeper-hosts/SKILL.md"
        write(entry, entry.read_text() + "See ``groundskeeper-sessions``.\n")
        self.revision = self.commit(); self.rejected()

    def test_nonportable_paths_and_generated_metadata_collision_are_refused(self):
        for relative in ["references/bad\\name", "skill.yaml", "skill.yaml/nested.txt"]:
            path = self.root / "skills/groundskeeper-hosts" / relative
            write(path, "fixture")
            self.revision = self.commit(); self.rejected()
            path.unlink(); self.revision = self.commit()

    def test_missing_output_parent_and_output_inside_source_are_refused(self):
        self.rejected(output=self.base / "missing-parent/output")
        self.assertFalse((self.base / "missing-parent").exists())
        self.rejected(output=self.root / "generated-export")

    def test_output_checkout_boundary_uses_directory_identity(self):
        alternate = self.root.with_name(self.root.name.upper())
        alternate.mkdir(exist_ok=True)
        parent = alternate / "docs"
        parent.mkdir(exist_ok=True)
        output = parent / "generated-export"
        if alternate.samefile(self.root):
            self.rejected(output=output)
        else:
            result = self.run_export(output=output)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(output.is_dir())
        self.assertFalse((self.root / "docs/generated-export").exists())

    def test_ignored_uncommitted_assets_are_not_exported(self):
        write(self.root / ".gitignore", "skills/groundskeeper-hosts/references/ignored.bin\n")
        self.revision = self.commit()
        (self.root / "skills/groundskeeper-hosts/references/ignored.bin").write_bytes(b"\xffprivate ignored fixture")
        result = self.run_export()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertFalse((self.output / "groundskeeper_hosts/references/ignored.bin").exists())

    def test_reference_to_ignored_uncommitted_file_is_refused_before_writes(self):
        write(self.root / ".gitignore", "skills/groundskeeper-hosts/references/ignored.md\n")
        write(self.root / "skills/groundskeeper-hosts/references/example.md", "[Ignored](ignored.md)\n")
        self.revision = self.commit()
        write(self.root / "skills/groundskeeper-hosts/references/ignored.md", "Not committed.\n")
        self.rejected()

    def test_unsupported_runtime_refuses_before_reading_source_or_creating_output(self):
        specification = importlib.util.spec_from_file_location("fixture_exporter", EXPORTER)
        exporter = importlib.util.module_from_spec(specification)
        specification.loader.exec_module(exporter)
        with mock.patch.object(exporter.os, "supports_dir_fd", set()):
            with self.assertRaisesRegex(exporter.ExportError, "before output creation:.*descriptor"):
                exporter.export_muse(self.base / "absent-source", self.output, self.revision)
        self.assertFalse(self.output.exists())

    def test_muse_metadata_preserves_public_names_and_titles(self):
        result = self.run_export()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for name, title in [
            ("groundskeeper_accounts", "Groundskeeper Accounts"),
            ("groundskeeper_sessions", "Groundskeeper Sessions"),
            ("groundskeeper_connections", "Groundskeeper Connections"),
            ("groundskeeper_hosts", "Groundskeeper Hosts"),
        ]:
            with self.subTest(name=name):
                metadata = (self.output / name / "skill.yaml").read_text().splitlines()
                values = {key: json.loads(value.strip()) for key, value in
                          (line.split(":", 1) for line in metadata)}
                self.assertEqual(values, {
                    "name": name, "title": title,
                    "description": "Use when testing a synthetic fixture.",
                    "category": "Learning and customization", "include_in_prompt": False,
                })

    def test_readback_mismatch_is_partial_failure_not_success(self):
        specification = importlib.util.spec_from_file_location("fixture_exporter", EXPORTER)
        exporter = importlib.util.module_from_spec(specification)
        specification.loader.exec_module(exporter)
        wrong = self.base / "wrong-readback"; wrong.write_bytes(b"not the written bytes")
        native_open = os.open
        def altered_read(path, flags, *args, **kwargs):
            if path == "SKILL.md" and flags & os.O_ACCMODE == os.O_RDONLY and kwargs.get("dir_fd") is not None:
                return native_open(wrong, os.O_RDONLY)
            return native_open(path, flags, *args, **kwargs)
        with mock.patch.object(exporter.os, "open", side_effect=altered_read):
            with self.assertRaises(exporter.ExportError):
                exporter.export_muse(self.root, self.output, self.revision)
        self.assertTrue(self.output.is_dir())
        self.assertTrue(self.read_tree(self.output))



class ActualSourcePackagingTests(unittest.TestCase):
    git = MuseExportTests.git
    commit = MuseExportTests.commit
    run_export = MuseExportTests.run_export
    read_tree = MuseExportTests.read_tree

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="groundskeeper-source-test-")
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name).resolve()
        self.root = ROOT
        paths = self.git("ls-files", "--cached", "-z").decode().split("\0")
        self.root = self.base / "source"
        for relative in filter(None, paths):
            original = ROOT / relative
            self.assertFalse(original.is_symlink(), relative)
            if original.is_file():
                copy = self.root / relative
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(original.read_bytes())
        self.git("-c", "init.templateDir=", "init", "-q")
        self.revision = self.commit()
        self.output = self.base / "export"

    def test_actual_source_validates_and_exports_deterministically(self):
        validation = subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)],
                                    capture_output=True, text=True)
        self.assertEqual(validation.returncode, 0, validation.stdout + validation.stderr)
        second = self.base / "second-export"
        first_result = self.run_export()
        second_result = self.run_export(output=second)
        self.assertEqual(first_result.returncode, 0, first_result.stderr)
        self.assertEqual(second_result.returncode, 0, second_result.stderr)
        self.assertEqual(first_result.stdout, second_result.stdout)
        self.assertEqual(self.read_tree(self.output), self.read_tree(second))
        self.assertEqual({path.name for path in self.output.iterdir()},
                         {"groundskeeper_accounts", "groundskeeper_sessions",
                          "groundskeeper_connections", "groundskeeper_hosts"})
        for owner in DOMAINS:
            canonical = self.git("show", f"{self.revision}:skills/{owner}/SKILL.md")
            output = (self.output / owner.replace("-", "_") / "SKILL.md").read_bytes()
            for sibling in DOMAINS.keys() - {owner}:
                token = f"`{sibling}`".encode()
                mapped = f"`{sibling.replace('-', '_')}`".encode()
                self.assertNotIn(token, output)
                self.assertEqual(canonical.count(token), output.count(mapped))
            self.assertNotRegex(output, rb"(?<![\w-])mini[-_](?:ops|accounts|sessions|connections|host)(?![\w-])")

    def test_existing_git_archive_allowlist_has_exact_committed_files_and_bytes(self):
        allowlist = [".cursor-plugin", "skills", "README.md", "LICENSE", "UPSTREAM.md", "docs/install.md", "docs/support.md"]
        design = "docs/designs/2026-11-28-remote-host-discovery.md"
        allowlist.append(design)
        original = (self.root / "README.md").read_bytes()
        replacement = self.base / "replacement.txt"
        replacement.write_bytes(b"Replacement content must not be archived.\n")
        original_id = self.git("--no-replace-objects", "rev-parse", self.revision + ":README.md").decode().strip()
        replacement_id = self.git("hash-object", "-w", str(replacement)).decode().strip()
        self.git("replace", original_id, replacement_id)
        self.assertEqual(self.git("status", "--porcelain=v1", "--untracked-files=all"), b"")
        self.assertEqual(self.git("show", self.revision + ":README.md"), replacement.read_bytes())

        archive = self.base / "groundskeeper.zip"
        extracted = self.base / "extracted"
        self.git("--no-replace-objects", "archive", "--format=zip", "--output=" + str(archive), self.revision, *allowlist)
        expected = self.git("--no-replace-objects", "ls-tree", "-r", "--name-only", self.revision, "--", *allowlist).decode().splitlines()
        with zipfile.ZipFile(archive) as package:
            files = [entry for entry in package.infolist() if not entry.is_dir()]
            self.assertEqual({entry.filename for entry in files}, set(expected))
            self.assertEqual(package.read("README.md"), original)
            for entry in files:
                self.assertFalse(entry.filename.startswith("/"))
                self.assertNotIn("..", Path(entry.filename).parts)
                self.assertFalse(stat.S_ISLNK(entry.external_attr >> 16))
                self.assertEqual(package.read(entry), self.git("--no-replace-objects", "show", self.revision + ":" + entry.filename))
            package.extractall(extracted)
        command = [sys.executable, str(VALIDATOR), "--archive-root", str(extracted)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        (extracted / design).unlink()
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing reference: support.md -> designs/", result.stdout)


if __name__ == "__main__":
    unittest.main()
