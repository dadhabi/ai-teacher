#!/usr/bin/env python3
"""AI-teacher 依赖安装器：git / ffmpeg / Node，按系统自动选包管理器。
默认只打印计划（dry-run），加 --yes 才真正执行。用法:
    python scripts/install_deps.py                 # 看计划
    python scripts/install_deps.py --yes           # 执行
    python scripts/install_deps.py --only ffmpeg --yes
"""
import argparse
import os
import platform
import shutil
import subprocess
import sys

TOOLS = ("git", "ffmpeg", "node")
WIN = "--accept-package-agreements", "--accept-source-agreements"
URLS = {
    "git": "https://git-scm.com/downloads",
    "ffmpeg": "https://www.gyan.dev/ffmpeg/builds/  (Windows) / https://evermeet.cx/ffmpeg/ (macOS)",
    "node": "https://nodejs.org/zh-cn/download  (选 LTS)",
}


def missing(tools):
    out = {}
    for t in tools:
        if t == "node":
            out[t] = shutil.which("node") is None
        elif t == "ffmpeg":
            out[t] = shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None
        else:
            out[t] = shutil.which(t) is None
    return out


def os_key():
    s = platform.system()
    return s if s in ("Windows", "Darwin") else "Linux"


def sudo():
    return [] if os.name != "posix" or os.geteuid() == 0 else ["sudo"]


def plan_for(osname, mgr, tool):
    pkgs = {
        "apt-get": {"git": ["git"], "ffmpeg": ["ffmpeg"], "node": ["nodejs", "npm"]},
        "dnf": {"git": ["git"], "ffmpeg": ["ffmpeg"], "node": ["nodejs", "npm"]},
        "pacman": {"git": ["git"], "ffmpeg": ["ffmpeg"], "node": ["nodejs", "npm"]},
        "choco": {"git": ["git"], "ffmpeg": ["ffmpeg"], "node": ["nodejs-lts"]},
        "scoop": {"git": ["git"], "ffmpeg": ["ffmpeg"], "node": ["nodejs-lts"]},
    }
    if osname == "Windows" and mgr == "winget":
        ids = {"git": "Git.Git", "ffmpeg": "Gyan.FFmpeg", "node": "OpenJS.NodeJS.LTS"}
        return [["winget", "install", "-e", "--id", ids[tool], *WIN]]
    if osname == "Darwin":
        if mgr != "brew":
            return []
        if tool == "git" and shutil.which("git") is None:
            return [["xcode-select", "--install"]]
        return [["brew", "install", tool]]
    if mgr in pkgs:
        if mgr == "pacman":
            return [[*sudo(), "pacman", "-S", "--noconfirm", *pkgs["pacman"][tool]]]
        cmds = []
        if mgr == "apt-get":
            cmds.append([*sudo(), "apt-get", "update"])
        cmds.append([*sudo(), mgr, "install", "-y", *pkgs[mgr][tool]])
        return cmds
    return []


def pick_manager(osname):
    order = ("winget", "choco", "scoop") if osname == "Windows" else (("brew",) if osname == "Darwin" else ("apt-get", "dnf", "pacman"))
    for m in order:
        if shutil.which(m):
            return m
    return None


def main():
    ap = argparse.ArgumentParser(description="安装 AI-teacher 所需依赖（默认只看计划）")
    ap.add_argument("--only", default=",".join(TOOLS), help="逗号分隔: git,ffmpeg,node")
    ap.add_argument("--yes", action="store_true", help="真正执行安装")
    ap.add_argument("--dry-run", action="store_true", help="兼容写法，等同默认")
    args = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass

    tools = [t.strip() for t in args.only.split(",") if t.strip() in TOOLS]
    if not tools:
        print("没有可识别的工具，可选: %s" % ", ".join(TOOLS))
        return 2

    todo = [t for t, miss in missing(tools).items() if miss]
    if not todo:
        print("都已安装，无需操作：%s" % ", ".join(tools))
        return 0

    osname = os_key()
    mgr = pick_manager(osname)
    print("系统: %s | 包管理器: %s | 缺失: %s" % (osname, mgr or "未检测到", ", ".join(todo)))

    plan, manual = [], []
    for t in todo:
        cmds = plan_for(osname, mgr, t) if mgr else []
        if cmds:
            plan.extend(cmds)
        else:
            manual.append(t)

    for cmd in plan:
        print("  $ " + " ".join(cmd))
    for t in manual:
        print("  [手动] %s: 下载 %s" % (t, URLS[t]))

    if not args.yes or not plan:
        if plan and not args.yes:
            print("\n这是预演。确认无误后加 --yes 执行。")
        return 0

    failed = 0
    for cmd in plan:
        print("\n>> " + " ".join(cmd))
        rc = subprocess.run(cmd).returncode
        if rc != 0:
            failed += 1
            print("!! 上一条退出码 %d，继续后面的步骤" % rc)

    still = [t for t, miss in missing(tools).items() if miss]
    print("\n安装后复查: %s" % ("全部可用" if not still else "仍缺 " + ", ".join(still) + "（多半要重开终端刷新 PATH）"))
    return 0 if not still and failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
