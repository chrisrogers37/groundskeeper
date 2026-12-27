"""Classify one sanitized observation set. No host access or launch decision."""
from datetime import datetime
import json
import sys


# Exact positive evidence, known absence, next step if unavailable.
CHECKS = {
    "checkout_read": ("receipt:read-ok", "native:absent", "Confirm the selected checkout and revision."),
    "checkout_write": ("policy:write-authorized", "native:absent", "Confirm the exact writable destination."),
    "git_metadata": ("policy:write-authorized", "native:absent", "Check both worktree and shared Git metadata scopes."),
    "network": ("policy:route-authorized", None, "Verify authorization for the exact network route."),
    "github_read": ("receipt:connector-read", "native:absent", "Check the permitted repository and read operation."),
    "artifacts": ("policy:write-authorized", "native:absent", "Verify the selected clauDNA artifact location."),
    "lock": ("native:lock-available", None, "Check the existing lock owner without acquiring or clearing it."),
    "recall": ("native:recall-available", "native:no-vault", "Use supplied project context or leave recall unavailable."),
    "toolchain": ("inventory:compatible", "native:absent", "Identify an existing compatible runtime."),
    "dependencies": ("inventory:compatible", "native:absent", "Check installed dependencies against the pinned requirements."),
    "cache": ("inventory:cache-hit", "receipt:cache-miss", "Locate an existing compatible offline cache or defer setup."),
    "local_test": ("policy:run-authorized", None, "Verify execution policy for the required test command."),
    "listener": ("policy:bind-authorized", None, "Check the exact local bind policy without starting a listener."),
    "browser": ("policy:launch-authorized", "native:absent", "Check the selected browser and native launch policy."),
    "approval_ui": ("ui:visible-now", None, "Owner checks this session's native UI for the exact action."),
    "disk": (None, None, "Defer disk-intensive work until the selected volume has enough space."),
    "memory": (None, None, "Defer memory-intensive work until headroom is verified."),
}


def classify(name, fact):
    positive, missing, action = CHECKS[name]
    if name in ("disk", "memory"):
        if fact == "receipt:denied":
            return "permission-required", fact, "Owner checks resource read access. Headroom is unknown."
        if (isinstance(fact, list) and len(fact) == 2
                and all(type(n) is int and n >= 0 for n in fact) and fact[1] > 0):
            available, required = fact
            evidence = f"resources:{available} MiB available, {required} MiB required"
            if available >= required:
                return "ready", evidence, ""
            return "missing", evidence, action
        return "unknown", "incomplete resource evidence", "Verify available MiB and the task minimum."
    if isinstance(fact, str):
        if fact == positive:
            return "ready", fact, "Visibility only. No grant." if name == "approval_ui" else ""
        if fact == missing:
            return "missing", fact, action
        if (fact == "receipt:denied" or (name == "network" and fact == "policy:restricted")
                or (name in ("git_metadata", "checkout_write", "artifacts") and fact == "policy:read-only")):
            return "permission-required", fact, "Hold. Owner checks this operation's native policy. " + action
        if fact in ("receipt:address-in-use", "history:stale", "native:unexposed", "native:busy", "policy:on-request",
                    "policy:workspace-write", "receipt:dns-error"):
            return "unknown", fact, action
    return "unknown", "unverified", action


def report(snapshot):
    if not isinstance(snapshot, dict):
        raise ValueError
    at = snapshot.get("as_of")
    required = snapshot.get("required")
    observed = snapshot.get("observed")
    if (not isinstance(at, str) or not isinstance(required, list) or not required
            or not all(isinstance(k, str) and k in CHECKS for k in required)
            or len(set(required)) != len(required)
            or not isinstance(observed, dict) or not observed.keys() <= set(required)):
        raise ValueError
    if not at.endswith("Z") or datetime.fromisoformat(at).isoformat() != at[:-1] + "+00:00":
        raise ValueError
    rows = {}
    for name in CHECKS:
        if name in required:
            status, evidence, action = classify(name, observed.get(name))
            source, _, evidence = evidence.rpartition(":")
            source = source or "no current proof"
        else:
            status, source, evidence, action = "not applicable", "task", "outside task", ""
        rows[name] = {"status": status, "evidence": evidence, "source": source, "action": action}
    if (rows["network"]["status"] in ("permission-required", "unknown")
            and rows["github_read"]["status"] == "ready"):
        rows["network"]["action"] += " Use the authorized connector only for the verified GitHub read."
    return {"as_of": at, "checks": rows}


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError
    return fields


if __name__ == "__main__":
    try:
        print(json.dumps(report(json.load(sys.stdin, object_pairs_hook=unique_fields)), indent=2))
    except (ValueError, RecursionError):
        sys.exit("Invalid readiness snapshot. Check the UTC time, required names and observed map.")
