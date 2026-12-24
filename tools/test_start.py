# SPDX-License-Identifier: Apache-2.0
"""scripts/start.py: works out the place, installs only where it lasts, always ends with words for the teacher.   py tools/test_start.py"""
import json, os, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import start  # noqa: E402


class Start(unittest.TestCase):
    def test_place(self):
        no = lambda p: False
        self.assertEqual(start.place({"CLAUDECODE": "1"}, no), "claude-code")
        self.assertEqual(start.place({"CODEX_SANDBOX": "x"}, no), "codex")
        self.assertEqual(start.place({}, no), "chat")
        self.assertEqual(start.place({"CLAUDECODE": "1"}, lambda p: p == "/mnt/user-data"), "chat")  # Claude chat's own box

    def run_in(self, home, *args):
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), PYTHONUTF8="1")
        return subprocess.run([sys.executable, str(ROOT / "scripts" / "start.py"), *args], capture_output=True, text=True, encoding="utf-8", env=env)

    def test_installs_for_codex_twice(self):
        with tempfile.TemporaryDirectory() as t:
            for _ in range(2):  # safe to run again
                r = self.run_in(t, "--place", "codex")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertTrue((Path(t) / ".agents" / "skills" / "teacher-studio" / "SKILL.md").is_file())
            self.assertIn("준비됐어요", r.stdout)

    def test_chat_installs_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            r = self.run_in(t, "--place", "chat")
            self.assertEqual(r.returncode, 0)
            self.assertEqual(list(Path(t).iterdir()), [])
            self.assertIn("새 대화를 열면 같은 문장을", r.stdout)

    def test_bag_unpacks_to_the_same_skills(self):
        with tempfile.TemporaryDirectory() as t:
            with zipfile.ZipFile(ROOT / "dist" / "teacher-studio-bag.zip") as z:
                z.extractall(t)
            r = subprocess.run([sys.executable, str(Path(t) / "scripts" / "start.py"), "--place", "chat"], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            names = lambda base: {f.relative_to(base).as_posix() for f in (base / "skills").rglob("*") if f.is_file() and "__pycache__" not in f.parts}
            self.assertEqual(names(ROOT) - names(Path(t)), set())

    def test_bag_never_writes_outside(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "a").write_text("x")
            (Path(t) / "copies.json").write_text(json.dumps({"../evil": "a"}))
            self.assertRaises(ValueError, start.unpack_copies, Path(t))


if __name__ == "__main__":
    unittest.main()
