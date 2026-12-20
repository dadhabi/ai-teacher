#!/usr/bin/env python3
"""AI-teacher 环境体检：Python / git / Node / ffmpeg / 包管理器 / 已装 skills / 磁盘。
仅用标准库，Python 3.8+。用法:
    python scripts/doctor.py            # 人看的表格
    python scripts/doctor.py --json     # 机器读的 JSON
    python scripts/doctor.py --strict   # 有缺失项时退出码 1
"""
import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

MIN_PY = (3, 10)
MIN_GIT = (2, 30)
MIN_NODE = (18, 0)
SKILLS_CLI_NODE = (22, 20)

SKILL_DIRS = [
    "~/.claude/skills",
    "~/.agents/skills",
    "~/.workbuddy/skills",
    "~/.codex/skills",
    "~/.cursor/skills",
    "~/.config/opencode/skills",
]

FIX = {
    "Windows": {
        "python": "winget install -e --id Python.Python.3.12",
        "git": "winget install -e --id Git.Git",
        "node": "winget install -e --id OpenJS.NodeJS.LTS  (装完重开终端)",
        "ffmpeg": "winget install -e --id Gyan.FFmpeg  (装完重开终端)",
        "ffprobe": "随 ffmpeg 一起安装；缺它说明 PATH 只配了一半",
    },
    "Darwin": {
        "python": "brew install python",
        "git": "xcode-select --install",
        "node": "brew install node",
        "ffmpeg": "brew install ffmpeg",
        "ffprobe": "随 ffmpeg 一起安装；重开终端再试",
    },
    "Linux": {
        "python": "sudo apt install -y python3 python3-pip",
        "git": "sudo apt install -y git",
        "node": "curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt install -y nodejs",
        "ffmpeg": "sudo apt install -y ffmpeg",
        "ffprobe": "随 ffmpeg 一起安装；重开终端再试",
    },
}


def run(cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=20, encoding="utf-8", errors="replace")
        return (p.stdout or "") + (p.stderr or ""), p.returncode
    except Exception as exc:  # noqa: BLE001
        return str(exc), 1


def parse_version(text, groups=3):
    m = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", text or "")
    if not m:
        return None
    return tuple(int(x) for x in m.groups()[:groups] if x is not None)


def fmt(ver):
    return ".".join(str(x) for x in ver) if ver else "?"


def os_key():
    s = platform.system()
    return s if s in ("Windows", "Darwin") else "Linux"


def check_python(items):
    cur = sys.version_info[:3]
    items.append({
        "name": "Python",
        "status": "ok" if cur >= MIN_PY else "warn",
        "version": fmt(cur),
        "detail": "满足 >= %s" % fmt(MIN_PY) if cur >= MIN_PY else "低于建议版本 %s，部分脚本可能不兼容" % fmt(MIN_PY),
        "fix": "" if cur >= MIN_PY else FIX[os_key()]["python"],
    })


def check_bin(items, name, cmd, fix_key=None, min_ver=None, note=""):
    exe = shutil.which(name)
    if not exe:
        items.append({"name": name, "status": "miss", "version": "", "detail": "未找到",
                      "fix": FIX[os_key()].get(fix_key or name, "安装后重开终端")})
        return None
    out, _ = run(cmd)
    ver = parse_version(out)
    status, detail = "ok", note
    if min_ver and ver and ver < min_ver:
        status = "warn"
        detail = "版本低于 %s，建议升级" % fmt(min_ver)
    items.append({"name": name, "status": status, "version": fmt(ver) if ver else "已安装",
                  "detail": detail, "fix": "" if status == "ok" else FIX[os_key()].get(fix_key or name, "")})
    return ver


def check_node(items):
    exe = shutil.which("node")
    if not exe:
        items.append({"name": "node", "status": "miss", "version": "", "detail": "未找到",
                      "fix": FIX[os_key()]["node"]})
        return
    out, _ = run(["node", "-v"])
    ver = parse_version(out)
    if ver and ver < MIN_NODE:
        status, detail = "warn", "低于 %s，建议装 LTS" % fmt(MIN_NODE)
    elif ver and ver < SKILLS_CLI_NODE:
        status, detail = "warn", "可用；npx skills 需要 Node >= %s，建议升 LTS" % fmt(SKILLS_CLI_NODE)
    else:
        status, detail = "ok", "npx skills 可运行"
    items.append({"name": "node", "status": status, "version": fmt(ver) if ver else "已安装",
                  "detail": detail, "fix": "" if status == "ok" else FIX[os_key()]["node"]})
    if shutil.which("npx"):
        out2, _ = run(["npx", "--version"])
        v2 = parse_version(out2)
        items.append({"name": "npx", "status": "ok", "version": fmt(v2) if v2 else "已安装",
                      "detail": "装 skill 用", "fix": ""})
    else:
        items.append({"name": "npx", "status": "warn", "version": "", "detail": "未找到，可改用手动复制安装 skill",
                      "fix": "重装 Node LTS"})


