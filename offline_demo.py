"""Run the actual normalizer and deterministic checker on synthetic inputs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from normalize import normalize_rules
from checks_ios import evaluate_all_rules, build_html_report

RULES = {
    "document_name": "Synthetic demonstration – not a CIS benchmark",
    "rules": [
        {"rule_id": "DEMO-1", "title": "Enable SSH version 2",
         "requirement_text": "SSH version 2 is required.",
         "scope_hint": "global", "check_type": "required",
         "required_patterns": ["ip ssh version 2"], "vendor_scope": ["Cisco IOS"]},
        {"rule_id": "DEMO-2", "title": "Disable CDP globally",
         "requirement_text": "Disable CDP using no cdp run.",
         "scope_hint": "global", "check_type": "required",
         "required_patterns": ["no cdp run"], "vendor_scope": ["Cisco IOS"]},
        {"rule_id": "DEMO-3", "title": "Review external process",
         "requirement_text": "A human reviewer must determine whether approval processes are followed.",
         "scope_hint": "global", "check_type": "manual_review",
         "needs_human_review": True, "vendor_scope": ["Cisco IOS"]},
    ],
}
SAMPLE_CONFIG = "hostname demo\nip ssh version 2\ncdp run\n"


def run_demo(config_text=SAMPLE_CONFIG):
    normalized = normalize_rules(RULES)
    return evaluate_all_rules(normalized, config_text)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=Path("runs/offline-demo"))
    args = ap.parse_args()
    report = run_demo()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (args.output / "report.html").write_text(build_html_report(report, config_name="synthetic-demo"), encoding="utf-8")
    for result in report["results"]:
        print(f'{result["status"]}: {result["title"]}')
    print(f"Reports written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
