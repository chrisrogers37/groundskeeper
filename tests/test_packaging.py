"""Read-only validator contracts exercised on disposable synthetic packs."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_pack.py"
PIN = "22f0b463e7a5e579904dd6211a520321035526f7"
MANIFESTS = (
    ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
)
CATALOGS = (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")
DOMAINS = {
    "mini-accounts": ["A1", "A2", "A3", "A4"],
    "mini-sessions": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"],
    "mini-connections": ["C1", "C2", "C3"],
    "mini-host": ["H1", "H2", "H3"],
}
SURFACES = (
    "Claude Code CLI", "Claude Desktop Code", "Codex CLI / Codex app",
    "Cursor", "Grok Bot", "Muse personal app", "Muse Code",
)
SUPPORT_COLUMNS = (
    "Surface/version", "Package revision/source", "Installed", "Discovered by name",
    "Discovered by ordinary wording", "Invoked", "Supporting files resolved",
    "Mini access", "Harmless operation result", "Guarded cleanup apply",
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
        manifest = {"name": "mini-ops", "version": "0.1.0", "description": "Synthetic pack",
                    "author": {"name": "Mini Ops contributors"}, "license": "MIT"}
        if path != MANIFESTS[0]:
            manifest["skills"] = "./skills/"
        if path == MANIFESTS[1]:
            manifest["hooks"] = {}
        write_json(root / path, manifest)
    for path in CATALOGS:
        entry = {"name": "mini-ops", "version": "0.1.0", "source": "./"}
        catalog = {"name": "mini-ops-dev", "plugins": [entry]}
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
        self.temporary = tempfile.TemporaryDirectory(prefix="mini-ops-pack-test-")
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

    def test_missing_skill_is_incomplete(self):
        (self.root / "skills/mini-host/SKILL.md").unlink()
        self.rejected("SKILL.md")

    def test_extra_skill_is_rejected(self):
        write(self.root / "skills/extra/SKILL.md", "---\nname: extra\ndescription: Use when testing.\n---\n")
        self.rejected("exactly four")

    def test_duplicate_skill_id(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text().replace("name: mini-host", "name: mini-accounts"))
        self.rejected("duplicate skill ID")

    def test_duplicate_procedure_id(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text() + "| S1 | Duplicate synthetic row. |\n")
        self.rejected("duplicate procedure ID")

    def test_missing_procedure_id(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text().replace("| H3 | Synthetic row. |\n", ""))
        self.rejected("missing procedure ID")

    def test_missing_reference(self):
        (self.root / "skills/mini-host/references/example.md").unlink()
        self.rejected("missing reference")

    def test_reference_cannot_escape_owning_skill(self):
        for destination in ("../../mini-accounts/SKILL.md", "../../../README.md", "/tmp/example.md", "file:///tmp/example.md"):
            with self.subTest(destination=destination):
                write(self.root / "skills/mini-host/references/example.md", f"[Bad]({destination})\n")
                self.rejected("escaping reference")

    def test_supporting_reference_cannot_name_sibling(self):
        write(self.root / "skills/mini-host/references/example.md", "See `mini-sessions`.\n")
        self.rejected("sibling skill")

    def test_entry_sibling_reference_requires_exact_backticks(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text() + "See mini-sessions.\n")
        self.rejected("sibling skill")

    def test_double_backticks_are_not_a_sibling_token(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text() + "See ``mini-sessions``.\n")
        self.rejected("sibling skill")

    def test_exact_sibling_token_is_allowed_in_entry_body(self):
        path = self.root / "skills/mini-host/SKILL.md"
        write(path, path.read_text() + "See `mini-sessions`, checkpoint procedure.\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_internal_external_and_dangling_symlinks_rejected(self):
        outside = Path(self.temporary.name) / "outside.txt"
        outside.write_text("outside sentinel")
        for name, target in (("internal", "example.md"), ("external", str(outside)), ("dangling", "absent")):
            with self.subTest(name=name):
                link = self.root / "skills/mini-host/references" / name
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
        nested = self.root / "skills/mini-host/references/.git"
        nested.mkdir()
        (nested / "link").symlink_to("../example.md")
        self.rejected("symlink")

    def test_inconsistent_manifest_and_catalog_versions(self):
        for path in (*MANIFESTS, *CATALOGS):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                self.change_json(path, lambda m: (m["plugins"][0] if "plugins" in m else m).update(version="0.2.0"))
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
        write_json(self.root / ".muse-plugin/plugin.json", {"name": "mini-ops"})
        self.rejected("manifest scope")

    def test_invalid_frontmatter_is_rejected(self):
        path = self.root / "skills/mini-host/SKILL.md"
        original = path.read_text()
        for text in (original.replace("Use when testing a synthetic fixture.", "Workflow summary"),
                     original.replace("description: Use when testing a synthetic fixture.", "description: |\n  Use when testing."),
                     original.replace("name: mini-host\n", "")):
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


if __name__ == "__main__":
    unittest.main()
