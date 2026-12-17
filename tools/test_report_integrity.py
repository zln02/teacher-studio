# SPDX-License-Identifier: Apache-2.0
"""Run with python3.12 tools/test_report_integrity.py. Uses only synthetic data and the standard library."""

from __future__ import annotations

import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "skills" / "teacher-data"
CSV = DATA / "assets" / "sample-data" / "survey-synthetic.csv"
PLAN = DATA / "assets" / "spec-examples" / "survey-plan.json"
EXAMPLE = ROOT / "examples" / "design-review" / "data-survey"

CHART_CHECK = "그래프의 모둠·자료 이름·숫자·단위가 집계와 일치"
HEADLINE_ERROR = "결론이나 요약이 집계에서 만든 문장과 달라요"


def run_script(name, *args):
    # Use the same interpreter for each CLI, without installed packages or a browser.
    return subprocess.run(
        [sys.executable, "-I", "-S", "-B", "-X", "utf8", str(DATA / "scripts" / name), *map(str, args)],
        capture_output=True, encoding="utf-8", timeout=30,
        env={**os.environ, "TEACHER_STUDIO_NO_BROWSER": "1"},
    )


class ReportIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.folder = Path(tmp.name)
        cls.agg = cls.folder / "aggregates.json"
        cls.page = cls.folder / "report.html"
        for command in (
            ("analyze.py", "--data", CSV, "--plan", PLAN, "--out", cls.agg),
            ("report.py", "--agg", cls.agg, "--out", cls.page, "--no-fonts"),
        ):
            proc = run_script(*command)
            if proc.returncode:
                raise RuntimeError(proc.stdout + proc.stderr)
        cls.html = cls.page.read_text(encoding="utf-8")

    def check_page(self, page, aggregates, expected_failure=None):
        proc = run_script("check_report.py", page, "--agg", aggregates, "--source", CSV, "--no-play")
        output = proc.stdout + proc.stderr
        self.assertEqual(proc.returncode, 1 if expected_failure else 0, output)
        failures = [line for line in proc.stdout.splitlines() if line.startswith("FAIL ")]
        self.assertEqual(failures, ["FAIL " + expected_failure] if expected_failure else [], output)
        self.assertIn("결과: " + ("FAIL" if expected_failure else "PASS"), proc.stdout, output)
        # 4.2 is a valid mean for 수업. A global check for known numbers alone would miss either swap.
        self.assertIn("PASS 글 속 숫자가 모두 집계에 있음", proc.stdout, output)
        if expected_failure != CHART_CHECK:
            self.assertIn("PASS " + CHART_CHECK, proc.stdout, output)

    def test_mean_from_source(self):
        with CSV.open(encoding="utf-8-sig", newline="") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len(rows), 84)
        safety = sum(int(row["안전"]) for row in rows)
        self.assertEqual(safety, 364)
        agg = json.loads(self.agg.read_text(encoding="utf-8"))
        survey = next(r for r in agg["results"] if r["id"] == "q")
        values = dict(zip(survey["labels"], survey["series"][0]["values"], strict=True))
        self.assertEqual(values["안전"], round(safety / len(rows), 2))
        self.assertEqual(values["수업"], 4.2)

    def test_generated_report_passes(self):
        self.check_page(self.page, self.agg)

    def test_wrong_chart_value_fails(self):
        match = re.search(r'<script id="ts-data" type="application/json">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(match)
        data = json.loads(match[1])
        chart = next(c for c in data["charts"] if "안전" in c["labels"])
        values = chart["series"][0]["values"]
        index = chart["labels"].index("안전")
        self.assertEqual(values[index], 4.33)
        values[index] = 4.2
        payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        page = self.folder / "wrong-chart.html"
        page.write_text(self.html[:match.start(1)] + payload + self.html[match.end(1):], encoding="utf-8")
        self.check_page(page, self.agg, CHART_CHECK)

    def test_wrong_headline_value_fails(self):
        text = '<p class="headline">안전은 평균 4.3점'
        self.assertEqual(self.html.count(text), 1)
        changed = self.html.replace(text, text.replace("4.3", "4.2"), 1)
        page = self.folder / "wrong-headline.html"
        page.write_text(changed, encoding="utf-8")
        self.check_page(page, self.agg, HEADLINE_ERROR)

    def test_published_example_passes(self):
        self.check_page(EXAMPLE / "report.html", EXAMPLE / "aggregates.json")


if __name__ == "__main__":
    unittest.main(verbosity=2)
