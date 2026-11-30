"""Run the standard suite or require the native cleanup tests for this platform."""

import argparse
from pathlib import Path
import sys
import unittest


TESTS = Path(__file__).resolve().parents[1] / "tests"
PROCESS_VISIBILITY = "test_cleanup.ProbeTests.test_real_quiet_open_cwd_recent_and_independent_positive_control"
NATIVE_TESTS = {
    "darwin": (
        PROCESS_VISIBILITY,
        "test_cleanup.CleanupTests.test_filesystem_case_and_unicode_aliases_protect_by_identity",
        "test_cleanup.CleanupTests.test_native_darwin_acl_presence_preserves_candidates_and_descendants",
        "test_cleanup.CleanupTests.test_native_parent_delete_only_acl_allows_children_but_other_masks_refuse",
        "test_cleanup.CleanupTests.test_native_restricted_descendant_symlink_flags_preserve_sibling_bytes",
        "test_cleanup.CleanupTests.test_symlink_acl_open_cannot_block_on_concurrent_fifo_replacement",
        "test_cleanup.CleanupTests.test_unrelated_home_entry_disappearance_after_removal_rescans_once",
    ),
    "linux": (
        PROCESS_VISIBILITY,
        "test_cleanup.ProbeTests.test_native_linux_ext4_boundaries_and_flags",
    ),
}


class CheckResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.passed = set()

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.add(test.id())


def run_tests(suite, *, required=(), stream=None):
    stream = sys.stderr if stream is None else stream
    result = unittest.TextTestRunner(verbosity=2, stream=stream, resultclass=CheckResult).run(suite)
    print(f"Passed: {len(result.passed)}, skipped: {len(result.skipped)}", file=stream)
    if not result.testsRun:
        print("No tests ran", file=stream)
    missing = sorted(set(required) - result.passed)
    for test_id in missing:
        print(f"Required native test did not pass: {test_id}", file=stream)
    return int(not (result.testsRun and result.wasSuccessful() and not missing))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", action="store_true", help="require actual passes from the platform's native tests")
    args = parser.parse_args()
    loader = unittest.TestLoader()
    if args.native:
        required = NATIVE_TESTS.get(sys.platform)
        if not required:
            parser.error(f"native cleanup qualification is unavailable on {sys.platform}")
        sys.path.insert(0, str(TESTS))
        return run_tests(loader.loadTestsFromNames(required), required=required)
    return run_tests(loader.discover(str(TESTS)))


if __name__ == "__main__":
    raise SystemExit(main())
