#!/usr/bin/env python3
"""Python 30 天训练营 · 每日解锁器

用法（在项目根目录运行）：
    python daily.py status            看进度
    python daily.py roadmap           看 30 天路线图
    python daily.py publish           解锁下一天
    python daily.py publish --day 5   解锁/补做第 5 天
    python daily.py check             跑所有已解锁日期的测试
    python daily.py check --day 3     只跑第 3 天
    python daily.py done --day 3      测试通过后标记第 3 天完成
    python daily.py verify            维护者用：用参考答案验证题库（不需要你跑）

只依赖 Python 标准库，Python 3.9+ 均可。
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import unicodedata
import tempfile
import unicodedata
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
DAYS = ROOT / "days"
PLAN_FILE = ROOT / "plan.json"
STATE_FILE = ROOT / "progress.json"
TODAY_FILE = ROOT / "今日任务.md"

# 发给学员的文件（solution.py 留在 content/，不下发）
PUBLIC_FILES = ("README.md", "exercise.py", "test_exercise.py")

STARS = {1: "★☆☆☆☆", 2: "★★☆☆☆", 3: "★★★☆☆", 4: "★★★★☆", 5: "★★★★★"}


def _setup_console() -> None:
    """让中文在任何终端里都正常显示。

    Windows 的 cmd 默认是 GBK（代码页 936），而 VS Code / GitHub Actions 用 UTF-8。
    这里把 Windows 控制台切到 65001，并把输出流统一固定成 UTF-8。
    任何一步失败都不影响程序本身。
    """
    if os.name == "nt":
        try:
            import ctypes

            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
            ctypes.windll.kernel32.SetConsoleCP(65001)
        except Exception:
            pass
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


_setup_console()


# --------------------------------------------------------------------------
# 读写状态
# --------------------------------------------------------------------------
def now_iso() -> str:
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")


def load_plan() -> dict:
    if not PLAN_FILE.exists():
        raise SystemExit(f"找不到 {PLAN_FILE.name}，请确认在项目根目录运行。")
    return json.loads(PLAN_FILE.read_text(encoding="utf-8-sig"))  # 兼容记事本加的 BOM


def plan_days() -> list[dict]:
    return load_plan()["days"]


def total_days() -> int:
    return len(plan_days())


def day_meta(n: int) -> dict:
    for d in plan_days():
        if d["day"] == n:
            return d
    raise SystemExit(f"没有第 {n} 天（总天数 {total_days()}）。")


def load_state() -> dict:
    if not STATE_FILE.exists():
        return {"current_day": 0, "unlocked": [], "done": [], "updated_at": None}
    state = json.loads(STATE_FILE.read_text(encoding="utf-8-sig"))  # 兼容记事本加的 BOM
    state.setdefault("current_day", 0)
    state.setdefault("unlocked", [])
    state.setdefault("done", [])
    state.setdefault("updated_at", None)
    return state


def save_state(state: dict) -> None:
    state["updated_at"] = now_iso()
    state["unlocked"] = sorted(set(state["unlocked"]))
    state["done"] = sorted(set(state["done"]))
    STATE_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def day_dir(n: int) -> Path:
    return DAYS / f"day_{n:03d}"


# --------------------------------------------------------------------------
# 解锁
# --------------------------------------------------------------------------
def write_today(state: dict) -> None:
    """把当前最新一天写成仓库根目录的「今日任务.md」，方便一眼看到今天练什么。"""
    n = state["current_day"]
    if n < 1:
        TODAY_FILE.write_text(
            "# 今日任务\n\n还没开始，运行 `python daily.py publish` 解锁第 1 天。\n",
            encoding="utf-8",
        )
        return
    meta = day_meta(n)
    lines = [
        f"# 今日任务 · Day {n:02d}",
        "",
        f"**{meta['title']}** ｜ 难度 {STARS.get(meta['level'], '')} ｜ 第 {meta['level']} 级",
        "",
        f"- 今日技能：`{meta['skill']}`",
        f"- 题目目录：[days/day_{n:03d}/](days/day_{n:03d}/)",
        "",
        "## 今天就做三件事",
        "",
        "1. 读 `README.md` 的概念部分",
        "2. 打开 `exercise.py`，把 `TODO` 都填掉",
        "3. 跑测试，全绿就收工",
        "",
        "```bash",
        f"cd days/day_{n:03d}",
        "python -m unittest -v",
        "```",
        "",
    ]
    TODAY_FILE.write_text("\n".join(lines), encoding="utf-8")


def publish(day: int | None = None, force: bool = False) -> int:
    state = load_state()
    total = total_days()
    target = day if day else state["current_day"] + 1

    if target > total:
        if day:
            print(f"课程一共 {total} 天，没有第 {day} 天。", file=sys.stderr)
            return 2
        print(f"[完成] 全部 {total} 天都已解锁完毕，去复盘吧：python daily.py roadmap")
        return 0
    if target < 1:
        print("天数必须 ≥ 1", file=sys.stderr)
        return 2

    src = CONTENT / f"day_{target:03d}"
    if not src.is_dir():
        print(f"题库里没有 {src}，请检查 content 目录。", file=sys.stderr)
        return 2

    dst = day_dir(target)
    fresh = not dst.exists()
    dst.mkdir(parents=True, exist_ok=True)

    for name in PUBLIC_FILES:
        source = src / name
        if not source.exists():
            continue
        target_file = dst / name
        # exercise.py 是你的代码，永远不覆盖
        if target_file.exists() and name == "exercise.py":
            continue
        if target_file.exists() and not force:
            continue
        shutil.copyfile(source, target_file)

    state["unlocked"] = list(set(state["unlocked"]) | {target})
    state["current_day"] = max(state["current_day"], target)
    save_state(state)
    write_today(state)

    meta = day_meta(target)
    if fresh:
        print(f"[OK] 解锁 Day {target:02d} · {meta['title']}（难度 {STARS.get(meta['level'], '')}）")
    else:
        print(f"[..] Day {target:02d} 已存在，只刷新了说明和测试（你的 exercise.py 没动）")
    print(f"   {day_dir(target)}")
    print(f"   动手：cd days/day_{target:03d} && python -m unittest -v")
    return 0


# --------------------------------------------------------------------------
# 测试
# --------------------------------------------------------------------------
def run_day_tests(n: int) -> tuple[bool, str]:
    d = day_dir(n)
    if not d.is_dir():
        return False, f"{d} 还没解锁"
    if not (d / "test_exercise.py").exists():
        return False, "缺少 test_exercise.py"
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "test_exercise"],
        cwd=d,
        capture_output=True,
        text=True,
    )
    ok = proc.returncode == 0
    output = (proc.stdout or "") + (proc.stderr or "")
    return ok, output.strip()


def check(day: int | None = None, quiet: bool = False) -> int:
    state = load_state()
    targets = [day] if day else state["unlocked"]
    if not targets:
        print("还没有解锁任何一天，先运行：python daily.py publish")
        return 0

    failed: list[int] = []
    for n in sorted(targets):
        if not day_dir(n).is_dir():
            continue
        ok, output = run_day_tests(n)
        meta = day_meta(n)
        mark = "[OK]  " if ok else "[FAIL]"
        print(f"{mark} Day {n:02d} · {meta['title']}")
        if not ok:
            failed.append(n)
            if not quiet:
                for line in output.splitlines()[-25:]:
                    print("   " + line)

    print()
    if failed:
        print(f"还有 {len(failed)} 天没通过：{failed}")
        print("卡住了？回到 README 的「卡住再看」部分，或看测试里的报错行号。")
        return 1
    print(f"已解锁的 {len(targets)} 天全部通过！")
    return 0


def done(day: int) -> int:
    ok, output = run_day_tests(day)
    if not ok:
        print(f"[FAIL] Day {day:02d} 测试没通过，先修好再标记完成。")
        for line in output.splitlines()[-20:]:
            print("   " + line)
        return 1
    state = load_state()
    state["done"] = list(set(state["done"]) | {day})
    save_state(state)
    print(f"[OK] Day {day:02d} 已完成（{len(state['done'])}/{total_days()}）")
    return 0


def verify() -> int:
    """用参考答案跑一遍全部题目，确保题库自身没有写错（维护者/CI 用）。"""
    total = total_days()
    bad: list[str] = []
    tmp = ROOT / ".verify_tmp"
    if tmp.exists():
        shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    try:
        for n in range(1, total + 1):
            src = CONTENT / f"day_{n:03d}"
            work = tmp / f"day_{n:03d}"
            work.mkdir(parents=True, exist_ok=True)
            missing = [
                name
                for name in ("README.md", "exercise.py", "test_exercise.py", "solution.py")
                if not (src / name).exists()
            ]
            if missing:
                bad.append(f"day_{n:03d}")
                print(f"[FAIL] day_{n:03d} 缺文件：{', '.join(missing)}")
                continue
            shutil.copyfile(src / "test_exercise.py", work / "test_exercise.py")
            shutil.copyfile(src / "solution.py", work / "exercise.py")
            proc = subprocess.run(
                [sys.executable, "-m", "unittest", "test_exercise"],
                cwd=work,
                capture_output=True,
                text=True,
            )
            if proc.returncode == 0:
                print(f"[OK]   day_{n:03d} 参考答案通过")
            else:
                bad.append(f"day_{n:03d}")
                print(f"[FAIL] day_{n:03d} 参考答案没通过")
                print((proc.stdout or "") + (proc.stderr or ""))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print()
    if bad:
        print(f"题库有 {len(bad)} 天有问题：{bad}")
        return 1
    print(f"[OK] 题库自检通过：{total}/{total} 天参考答案全部跑通")
    return 0


# --------------------------------------------------------------------------
# 展示
# --------------------------------------------------------------------------
def bar(ratio: float, width: int = 24) -> str:
    filled = int(round(ratio * width))
    return "█" * filled + "░" * (width - filled)


def _display_width(text: str) -> int:
    """中文在终端里占 2 列，按显示宽度算才排得齐。"""
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def _pad(text: str, width: int) -> str:
    return text + " " * max(0, width - _display_width(text))


def status(github_summary: bool = False) -> int:
    state = load_state()
    total = total_days()
    unlocked = len(state["unlocked"])
    finished = len(state["done"])
    current = state["current_day"]
    lines = [
        f"{load_plan().get('course', 'Python 训练营')}",
        f"   进度 {bar(unlocked / total)} {unlocked}/{total} 天已解锁，{finished} 天已完成",
    ]
    if current:
        meta = day_meta(current)
        lines.append(f"   当前：Day {current:02d} · {meta['title']}（{STARS.get(meta['level'], '')}）")
    else:
        lines.append("   还没开始，运行：python daily.py publish")
    if state["updated_at"]:
        lines.append(f"   上次更新：{state['updated_at']}")
    text = "\n".join(lines)
    print(text)

    if github_summary:
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            md = [f"### {load_plan().get('course', 'Python 训练营')}", ""]
            md.append(f"- 已解锁：**{unlocked}/{total}** 天")
            md.append(f"- 已完成：**{finished}** 天")
            if current:
                meta = day_meta(current)
                md.append(f"- 今天：**Day {current:02d} · {meta['title']}**")
                md.append(f"- 目录：`days/day_{current:03d}/`")
            Path(summary).write_text("\n".join(md) + "\n", encoding="utf-8")
    return 0


def roadmap() -> int:
    state = load_state()
    done_set = set(state["done"])
    unlocked = set(state["unlocked"])
    current = state["current_day"]
    print(_pad("", 4) + _pad("难度", 12) + _pad("阶段", 12) + _pad("主题", 18) + "技能")
    print("-" * 78)
    for d in plan_days():
        n = d["day"]
        flag = "v" if n in done_set else (">" if n == current else ("." if n in unlocked else " "))
        print(
            _pad(f"{flag}{n}", 4)
            + _pad(STARS.get(d["level"], ""), 12)
            + _pad(d["stage"], 12)
            + _pad(d["title"], 18)
            + d["skill"]
        )
    print("-" * 78)
    print("v 已完成   > 当前   . 已解锁   空格 未解锁\n")
    return 0


# --------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="daily.py", description="Python 30 天训练营 · 每日解锁器"
    )
    sub = parser.add_subparsers(dest="cmd")

    p_status = sub.add_parser("status", help="查看进度")
    p_status.add_argument("--github-summary", action="store_true", help=argparse.SUPPRESS)

    sub.add_parser("roadmap", help="查看 30 天路线图")

    p_pub = sub.add_parser("publish", help="解锁下一天")
    p_pub.add_argument("--day", type=int, default=None, help="指定解锁第几天")
    p_pub.add_argument("--force", action="store_true", help="刷新说明和测试（不覆盖你的练习文件）")

    p_check = sub.add_parser("check", help="跑测试")
    p_check.add_argument("--day", type=int, default=None, help="只跑第几天")
    p_check.add_argument("--quiet", action="store_true")

    p_done = sub.add_parser("done", help="标记某天完成")
    p_done.add_argument("--day", type=int, required=True)

    sub.add_parser("verify", help="用参考答案验证题库（维护者用）")

    args = parser.parse_args(argv)
    cmd = args.cmd or "status"

    if cmd == "status":
        return status(getattr(args, "github_summary", False))
    if cmd == "roadmap":
        return roadmap()
    if cmd == "publish":
        return publish(args.day, args.force)
    if cmd == "check":
        return check(args.day, args.quiet)
    if cmd == "done":
        return done(args.day)
    if cmd == "verify":
        return verify()
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
