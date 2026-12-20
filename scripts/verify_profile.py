#!/usr/bin/env python3
"""AI-teacher v1.0 成长系统验收器：能力档案 / 成长记录 / 项目简报 / 三层验收 / 服务匹配。

仅用标准库。用法:
    python scripts/verify_profile.py <文件> [--type auto|profile|progress|project|assessment|service]
默认 auto 按标题与关键词判断类型。全部通过退出码 0，否则 1。
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_mission import Report, fb_check, plain_items, read, section_lines  # noqa: E402

LEVELS = ("L0", "L1", "L2", "L3", "L4")
FORBIDDEN = ("稳赚", "月入过万", "保证赚钱", "包赚", "学完就能赚")
SOURCES = ("用户明确陈述", "观察", "推断")

REQUIRED = {
    "profile": ("目标", ("基础", "AI 使用基础", "AI基础"), ("角色", "场景"), "约束",
                "教学模式", ("工具", "设备")),
    "progress": ("能力", ("等级", "L0"), "证据", ("薄弱项", "薄弱"), ("下一步", "下一次")),
    "project": ("目标", ("输入", "现状"), ("输出", "交付物"), "不包含",
                ("人工检查", "人工确认", "人工审核"), "验收", ("回退", "风险"), ("约束", "数据")),
    "assessment": ("必须通过", "建议提升", "进阶挑战", ("独立性", "独立复现"), "证据", ("等级", "L0")),
    "service": ("需求", ("适合", "适合对象"), "交付物", "验收", ("费用", "价格"),
                ("不适合", "不适合情形"), "风险", ("推广", "服务匹配"), "待确认"),
}


def has(text, term):
    if isinstance(term, tuple):
        return any(t in text for t in term)
    return term in text


def detect(text, filename):
    head = " ".join(text.splitlines()[:6]) + " " + filename
    if any(k in head for k in ("服务匹配", "推广")):
        return "service"
    if any(k in head for k in ("验收报告", "三层验收", "能力评估")):
        return "assessment"
    if any(k in head for k in ("项目简报", "项目记录", "项目复盘")):
        return "project"
    if ("能力记录" in text or re.search(r"\|\s*能力\s*\|[^\n]*等级", text)
            or "progress" in filename.lower()):
        return "progress"
    if any(k in head for k in ("能力档案", "profile", "用户画像", "成长记录", "进度")):
        return "profile"
    scores = {k: sum(1 for t in v if has(text, t)) for k, v in REQUIRED.items()}
    best = max(scores, key=lambda k: scores[k])
    return best if scores[best] >= 3 else "progress"


def check_common(r, text, kind):
    r.add(not any(w in text for w in FORBIDDEN), "无收益承诺与绝对化收益话术",
          "禁词：" + "/".join(FORBIDDEN))
    if kind in ("profile", "progress", "assessment"):
        n_source = sum(1 for s in SOURCES if s in text)
        r.add(n_source >= 2, "区分事实/观察/推断", "命中 %d 类" % n_source)


def check_profile(r, text):
    missing = [t if isinstance(t, str) else "/".join(t) for t in REQUIRED["profile"] if not has(text, t)]
    r.add(not missing, "profile 必备字段", "缺 " + "、".join(missing) if missing else "")
    r.add(bool(re.search(r"(?m)^[-*]\s*\S+", text)), "有可复制的条目结构", "")


def check_progress(r, text):
    missing = [t if isinstance(t, str) else "/".join(t) for t in REQUIRED["progress"] if not has(text, t)]
    r.add(not missing, "progress 必备字段", "缺 " + "、".join(missing) if missing else "")
    found = [lv for lv in LEVELS if lv in text]
    r.add(bool(found), "使用 L0–L4 能力等级", "出现 " + "/".join(found))
    rows = [ln for ln in text.splitlines() if ln.startswith("|") and "---" not in ln]
    r.add(len(rows) >= 3, "能力记录有表头与数据行", "%d 行" % len(rows))
    r.add(bool(re.search(r"(?m)^\s*[-*#|].*(下一步|下一次)", text)), "写了下一次练习", "")


def check_project(r, text):
    missing = [t if isinstance(t, str) else "/".join(t) for t in REQUIRED["project"] if not has(text, t)]
    r.add(not missing, "项目简报必备字段", "缺 " + "、".join(missing) if missing else "")
    r.add("不包含" in text and ("人工" in text), "写明不包含事项与人工确认", "")
    r.add(bool(re.search(r"(?m)^\s*[-*#|].*(验收|指标)", text)), "验收指标可观察", "")


def check_assessment(r, text):
    missing = [t if isinstance(t, str) else "/".join(t) for t in REQUIRED["assessment"] if not has(text, t)]
    r.add(not missing, "三层验收与独立性字段", "缺 " + "、".join(missing) if missing else "")
    found = [lv for lv in LEVELS if lv in text]
    r.add(bool(found), "记录 L0–L4 等级", "出现 " + "/".join(found))
    r.add(not any(w in text for w in ("太棒了", "非常好", "很棒", "做得很棒")), "不以鼓励代替证据", "")
    r.add("证据" in text and ("复现" in text or "独立" in text), "写清证据与独立复现", "")


def check_service(r, text):
    missing = [t if isinstance(t, str) else "/".join(t) for t in REQUIRED["service"] if not has(text, t)]
    r.add(not missing, "服务匹配记录必备字段", "缺 " + "、".join(missing) if missing else "")
    r.add("待确认" in text, "费用/案例/效果未知处标注待确认", "")
    r.add(("未成年人" in text or "不展示" in text), "写了未成年人或展示边界", "")
    r.add(bool(re.search(r"(?m)^\s*[-*].*\|", text) or "推广｜" in text or "推广|" in text),
          "推广行使用固定格式", "")


CHECKS = {"profile": check_profile, "progress": check_progress, "project": check_project,
          "assessment": check_assessment, "service": check_service}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="AI-teacher v1.0 成长系统验收")
    ap.add_argument("file")
    ap.add_argument("--type", dest="kind", default="auto",
                    choices=("auto",) + tuple(CHECKS))
    args = ap.parse_args()
    r = Report("成长系统验收 · %s" % args.kind)
    if not fb_check(r, args.file, 200):
        return r.finish()
    text = read(args.file) or ""
    kind = detect(text, Path(args.file).name) if args.kind == "auto" else args.kind
    r = Report("成长系统验收 · %s" % kind)
    if not fb_check(r, args.file, 200):
        return r.finish()
    check_common(r, text, kind)
    CHECKS[kind](r, text)
    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
