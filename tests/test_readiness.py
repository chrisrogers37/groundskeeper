"""Synthetic snapshots only. Never exercise a native permission or service."""
import copy
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import Mock, patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/groundskeeper-sessions/scripts/readiness.py"
report = runpy.run_path(str(SCRIPT))["report"]
AT = "2026-12-25T18:00:00Z"
FIRST = "00000000-0000-4000-8000-000000000001"
SECOND = "00000000-0000-4000-8000-000000000002"
THIRD = "00000000-0000-4000-8000-000000000003"


def snapshot(**facts):
    return {"as_of": AT, "required": list(facts), "observed": facts}


def session(**facts):
    return {"required": list(facts), "observed": facts}


class ReadinessTests(unittest.TestCase):
    def test_workspace_write_has_no_implicit_git_or_network_grant(self):
        data = snapshot(checkout_read="receipt:read-ok", checkout_write="policy:workspace-write",
                        git_metadata="policy:read-only", network="policy:restricted",
                        github_read="receipt:connector-read", approval_ui="policy:on-request")
        checks = report(data)["checks"]
        self.assertEqual(checks["checkout_read"]["status"], "ready")
        self.assertEqual(checks["checkout_write"]["status"], "unknown")
        for key in ("git_metadata", "network"):
            self.assertEqual(checks[key]["status"], "permission-required")
        self.assertEqual(checks["github_read"]["status"], "ready")
        self.assertIn("connector", checks["network"]["action"])
        self.assertEqual(checks["git_metadata"]["source"], "policy")
        del data["observed"]["github_read"]
        self.assertNotIn("connector", report(data)["checks"]["network"]["action"])
        self.assertEqual(checks["approval_ui"]["status"], "unknown")
        data["observed"]["git_metadata"] = "policy:write-authorized"
        self.assertEqual(report(data)["checks"]["git_metadata"]["status"], "ready")

    def test_missing_is_not_denied(self):
        data = snapshot(recall="native:no-vault", dependencies="native:absent", cache="receipt:cache-miss",
                        listener="receipt:denied", browser="receipt:denied", lock="native:busy",
                        disk=[5600, 6144], memory=[4096, 4096])
        checks = report(data)["checks"]
        for key in ("recall", "dependencies", "cache", "disk"):
            self.assertEqual(checks[key]["status"], "missing")
        for key in ("listener", "browser"):
            self.assertEqual(checks[key]["status"], "permission-required")
        self.assertEqual(checks["memory"]["status"], "ready")
        self.assertEqual(checks["lock"]["status"], "unknown")
        self.assertEqual(checks["artifacts"]["status"], "not applicable")
        self.assertEqual(checks["disk"]["evidence"], "5600 MiB available, 6144 MiB required")
        self.assertNotIn("connector", checks["network"]["action"])

    def test_no_positive_inference_from_stale_or_missing_evidence(self):
        for signal in ("history:stale", "unread", "approved", "native:unexposed", None):
            data = snapshot(approval_ui=signal, disk=[True, 1], network="receipt:dns-error")
            data["required"].append("git_metadata")
            rows = report(data)["checks"]
            for key in data["required"]:
                self.assertEqual(rows[key]["status"], "unknown")
        rows = report(snapshot(approval_ui="ui:visible-now", browser="receipt:denied"))["checks"]
        self.assertEqual(rows["approval_ui"]["status"], "ready")
        self.assertEqual(rows["browser"]["status"], "permission-required")

    def test_private_snapshot_is_unchanged_and_raw_errors_never_echo(self):
        data = snapshot(git_metadata="policy:write-authorized", network="private diagnostic",
                        cache={"raw": "private diagnostic"}, approval_ui="history:stale")
        batch = {"as_of": AT, "sessions": {FIRST: session(**data["observed"])}}
        before = copy.deepcopy(data)
        original = copy.deepcopy(batch)
        with (patch("builtins.open", side_effect=AssertionError),
              patch("io.open", side_effect=AssertionError),
              patch("os.environ", Mock(spec=[])), patch("os.getenv", side_effect=AssertionError),
              patch("socket.socket", side_effect=AssertionError),
              patch("subprocess.Popen", side_effect=AssertionError)):
            result = report(data)
            grouped = report(batch)
        self.assertEqual(original, batch)
        self.assertNotIn("private diagnostic", json.dumps(grouped))
        self.assertEqual(before, data)
        self.assertEqual(result["as_of"], AT)
        self.assertNotIn("private diagnostic", json.dumps(result))
        self.assertEqual(result["checks"]["cache"]["status"], "unknown")

    def test_invalid_request_never_silently_drops_a_requirement(self):
        for change in ({"required": ["typo"]}, {"required": []}, {"as_of": "yesterday"}):
            with self.assertRaises(ValueError):
                report(snapshot(cache="receipt:cache-miss") | change)

    def test_test_execution_is_independent_of_tools_and_listener(self):
        data = snapshot(toolchain="inventory:compatible", local_test="receipt:denied",
                        listener="receipt:address-in-use", browser="policy:launch-authorized")
        rows = report(data)["checks"]
        self.assertEqual(rows["toolchain"]["status"], "ready")
        self.assertEqual(rows["local_test"]["status"], "permission-required")
        self.assertEqual(rows["browser"]["status"], "ready")
        self.assertEqual(rows["listener"]["status"], "unknown")
        data["observed"]["local_test"] = "policy:run-authorized"
        self.assertEqual(report(data)["checks"]["local_test"]["status"], "ready")

    def test_receipt_denies_read_without_claiming_resource_shortage(self):
        rows = report(snapshot(memory="receipt:denied", disk=[8192, 6144]))["checks"]
        self.assertEqual(rows["memory"]["status"], "permission-required")
        self.assertIn("read", rows["memory"]["action"])
        self.assertEqual(rows["disk"]["status"], "ready")

    def test_duplicate_or_conflicting_requirements_fail_closed(self):
        for data in (snapshot(cache="receipt:cache-miss") | {"required": ["cache", "cache"]},
                     snapshot(network="policy:restricted") | {"required": ["checkout_read"]}):
            with self.assertRaises(ValueError):
                report(data)

    def test_group_shared_holds_without_lending_another_sessions_access(self):
        batch = {"as_of": AT, "sessions": {
            FIRST: session(git_metadata="policy:read-only", network="policy:restricted"),
            SECOND: session(git_metadata="policy:read-only", network="receipt:dns-error"),
            THIRD: session(git_metadata="policy:write-authorized"),
        }}
        result = report(batch)
        self.assertEqual(result["checks_clear"], [THIRD])
        self.assertEqual([(r["check"], r["status"], r["sessions"]) for r in result["holds"]], [
            ("git_metadata", "permission-required", [FIRST, SECOND]),
            ("network", "permission-required", [FIRST]),
            ("network", "unknown", [SECOND]),
        ])
        self.assertIn("shared Git", result["holds"][0]["action"])

    def test_card_visibility_never_clears_a_session(self):
        result = report({"as_of": AT, "sessions": {
            FIRST: session(approval_ui="ui:visible-now", checkout_read="receipt:read-ok"),
            SECOND: session(approval_ui="history:stale"),
            THIRD: session(approval_ui="ui:visible-now", listener="receipt:denied"),
        }})
        self.assertEqual(result["checks_clear"], [])
        self.assertEqual(result["visible_cards"], [FIRST, THIRD])
        self.assertEqual([(r["status"], r["sessions"]) for r in result["holds"]],
                         [("unknown", [SECOND]), ("permission-required", [THIRD])])

    def test_connector_advice_stays_with_its_own_session(self):
        result = report({"as_of": AT, "sessions": {
            FIRST: session(network="policy:restricted", github_read="receipt:connector-read"),
            SECOND: session(network="policy:restricted"),
        }})
        first, second = result["holds"]
        self.assertEqual(first["sessions"], [FIRST])
        self.assertIn("connector", first["action"])
        self.assertEqual(second["sessions"], [SECOND])
        self.assertNotIn("connector", second["action"])

    def test_batch_rejects_ambiguous_or_unredacted_targets(self):
        entry = session(cache="receipt:cache-miss")
        for sessions in ({}, {"private title": entry}, {FIRST: snapshot(cache="inventory:cache-hit")},
                         {FIRST: entry, SECOND: session(typo="native:absent")}):
            with self.assertRaises(ValueError):
                report({"as_of": AT, "sessions": sessions})
        with self.assertRaises(ValueError):
            report(snapshot(cache="inventory:cache-hit") | {"sessions": {FIRST: entry}})
