# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 박진영 (zln02)
"""Tell the user, in very plain Korean, which model fits this job, how much it uses, and why.

Usage:
    python3 coach.py --task game [--ai claude|codex|antigravity] [--plan free] [--model sonnet] [--failed 2]
    python3 coach.py --save-plan pro      # remember the plan (asked once; no account data is read)

It cannot see an account: the plan is what the user said. It never switches the model by itself.
Facts live in references/ai-plans.json (dated); this script only reads them.
"""
from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prefs  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding=None if _s.isatty() else "utf-8", errors="replace")

FACTS = Path(__file__).resolve().parent.parent / "references" / "ai-plans.json"
OS_NAMES = {"Windows": "윈도우", "Darwin": "맥", "Linux": "리눅스(또는 AI 회사의 컴퓨터)"}
AGENT_AI = {"claude-app": "claude", "claude-code": "claude", "codex": "codex", "antigravity": "antigravity"}
STALE_DAYS = 90


def load_facts() -> dict:
    """Read the dated plan/model table."""
    return json.loads(FACTS.read_text(encoding="utf-8"))


def os_name() -> str:
    """The computer's name in everyday Korean."""
    return OS_NAMES.get(platform.system(), platform.system() or "확인 못 했어요")


def find_model(ai: dict, said: str) -> str:
    """Match what the user or host said (「Sonnet 5.6」, `gpt-6-luna`) to a model key, or ''."""
    low = (said or "").lower()
    return next((key for key in ai["models"] if key in low), "")


def pick(ai: dict, plan: dict | None, need: int) -> tuple[str, bool]:
    """Smallest model that is enough. Second value is False when this plan has none that strong."""
    keys = plan["models"] if plan else list(ai["models"])
    ranked = sorted(keys, key=lambda k: ai["models"][k][1])
    enough = [k for k in ranked if ai["models"][k][1] >= need]
    return (enough[0], True) if enough else (ranked[-1], False)


def battery(level: int) -> str:
    return "■" * level + "□" * (5 - level)


def advise(task: str, ai_key: str = "", plan_key: str = "", model: str = "", failed: int = 0,
           today: date | None = None) -> list[str]:
    """Short lines to show the user. Every suggestion carries its reason."""
    facts = load_facts()
    job = facts["tasks"][task]
    lines = [f"🧭 {job['name']} 만들기 · 내 컴퓨터: {os_name()}",
             f"· 사용량: {battery(job['battery'])} (5칸 중 {job['battery']}칸, 다른 자료와 견준 어림이에요)"]
    ai = facts["ai"].get(ai_key)
    if not ai:
        lines.append("· 어떤 AI를 쓰는지 알려 주시면 알맞은 모델을 골라 드려요. 모델마다 잘하는 일과 사용량이 달라서예요.")
        return lines
    plan = ai["plans"].get(plan_key)
    now = find_model(ai, model)
    level = ai["models"][now][1] if now else 0
    need = job["need"]
    if failed >= 2 and level:
        need = max(need, level + 1)
    best, enough = pick(ai, plan, need)
    label = ai["models"][best][0]
    if failed >= 2 and not enough:
        lines.append("· 두 번 고쳐도 그대로예요. 지금 요금제에서 고를 더 힘센 모델이 없어서, 일을 작게 나눠 볼게요. 작게 나누면 실수가 줄어요.")
    elif failed >= 2:
        lines.append(f"· 두 번 고쳐도 그대로라 {label}로 바꾸는 게 좋아요. 더 힘센 모델이 어려운 곳을 더 오래 생각하기 때문이에요. 대신 사용량이 더 들어요.")
        lines.append(f"· 바꾸는 법: {ai['switch']}")
    elif now and level >= need:
        name = ai["models"][now][0]
        lines.append(f"· 지금 쓰는 {name}로 충분해요. {job['why']}")
        if level > need:
            lines.append(f"· {label}로 바꾸면 사용량을 아낄 수 있어요. 이 일은 더 작은 모델로도 되기 때문이에요.")
    elif enough:
        lines.append(f"· {label}를 권해요. {job['why']}")
        if now != best:
            lines.append(f"· 바꾸는 법: {ai['switch']}")
    else:
        lines.append(f"· 지금 요금제에서는 {label}로 만들어요. 힘이 작은 모델이라 틀을 쓰고 한 번에 하나씩 할게요. 그러면 실수가 줄어요.")
    if not plan:
        lines.append("· 요금제를 알려 주시면 더 정확해요. 저는 계정을 볼 수 없어서 여쭤봐요. (" + " / ".join(p["name"] for p in ai["plans"].values()) + ")")
    if ((today or date.today()) - date.fromisoformat(facts["checked"])).days > STALE_DAYS:
        lines.append(f"· 이 모델 표는 {facts['checked']}에 확인했어요. 오래돼서 공식 안내를 한 번 더 보는 게 좋아요.")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    facts = load_facts()
    ap.add_argument("--task", choices=sorted(facts["tasks"]))
    ap.add_argument("--ai", default="", choices=["", *facts["ai"]])
    ap.add_argument("--plan", default="")
    ap.add_argument("--model", default="", help="model name as shown on screen")
    ap.add_argument("--failed", type=int, default=0, help="how many fixes of the same spot did not work")
    ap.add_argument("--save-plan", default="")
    a = ap.parse_args()
    if a.save_plan:
        known = {k for ai in facts["ai"].values() for k in ai["plans"]}
        if a.save_plan not in known:
            print("모르는 요금제예요: " + ", ".join(sorted(known)))
            return 2
        prefs.save({**prefs.load(), "plan": a.save_plan})
        print("요금제를 기억했어요. 다음에는 묻지 않을게요.")
        return 0
    if not a.task:
        ap.error("--task is needed")
    ai_key = a.ai
    if not ai_key:
        import doctor
        ai_key = AGENT_AI.get(doctor.guess_agent(), "")
    plan = a.plan or prefs.load().get("plan", "")
    print("\n".join(advise(a.task, ai_key, plan, a.model, a.failed)))
    ai = facts["ai"].get(ai_key)
    now = find_model(ai, a.model) if ai else ""
    if (now and ai["models"][now][1] == 1) or plan == "free":  # for the agent, not for the teacher
        print("[AI only] small model or free plan: follow references/small-model.md and read nothing else")
    return 0


if __name__ == "__main__":
    sys.exit(main())
