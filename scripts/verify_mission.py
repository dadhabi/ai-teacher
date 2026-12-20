#!/usr/bin/env python3
"""AI-teacher 关卡验收器。每个关卡检查产出物，全部通过退出码 0，否则 1。
仅用标准库；m1 需要 ffprobe 在 PATH 里。用法:
    python scripts/verify_mission.py m1 out.mp4 --srt captions.srt
    python scripts/verify_mission.py m2 relay.md
    python scripts/verify_mission.py m3 package.md --cover cover.png
    python scripts/verify_mission.py m4 review.md
    python scripts/verify_mission.py m2s series.md
    python scripts/verify_mission.py brainstorm .ai-teacher/brainstorm-<日期>-<主题>.md
    python scripts/verify_mission.py quiz direction-<日期>.md
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


class Report:
    def __init__(self, title):
        self.title = title
        self.rows = []

    def add(self, ok, name, detail=""):
        self.rows.append((bool(ok), name, detail))

    def finish(self):
        fails = [r for r in self.rows if not r[0]]
        for ok, name, detail in self.rows:
            print("%s %s%s" % ("[PASS]" if ok else "[FAIL]", name, ("  " + detail) if detail else ""))
        print("\n%s: %d/%d 通过 -> %s" % (self.title, len(self.rows) - len(fails), len(self.rows),
                                         "过关" if not fails else "未过关"))
        return 0 if not fails else 1


def read(p):
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print("读不到文件 %s: %s" % (p, exc))
        return None


def section_lines(text, keyword):
    """返回标题里含 keyword 的小节正文行（到下一个同级或更高级标题为止）。"""
    lines = text.splitlines()
    out, level, i = [], None, 0
    while i < len(lines):
        m = re.match(r"^(#{1,6})\s+(.*)", lines[i])
        if m and level is None and keyword in m.group(2):
            level = len(m.group(1))
            i += 1
            continue
        if level is not None:
            m2 = re.match(r"^(#{1,6})\s+", lines[i])
            if m2 and len(m2.group(1)) <= level:
                break
            out.append(lines[i])
        i += 1
    return out


def plain_items(lines):
    """小节正文里的有效行：去掉列表符号 / 编号 / 引用符号，空行丢弃。"""
    out = []
    for ln in lines:
        s = re.sub(r"^\s*(?:[-*+>]|\d+[.)、])\s*", "", ln).strip()
        if s:
            out.append(s)
    return out


def fb_check(r, p, min_bytes=1024):
    path = Path(p)
    if not path.is_file():
        r.add(False, "产出物存在", str(p) + " 不存在")
        return False
    size = path.stat().st_size
    r.add(size >= min_bytes, "产出物存在", "%s (%.1f KB)" % (path.name, size / 1024))
    return True


LBL = r"(?:开场模板|开场|钩子\s*1|钩子\s*2|正文|老王句|字数)"


def block(text, label):
    """取 `标签：...` 的整段值，允许换行，直到下一个已知标签或小节结束。"""
    m = re.search(r"(?ms)^\s*%s\s*[:：]\s*(.*?)(?=^\s*%s\s*[:：]|\Z)" % (re.escape(label), LBL), text)
    return m.group(1).strip() if m else ""


def lcs_len(a, b):
    if not a or not b:
        return 0
    prev = [0] * (len(b) + 1)
    best = 0
    for ca in a:
        cur = [0] * (len(b) + 1)
        for j, cb in enumerate(b, 1):
            if ca == cb:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


def cmd_m1(args):
    r = Report("M1 第一刀")
    if not fb_check(r, args.file, 10 * 1024):
        return r.finish()
    ffprobe = shutil.which(args.ffprobe) or args.ffprobe
    if not ffprobe or not (shutil.which(ffprobe) or Path(ffprobe).is_file()):
        r.add(False, "ffprobe 可用", "找不到 ffprobe，先跑 M0")
        return r.finish()
    proc = subprocess.run([ffprobe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", args.file],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        r.add(False, "文件可解析", (proc.stderr or "").strip()[:120] or "ffprobe 失败")
        return r.finish()
    info = json.loads(proc.stdout or "{}")
    streams = info.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    subs = [s for s in streams if s.get("codec_type") == "subtitle"]
    dur = float(info.get("format", {}).get("duration") or 0)
    r.add(args.min_s <= dur <= args.max_s, "时长 %.1f 秒" % dur, "要求 %g–%g 秒" % (args.min_s, args.max_s))
    r.add(bool(video), "有画面轨", "编码 %s" % video[0].get("codec_name") if video else "没有视频流")
    r.add(bool(audio), "有声音轨", "编码 %s" % audio[0].get("codec_name") if audio else "没有音频流，口播片必须有人声")
    if video:
        w, h = int(video[0].get("width") or 0), int(video[0].get("height") or 0)
        r.add(min(w, h) >= 720, "清晰度 %dx%d" % (w, h), "短边至少 720")
        if args.require_vertical:
            r.add(h > w, "竖屏 9:16 方向", "%dx%d" % (w, h))
    if args.srt:
        text = read(args.srt)
        if text is None:
            r.add(False, "字幕文件存在", str(args.srt))
        else:
            cues = len(re.findall(r"\d{1,2}:\d{2}:\d{2}[,.]\d{3}\s*-->", text))
            r.add(cues >= 3, "字幕文件有效", "%d 条时间轴" % cues)
    else:
        r.add(bool(subs), "字幕存在", "内嵌字幕轨 %d 条；外挂字幕请加 --srt" % len(subs))
    return r.finish()


def cmd_m2(args):
    r = Report("M2 洗稿接力")
    if not fb_check(r, args.file, 500):
        return r.finish()
    text = read(args.file) or ""
    verdicts = len(re.findall(r"VERDICT\s*[:：]", text))
    logs = len(re.findall(r"CHANGELOG\s*[:：]", text))
    rounds = len(re.findall(r"(?mi)^#{1,3}.*(?:round\s*[1-4]|第\s*[1-4]\s*棒|棒\s*[1-4])", text))
    r.add(rounds >= 4, "四棒齐全", "识别到 %d 棒" % rounds)
    r.add(verdicts >= 4, "每棒有 VERDICT", "%d 处" % verdicts)
    r.add(logs >= 4, "每棒有 CHANGELOG", "%d 处" % logs)
    r.add(bool(re.search(r"(?mi)^#{1,3}\s*.*(?:发布版|终稿|final)", text)), "有发布版终稿", "终审棒的最终文案")
    r.add(bool(re.search(r"(?mi)^#{1,3}\s*.*(?:改动说明|change\s*log|终审说明)", text))
          or len(re.findall(r"CHANGELOG\s*[:：]", text)) >= 4, "终审给出改动说明", "")
    return r.finish()


def cmd_m3(args):
    r = Report("M3 钩子与包装")
    if not fb_check(r, args.file, 100):
        return r.finish()
    text = read(args.file) or ""
    titles = [t for t in plain_items(section_lines(text, "标题")) if not t.endswith("：")]
    r.add(len(titles) >= 3, "至少 3 个标题", "找到 %d 个" % len(titles))
    if titles:
        too_long = [t for t in titles if len(re.sub(r"\s", "", t)) > 28]
        r.add(not too_long, "标题不超 28 字", "; ".join(t[:30] for t in too_long) if too_long else "")
    hook_lines = [ln.strip(" >*`\"'") for ln in section_lines(text, "钩子") + section_lines(text, "前 3 秒") if ln.strip(" >*`\"'")]
    hook = "".join(hook_lines)
    r.add(5 <= len(hook) <= 60, "前 3 秒逐字稿", "%d 字：%s" % (len(hook), hook[:36] + ("…" if len(hook) > 36 else "")) if hook else "没找到")
    cover_text = " ".join(section_lines(text, "封面")).strip()
    r.add(bool(cover_text), "封面文案", "写清楚封面上那 4–8 个字")
    if args.cover:
        c = Path(args.cover)
        r.add(c.is_file() and c.stat().st_size >= 5 * 1024, "封面图片存在", str(c) if c.is_file() else "%s 不存在" % c)
    else:
        r.add(False, "封面图片存在", "验收时加 --cover 封面路径")
    return r.finish()


def cmd_m4(args):
    r = Report("M4 发布与复盘")
    if not fb_check(r, args.file, 100):
        return r.finish()
    text = read(args.file) or ""
    data = section_lines(text, "数据")
    rows = [ln for ln in data if ln.count("|") >= 3 and not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", ln)]
    r.add(len(rows) >= 3, "数据表 ≥ 2 行记录", "%d 行（含表头）" % len(rows))
    r.add(bool(re.search(r"(T\s*\+\s*\d+\s*h)|((2|24|72)\s*小时)", text, re.I)), "有时间点记录", "T+2h / T+24h / T+72h")
    hypo = " ".join(plain_items(section_lines(text, "假设")))
    r.add(len(hypo) >= 10, "下一轮假设写成句", hypo[:40] if hypo else "缺「假设」小节")
    nxt = " ".join(plain_items(section_lines(text, "下一步") + section_lines(text, "行动")))
    r.add(len(nxt) >= 6, "下一步动作", nxt[:40] if nxt else "缺「下一步」小节")
    return r.finish()


def cmd_m2s(args):
    r = Report("M2S 长文拆条")
    if not fb_check(r, args.file, 500):
        return r.finish()
    text = read(args.file) or ""
    m_chars = re.search(r"原文字数\s*[:：]\s*(\d+)", text)
    m_n = re.search(r"篇数\s*[:：]\s*(\d+)", text)
    chars = int(m_chars.group(1)) if m_chars else 0
    stated = int(m_n.group(1)) if m_n else 0
    expected = -(-chars // 300) if chars else 0
    r.add(chars > 0 and stated == expected, "篇数计算",
          "原文字数 %d，按 ceil(÷300) 应拆 %d 篇，记录写 %d 篇" % (chars, expected, stated))

    heads = list(re.finditer(r"(?m)^##\s*第\s*(\d+)\s*篇\s*$", text))
    r.add(len(heads) >= 2 and len(heads) == expected, "篇目数量", "实际 %d 篇，应为 %d 篇" % (len(heads), expected))
    r.add(bool(re.search(r"(?m)^\s*[-*]?\s*开场模板\s*[:：]\s*\S+", text)), "写了开场模板", "后面各篇套同一句式")

    pieces = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        seg = text[h.end():end]
        seg = re.split(r"(?m)^##\s*(?!第\s*\d+\s*篇)", seg)[0]
        pieces.append(seg)

    openings, bad_struct, bad_hooks, bad_lw, bad_len, bad_num, seen = [], [], [], [], [], [], {}
    for idx, seg in enumerate(pieces, 1):
        o, h1, h2 = block(seg, "开场"), block(seg, "钩子1"), block(seg, "钩子2")
        body, lw = block(seg, "正文"), block(seg, "老王句")
        missing = [n for n, v in (("开场", o), ("钩子1", h1), ("钩子2", h2), ("正文", body)) if not v]
        if missing:
            bad_struct.append("第%d篇缺 %s" % (idx, "/".join(missing)))
        if len(h1) < 8 or len(h2) < 8 or h1 == h2:
            bad_hooks.append("第%d篇钩子过短或重复" % idx)
        openings.append(o)
        nums = sorted({int(x) for x in re.findall(r"老王\s*#\s*(\d+)", seg)})
        if not 1 <= len(nums) <= 2 or any(not 1 <= n <= 90 for n in nums):
            bad_lw.append("第%d篇老王句 %d 句" % (idx, len(nums)))
        if len(nums) > 2 or any(not 1 <= n <= 90 for n in nums):
            bad_num.append("第%d篇编号越界" % idx)
        for n in nums:
            if n in seen:
                bad_num.append("第%d篇老王#%d 与第%d篇重复" % (idx, n, seen[n]))
            else:
                seen[n] = idx
        cleaned = re.sub(r"[（(]\s*老王\s*#\s*\d+\s*[）)]", "", body)
        cleaned = re.sub(r"[,，。；;：:！!？?、\"'“”‘’（）()\s]", "", cleaned)
        if not args.min <= len(cleaned) <= args.max:
            bad_len.append("第%d篇正文 %d 字" % (idx, len(cleaned)))

    r.add(not bad_struct, "每篇字段齐全（开场/钩子1/钩子2/正文）", "；".join(bad_struct))
    r.add(not bad_hooks, "每篇 2 句钩子且不重复", "；".join(bad_hooks))
    r.add(not bad_lw, "每篇老王句 1–2 句", "；".join(bad_lw))
    r.add(not bad_num, "老王编号有效且全系列不重复", "；".join(bad_num))
    r.add(not bad_len, "每篇正文 %d–%d 字" % (args.min, args.max), "；".join(bad_len))
    diff = ["第%d篇开场与第1篇不像（公共片段仅 %d 字）" % (i, lcs_len(openings[0], openings[i - 1]))
            for i in range(2, len(openings) + 1) if lcs_len(openings[0], openings[i - 1]) < 4]
    r.add(bool(openings) and len(openings) == len(pieces) and not diff, "开场话术同款", "；".join(diff))
    return r.finish()


def cmd_brainstorm(args):
    r = Report("MB 头脑风暴")
    if not fb_check(r, args.file, 300):
        return r.finish()
    text = read(args.file) or ""

    def val(label):
        mm = re.search(r"(?m)^\s*[-*]?\s*%s\s*[:：]\s*(.+)$" % label, text)
        return mm.group(1).strip() if mm else ""

    confirmed = re.search(r"状态\s*[:：]\s*(已确认|已批准|approved)", text)
    r.add(bool(confirmed), "方案已确认", "" if confirmed else "状态还是草稿或没写，先让学生确认再写稿")
    intent, aud = val("一句话意图"), val("给谁看")
    r.add(len(intent) >= 6, "一句话意图", intent[:40] if intent else "缺「一句话意图」")
    r.add(len(aud) >= 4, "给谁看", aud[:40] if aud else "缺「给谁看」")
    secs = ("目标", "非目标", "约束", "已定决策", "留给下一步")
    missing = [s for s in secs if not " ".join(plain_items(section_lines(text, s))).strip()]
    r.add(not missing, "五个必要小节", ("缺 " + "、".join(missing)) if missing else "")
    plans = re.findall(r"(?m)^#{3,4}\s*方案\s*[A-Za-zＡ-Ｄ1-9一二三四]", text)
    sec_plan = "\n".join(section_lines(text, "备选方案"))
    tradeoffs = len(re.findall(r"取舍\s*[:：]", sec_plan))
    r.add(len(plans) >= 2, "备选方案 ≥ 2 个", "找到 %d 个" % len(plans))
    r.add(tradeoffs >= len(plans) >= 2, "每个方案写了取舍", "找到 %d 处取舍" % tradeoffs)
    rec_m = re.search(r"(?m)^\s*[-*]?\s*推荐\s*[:：]\s*(.+)$", text)
    rec = rec_m.group(1) if rec_m else ""
    r.add(bool(rec) and bool(re.search(r"因为|理由|由于", rec)), "推荐带理由", rec[:50] if rec else "缺「推荐：方案 X，因为…」")
    pick = val("学生选择")
    r.add(bool(pick), "记录了学生选择", pick[:40] if pick else "缺「学生选择：方案 X」")
    return r.finish()


def cmd_quiz(args):
    r = Report("MQ 方向问诊")
    if not fb_check(r, args.file, 500):
        return r.finish()
    text = read(args.file) or ""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import quiz_score as qz
    except Exception as exc:  # noqa: BLE001
        r.add(False, "计分模块可用", str(exc))
        return r.finish()
    m = re.search(r"(?m)^\s*答案\s*[:：]\s*([^\n]+)", text)
    if not m:
        r.add(False, "找到答案行", "缺「答案：A,B,...」")
        return r.finish()
    try:
        letters = qz.parse_answers(m.group(1))
    except ValueError as exc:
        r.add(False, "答案可解析", str(exc))
        return r.finish()
    res = qz.evaluate(letters)
    top, ru = res["top"], res["runner_up"]
    r.add(True, "%d 题答案齐全" % len(qz.QUESTIONS), res["answers"])

    secs = ("回答记录", "画像", "主推方向", "备选方向", "30 天路线", "变现路径", "风险与止损", "下一关")
    missing = [s for s in secs if not " ".join(plain_items(section_lines(text, s))).strip()]
    r.add(not missing, "八个必备小节", ("缺 " + "、".join(missing)) if missing else "")

    top_sec = " ".join(plain_items(section_lines(text, "主推方向")))
    r.add(("方向 %s" % top["id"]) in top_sec and top["name"] in top_sec, "主推与脚本一致",
          "脚本第 1 名：方向 %s · %s（%d 分）" % (top["id"], top["name"], top["score"]))
    ru_sec = " ".join(plain_items(section_lines(text, "备选方向")))
    r.add(("方向 %s" % ru["id"]) in ru_sec and ru["name"] in ru_sec, "备选与脚本一致",
          "脚本第 2 名：方向 %s · %s（%d 分）" % (ru["id"], ru["name"], ru["score"]))

    days = plain_items(section_lines(text, "30 天路线"))
    r.add(len(days) >= 3, "30 天路线 ≥ 3 条", "%d 条" % len(days))
    ctrl = " ".join(plain_items(section_lines(text, "风险与止损")))
    r.add("不承诺" in ctrl and "止损" in ctrl, "写了不承诺收益与止损", ctrl[:48])
    nxt = " ".join(plain_items(section_lines(text, "下一关")))
    r.add(bool(re.search(r"M0|MB|M1|M2S?|M3|M4", nxt)), "写明下一关", nxt[:48])
    return r.finish()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="AI-teacher 关卡验收")
    sub = ap.add_subparsers(dest="mission", required=True)

    p1 = sub.add_parser("m1", help="第一刀：成片")
    p1.add_argument("file")
    p1.add_argument("--srt", default="")
    p1.add_argument("--min", dest="min_s", type=float, default=15)
    p1.add_argument("--max", dest="max_s", type=float, default=90)
    p1.add_argument("--require-vertical", action="store_true")
    p1.add_argument("--ffprobe", default="ffprobe")

    p2 = sub.add_parser("m2", help="洗稿接力记录")
    p2.add_argument("file")

    p3 = sub.add_parser("m3", help="钩子与包装")
    p3.add_argument("file")
    p3.add_argument("--cover", default="")

    p4 = sub.add_parser("m4", help="发布复盘")
    p4.add_argument("file")

    p5 = sub.add_parser("m2s", help="长文拆条系列稿")
    p5.add_argument("file")
    p5.add_argument("--min", type=int, default=60, help="每篇正文最少字数")
    p5.add_argument("--max", type=int, default=345, help="每篇正文最多字数")

    p6 = sub.add_parser("brainstorm", help="MB 头脑风暴方案文档")
    p6.add_argument("file")

    p7 = sub.add_parser("quiz", help="MQ 方向问诊报告")
    p7.add_argument("file")

    args = ap.parse_args()
    handler = {"m1": cmd_m1, "m2": cmd_m2, "m3": cmd_m3, "m4": cmd_m4, "m2s": cmd_m2s,
               "brainstorm": cmd_brainstorm, "quiz": cmd_quiz}[args.mission]
    return handler(args)


if __name__ == "__main__":
    sys.exit(main())
