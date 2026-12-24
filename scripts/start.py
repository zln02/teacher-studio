#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""One command that gets Teacher Studio ready wherever the AI is running. The AI runs it; the teacher only pastes one sentence.

    python3 scripts/start.py            # work out the place, install if it lasts, check, say what to read next
    python3 scripts/start.py --dry-run  # the same report, nothing is installed

Places:
  codex / claude-code  a real computer: the skills are copied to the user's skills folder and stay there
  chat                 a chat app's own temporary computer (Claude chat, ChatGPT): nothing to install, use this folder now
No network, no account data, nothing outside the user's own skills folder. Output: lines marked [AI] are for the agent;
the last block is what to tell the teacher.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
OS_KO = {"Windows": "윈도우", "Darwin": "맥", "Linux": "리눅스"}


def place(env=None, exists=os.path.exists) -> str:
    """codex | claude-code | chat. The chat apps run on Linux in a throw-away box, so installing there helps nobody."""
    env = os.environ if env is None else env
    if exists("/mnt/user-data") or exists("/mnt/data"):  # Claude chat / ChatGPT file sandbox
        return "chat"
    if env.get("CLAUDECODE") or env.get("CLAUDE_CODE_ENTRYPOINT"):
        return "claude-code"
    if any(k.startswith("CODEX_") for k in env) or exists(str(Path.home() / ".codex")):
        return "codex"
    if exists(str(Path.home() / ".claude")):
        return "claude-code"
    return "chat"


def unpack_copies(root: Path = ROOT) -> int:
    """The one-file bag stores repeated files once. Put the copies back; does nothing in a cloned repository."""
    listing = root / "copies.json"
    if not listing.is_file():
        return 0
    base, n = root.resolve(), 0
    for name, first in json.loads(listing.read_text(encoding="utf-8")).items():
        src, dst = (root / first).resolve(), (root / name).resolve()
        if base not in src.parents or base not in dst.parents:  # never write outside this folder
            raise ValueError("bad path in copies.json: %s" % name)
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--place", choices=("codex", "claude-code", "chat"), help="only if the guess is wrong")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if sys.version_info < (3, 9):
        print("[AI] Python 3.9 or newer is needed; this is %s. Help the teacher install it (python.org), then run this again." % platform.python_version())
        return 2
    unpack_copies()
    where = a.place or place()
    skills = ROOT / "skills"
    if where != "chat" and not a.dry_run:
        try:
            import setup  # scripts/setup.py: stages, verifies, then swaps; safe to run again
            skills = setup.install(where)
        except Exception as exc:  # a locked folder, a school-managed PC: still usable from here
            print("[AI] Could not copy to the skills folder (%s). Use this folder instead; it works the same in this chat." % str(exc)[:160])
            skills, where = ROOT / "skills", "chat"
    n = len([p for p in Path(skills).glob("teacher-*") if (p / "SKILL.md").is_file()])
    if n < 8:
        print("[AI] Only %d of 8 skill folders were found in %s. Get the whole repository again." % (n, skills))
        return 1
    print("[AI] ready: place=%s os=%s python=%s skills=%d" % (where, platform.system(), platform.python_version(), n))
    print("[AI] Read this next and follow it for every request in this chat: %s" % (Path(skills) / "teacher-studio" / "SKILL.md"))
    print("[AI] Every 「scripts/studio.py」 in those files means: %s" % (Path(skills) / "teacher-studio" / "scripts" / "studio.py"))
    print("[AI] Small or free model (Haiku, Luna, ...): follow %s" % (Path(skills) / "teacher-studio" / "references" / "small-model.md"))
    if where == "chat":
        print("[AI] This place is temporary: a new chat needs the same sentence again. Give results as downloadable files.")
    print("[AI] The first message already asks for something -> make it now, skip the block below.")
    print()
    print("준비됐어요! 🎉")
    if where == "chat":
        print("설치할 것이 없어요. 이 대화에서 바로 만들 수 있어요. 새 대화를 열면 같은 문장을 한 번 더 붙여 넣어 주세요.")
    else:
        print("%s에 도구 8개를 넣었어요. 다음부터는 이 과정 없이 바로 말씀하시면 돼요." % OS_KO.get(platform.system(), "컴퓨터"))
    print("무엇을 만들까요? 예를 들면 이렇게 말해 주세요.")
    print("· 중2 과학 빛과 파동 퀴즈쇼 만들어 줘\n· 5분 타이머 만들어 줘\n· 초6 광합성 수업 슬라이드 만들어 줘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
