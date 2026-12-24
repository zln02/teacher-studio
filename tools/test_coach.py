# SPDX-License-Identifier: Apache-2.0
"""coach.py: right model for the job, honest limits, a reason in every suggestion."""
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "teacher-studio" / "scripts"))
import coach  # noqa: E402
import prefs  # noqa: E402

DAY = date(2026, 12, 24)


def say(*args, **kw) -> str:
    return "\n".join(coach.advise(*args, today=DAY, **kw))


class Coach(unittest.TestCase):
    def test_table_is_consistent(self):
        facts = coach.load_facts()
        date.fromisoformat(facts["checked"])
        for ai in facts["ai"].values():
            for plan in ai["plans"].values():
                self.assertTrue(set(plan["models"]) <= set(ai["models"]))
        for job in facts["tasks"].values():
            self.assertIn(job["battery"], range(1, 6))
            self.assertTrue(job["why"].endswith("때문이에요."))

    def test_enough_model_is_kept_and_smaller_one_offered(self):
        self.assertIn("지금 쓰는 Sonnet로 충분해요", say("game", "claude", "pro", "Sonnet 5.6"))
        self.assertIn("Haiku로 바꾸면 사용량을 아낄", say("tool", "claude", "pro", "claude-opus-5-6"))

    def test_free_plan_never_gets_a_paid_model(self):
        out = say("game", "codex", "free", "gpt-6-luna")
        self.assertIn("Luna로 만들어요", out)
        self.assertNotIn("Sol", out)

    def test_two_failures_move_up_or_split(self):
        self.assertIn("Opus로 바꾸는 게 좋아요", say("game", "claude", "pro", "sonnet", 2))
        self.assertIn("작게 나눠", say("game", "claude", "free", "sonnet", 2))

    def test_unknowns_are_asked_with_a_reason(self):
        self.assertIn("계정을 볼 수 없어서", say("game", "claude"))
        self.assertIn("어떤 AI를 쓰는지", say("game"))

    def test_old_table_says_so(self):
        self.assertIn("공식 안내를 한 번 더", "\n".join(coach.advise("game", "claude", "pro", today=date(2027, 6, 1))))

    def test_plan_is_remembered_without_faking_other_prefs(self):
        old = prefs.PATH
        with tempfile.TemporaryDirectory() as tmp:
            prefs.PATH = Path(tmp) / "prefs.json"
            try:
                prefs.save({"plan": "pro"})
                self.assertEqual(json.loads(prefs.PATH.read_text(encoding="utf-8")), {"plan": "pro"})
                self.assertIn("아직 없음", prefs.summary())
            finally:
                prefs.PATH = old


if __name__ == "__main__":
    unittest.main()
