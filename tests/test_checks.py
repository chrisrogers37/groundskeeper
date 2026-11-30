import importlib.util
import io
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/checks.py"
SPEC = importlib.util.spec_from_file_location("groundskeeper_checks", SCRIPT)
CHECKS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKS)


class CheckRunnerTests(unittest.TestCase):
    def check(self, method, *, native=True):
        class Fixture(unittest.TestCase):
            def test_fixture(self):
                method(self)

        test = Fixture("test_fixture")
        required = (test.id(),) if native else ()
        output = io.StringIO()
        status = CHECKS.run_tests(unittest.TestSuite([test]), required=required, stream=output)
        return status, output.getvalue()

    def test_native_gate_rejects_an_ordinary_skip(self):
        status, output = self.check(lambda test: test.skipTest("native fixture unavailable"))
        self.assertEqual(status, 1)
        self.assertIn("native fixture unavailable", output)
        self.assertIn("Required native test did not pass", output)

    def test_native_gate_rejects_a_skipped_subtest(self):
        def fixture(test):
            with test.subTest(scope="probe"):
                test.skipTest("native fixture unavailable")

        status, output = self.check(fixture)
        self.assertEqual(status, 1)
        self.assertIn("Required native test did not pass", output)

    def test_native_gate_rejects_missing_required_test(self):
        output = io.StringIO()
        suite = unittest.TestSuite([unittest.FunctionTestCase(lambda: None)])
        status = CHECKS.run_tests(suite, required=("test_cleanup.Case.test_missing",), stream=output)
        self.assertEqual(status, 1)
        self.assertIn("Required native test did not pass: test_cleanup.Case.test_missing", output.getvalue())

    def test_native_gate_accepts_a_passing_test(self):
        status, output = self.check(lambda test: test.assertTrue(True))
        self.assertEqual(status, 0)
        self.assertIn("Passed: 1, skipped: 0", output)

    def test_general_suite_reports_skips_and_accepts_expected_skip(self):
        status, output = self.check(lambda test: test.skipTest("other platform"), native=False)
        self.assertEqual(status, 0)
        self.assertIn("Passed: 0, skipped: 1", output)
        self.assertIn("other platform", output)

    def test_empty_discovery_is_failure(self):
        output = io.StringIO()
        self.assertEqual(CHECKS.run_tests(unittest.TestSuite(), stream=output), 1)
        self.assertIn("No tests ran", output.getvalue())