def check_skills(items):
    found = []
    for raw in SKILL_DIRS:
        d = Path(os.path.expanduser(raw))
        if not d.is_dir():
            continue
        try:
            for child in d.iterdir():
                if child.is_dir() and (child / "SKILL.md").is_file():
                    found.append((child.name, str(d)))
        except OSError:
            continue
    names = sorted({n for n, _ in found})
    if len(names) >= 2:
        status, detail = "ok", "已装 %d 个: %s" % (len(names), ", ".join(names[:6]) + (" ..." if len(names) > 6 else ""))
    elif names:
        status, detail = "warn", "只有 1 个 (%s)，M0 目标至少 2 个" % names[0]
    else:
        status, detail = "warn", "没发现已安装的 skill（新机器正常，M0 会带你装）"
    items.append({"name": "skills", "status": status, "version": str(len(names)), "detail": detail,
                  "fix": "" if status == "ok" else "见 references/m0-gear-up.md 第 4 步"})


def check_pkg_manager(items):
    for name in ("winget", "choco", "scoop", "brew", "apt-get", "dnf", "pacman"):
        if shutil.which(name):
            items.append({"name": "pkg-mgr", "status": "ok", "version": name,
                          "detail": "安装工具时可自动调用它", "fix": ""})
            return
    items.append({"name": "pkg-mgr", "status": "warn", "version": "", "detail": "没检测到包管理器",
                  "fix": "按 references/setup-recipes.md 手动下载安装包"})


def check_disk(items):
    try:
        usage = shutil.disk_usage(str(Path.home()))
        free_gb = usage.free / (1024 ** 3)
        status = "ok" if free_gb >= 5 else ("warn" if free_gb >= 2 else "miss")
        detail = "主目录所在盘剩余 %.1f GB" % free_gb + ("" if status == "ok" else "，剪辑素材建议留 5 GB 以上")
    except OSError:
        status, detail = "warn", "无法读取磁盘空间"
    items.append({"name": "disk", "status": status, "version": "", "detail": detail, "fix": ""})


def collect():
    items = []
    check_python(items)
    check_bin(items, "git", ["git", "--version"], "git", MIN_GIT)
    check_node(items)
    check_bin(items, "ffmpeg", ["ffmpeg", "-version"], "ffmpeg", (6, 0), "剪辑与字幕烧录")
    check_bin(items, "ffprobe", ["ffprobe", "-version"], "ffprobe", (6, 0), "验收脚本读时长用")
    check_skills(items)
    check_pkg_manager(items)
    check_disk(items)
    summary = {
        "ok": sum(1 for i in items if i["status"] == "ok"),
        "warn": sum(1 for i in items if i["status"] == "warn"),
        "miss": sum(1 for i in items if i["status"] == "miss"),
    }
    return {"os": platform.platform(), "python_running": fmt(sys.version_info[:3]),
            "items": items, "summary": summary}


def main():
    ap = argparse.ArgumentParser(description="AI-teacher 环境体检")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--strict", action="store_true", help="有缺失项时退出码 1")
    args = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass

    result = collect()
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        mark = {"ok": "[OK ]", "warn": "[!! ]", "miss": "[NO ]"}
        print("AI-teacher 体检  %s" % result["os"])
        print("%-6s %-10s %-12s %s" % ("状态", "项目", "版本", "说明"))
        for it in result["items"]:
            print("%s %-10s %-12s %s" % (mark[it["status"]], it["name"], it["version"] or "-", it["detail"]))
            if it["fix"] and it["status"] != "ok":
                print("       修法: %s" % it["fix"])
        s = result["summary"]
        verdict = "可以开课，直接进 M1" if s["miss"] == 0 else "先去 M0 把缺失项补齐"
        print("\n结论: %d 项就绪 / %d 项警告 / %d 项缺失 -> %s" % (s["ok"], s["warn"], s["miss"], verdict))
    if args.strict and result["summary"]["miss"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
