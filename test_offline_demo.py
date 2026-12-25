import unittest
from offline_demo import run_demo
from checks_ios import build_html_report


class DemoTests(unittest.TestCase):
    def test_mixed_results(self):
        report = run_demo()
        self.assertEqual((report["pass_count"], report["fail_count"], report["needs_human_review_count"]), (1, 1, 1))

    def test_remediation_does_not_resolve_manual_review(self):
        report = run_demo("hostname demo\nip ssh version 2\nno cdp run\n")
        self.assertEqual((report["pass_count"], report["fail_count"], report["needs_human_review_count"]), (2, 0, 1))

    def test_html_report_escapes_name(self):
        html = build_html_report(run_demo(), config_name="<script>alert(1)</script>")
        self.assertNotIn("<script>alert(1)</script>", html)


if __name__ == "__main__":
    unittest.main()
