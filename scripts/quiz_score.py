#!/usr/bin/env python3
"""AI 方向问诊计分器：4 轮 16 道选择题 -> 8 个方向的得分排名 + 主推 / 备选。
仅用标准库。用法:
    python scripts/quiz_score.py --answers "A,A,C,A,A,A,A,A,A,A,A,A,A,C,B,A"
    python scripts/quiz_score.py --answers "A A C A A A A A A A A A A C B A" --json
答案顺序对应 Q1–Q16，每项是选项字母（大小写均可，逗号/空格/顿号分隔）。
"""
import argparse
import json
import re
import sys

DIRECTIONS = [
    ("A", "口播IP号"),
    ("B", "图文矩阵号"),
    ("C", "AI接单服务"),
    ("D", "工具教程号"),
    ("E", "行业+AI"),
    ("F", "矩阵批量号"),
    ("G", "AI自动化工具"),
    ("H", "老客户升级"),
]
ORDER = {d[0]: i for i, d in enumerate(DIRECTIONS)}
NAME = dict(DIRECTIONS)

ROUNDS = ["现状", "能力与经历", "目标与野心", "习惯与资源"]

# 每题：id、轮次、维度名、题干、选项（字母, 文案, 各方向加分）
QUESTIONS = [
    # 第 1 轮：现状
    {"id": 1, "round": 0, "dim": "时间", "title": "每周能稳定拿出多少时间", "options": [
        ("A", "5 小时以内", {"B": 2, "C": 1}),
        ("B", "6–15 小时", {"A": 1, "C": 2, "B": 1}),
        ("C", "16 小时以上", {"A": 2, "D": 1, "G": 1, "H": 1}),
    ]},
    {"id": 2, "round": 0, "dim": "预算", "title": "能拿来试错的启动预算", "options": [
        ("A", "一分钱不想花", {"B": 2, "A": 1, "D": 1}),
        ("B", "500 元以内", {"C": 1, "A": 1, "E": 1}),
        ("C", "2000 元以上", {"F": 2, "G": 1, "H": 1}),
    ]},
    {"id": 3, "round": 0, "dim": "镜头", "title": "面对镜头的意愿", "options": [
        ("A", "愿意露脸口播", {"A": 3, "D": 1}),
        ("B", "只愿出声或露手录屏", {"C": 2, "D": 1, "A": 1}),
        ("C", "完全不想露脸也不想出声", {"B": 3, "G": 1, "F": 1}),
    ]},
    {"id": 4, "round": 0, "dim": "设备", "title": "手上的设备和投入意愿", "options": [
        ("A", "只有一部手机", {"B": 2, "A": 1}),
        ("B", "有电脑，会用基础软件", {"B": 1, "C": 1, "D": 1}),
        ("C", "有电脑，还愿意买麦、灯、布置场地", {"A": 2, "D": 1, "F": 1}),
    ]},
    # 第 2 轮：能力与经历
    {"id": 5, "round": 1, "dim": "擅长", "title": "本来就擅长的那件事", "options": [
        ("A", "写东西、整理资料", {"B": 2, "D": 1, "A": 1}),
        ("B", "聊天、讲道理、共情", {"A": 2, "D": 1, "H": 1}),
        ("C", "折腾软件、工具、写点代码", {"G": 3, "D": 1, "C": 1}),
        ("D", "有某个行业经验或客户资源", {"E": 3, "H": 2, "C": 1}),
    ]},
    {"id": 6, "round": 1, "dim": "内容经历", "title": "以前做过内容吗", "options": [
        ("A", "从没发过", {"B": 2, "C": 1, "A": 1}),
        ("B", "发过，但断更了", {"A": 1, "D": 1, "B": 1}),
        ("C", "做过账号，有几千粉", {"A": 2, "D": 2, "F": 1}),
    ]},
    {"id": 7, "round": 1, "dim": "谈客户", "title": "跟客户打交道、谈钱这件事", "options": [
        ("A", "不想直接面对客户", {"B": 2, "D": 2, "G": 1}),
        ("B", "能线上聊，不想电话或见面", {"B": 1, "C": 1, "D": 1}),
        ("C", "愿意见客户、当面谈价", {"C": 2, "E": 2, "H": 2}),
    ]},
    {"id": 8, "round": 1, "dim": "输出偏好", "title": "哪种输出方式你最舒服", "options": [
        ("A", "写图文", {"B": 2, "D": 1, "E": 1}),
        ("B", "出镜或剪视频", {"A": 2, "C": 1, "D": 1}),
        ("C", "搭流程、做表、写提示词", {"G": 3, "C": 1, "D": 1}),
        ("D", "对人讲方案、做培训", {"E": 2, "H": 1, "D": 1}),
    ]},
    # 第 3 轮：目标与野心
    {"id": 9, "round": 2, "dim": "目标", "title": "第一目标", "options": [
        ("A", "尽快见到第一笔钱", {"C": 3, "E": 2, "H": 1}),
        ("B", "做个人 IP，慢慢积累", {"A": 2, "D": 2, "B": 1}),
        ("C", "做能放大的产品或生意", {"G": 2, "F": 2, "H": 1}),
    ]},
    {"id": 10, "round": 2, "dim": "抗风险", "title": "能扛多久没有收入", "options": [
        ("A", "一个月内没反馈就撤", {"C": 2, "E": 1, "B": 1}),
        ("B", "3–6 个月", {"A": 1, "D": 1, "G": 1}),
        ("C", "一年以上", {"G": 2, "F": 2, "D": 1}),
    ]},
    {"id": 11, "round": 2, "dim": "收入预期", "title": "每月想先赚到多少", "options": [
        ("A", "先不赚钱，练手为主", {"B": 1, "D": 2, "A": 1}),
        ("B", "1000–3000 元补贴收入", {"C": 2, "E": 1, "H": 1}),
        ("C", "5000 元以上，或当成生意做", {"F": 2, "G": 1, "H": 1}),
    ]},
    {"id": 12, "round": 2, "dim": "三个月后", "title": "三个月后最想看到什么", "options": [
        ("A", "一批作品和粉丝", {"A": 2, "D": 1, "B": 1}),
        ("B", "稳定的客户订单", {"C": 2, "E": 1, "H": 2}),
        ("C", "能自动跑的产品或流程", {"G": 2, "F": 2, "D": 1}),
    ]},
    # 第 4 轮：习惯与资源
    {"id": 13, "round": 3, "dim": "学习", "title": "你更愿意怎么学", "options": [
        ("A", "照着步骤做，最好有人带", {"A": 1, "C": 1, "E": 1}),
        ("B", "自己琢磨、拆解", {"G": 1, "B": 1, "D": 1}),
        ("C", "边接单边学，在实战里练", {"C": 2, "H": 1, "E": 1}),
    ]},
    {"id": 14, "round": 3, "dim": "资产", "title": "现在手里已经有什么", "options": [
        ("A", "有账号或作品", {"A": 2, "B": 1, "D": 1}),
        ("B", "有客户、渠道或圈子", {"H": 2, "E": 2, "C": 1}),
        ("C", "什么都没有，从零开始", {"B": 1, "C": 1, "A": 1}),
    ]},
    {"id": 15, "round": 3, "dim": "长期意愿", "title": "哪种事你愿意长期干下去", "options": [
        ("A", "对镜头讲观点", {"A": 2, "D": 1}),
        ("B", "写字、做图、排版", {"B": 2, "D": 1}),
        ("C", "研究工具、搭流程", {"G": 2, "C": 1}),
        ("D", "跟人打交道、做服务", {"C": 2, "E": 2, "H": 2}),
    ]},
    {"id": 16, "round": 3, "dim": "工具熟练度", "title": "现在用 AI 工具到什么程度", "options": [
        ("A", "只会用现成的 AI 聊天", {"B": 1, "C": 1}),
        ("B", "愿意学新工具，照着教程搭", {"D": 2, "G": 1, "C": 1}),
        ("C", "已经会写脚本、做插件或搭工作流", {"G": 3, "D": 1, "F": 1}),
    ]},
]


def parse_answers(raw):
    letters = [x for x in re.split(r"[\s,，、;；/|]+", (raw or "").strip().upper()) if x]
    if len(letters) != len(QUESTIONS):
        raise ValueError("需要 %d 个答案，收到 %d 个" % (len(QUESTIONS), len(letters)))
    for q, letter in zip(QUESTIONS, letters):
        if letter not in [o[0] for o in q["options"]]:
            raise ValueError("Q%d 没有选项 %s" % (q["id"], letter))
    return letters


def evaluate(letters):
    scores = {d[0]: 0 for d in DIRECTIONS}
    profile = []
    for q, letter in zip(QUESTIONS, letters):
        opt = next(o for o in q["options"] if o[0] == letter)
        for k, v in opt[2].items():
            scores[k] += v
        profile.append({"q": q["id"], "round": q["round"], "dim": q["dim"], "title": q["title"],
                        "answer": letter, "label": opt[1]})
    ranking = sorted(scores.items(), key=lambda kv: (-kv[1], ORDER[kv[0]]))
    rows = [{"id": k, "name": NAME[k], "score": v} for k, v in ranking]
    return {
        "answers": ",".join(letters),
        "profile": profile,
        "ranking": rows,
        "top": rows[0],
        "runner_up": rows[1],
    }


def render(result):
    lines = ["AI 方向问诊结果", "", "画像："]
    for p in result["profile"]:
        lines.append("  Q%d %s：%s（%s）" % (p["q"], p["dim"], p["label"], p["answer"]))
    lines += ["", "方向得分："]
    for i, row in enumerate(result["ranking"], 1):
        lines.append("  %d. 方向 %s · %s — %d 分" % (i, row["id"], row["name"], row["score"]))
    lines += ["", "主推：方向 %s · %s" % (result["top"]["id"], result["top"]["name"]),
              "备选：方向 %s · %s" % (result["runner_up"]["id"], result["runner_up"]["name"])]
    return "\n".join(lines)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="AI 方向问诊计分（4 轮 16 题）")
    ap.add_argument("--answers", required=True, help="Q1–Q16 答案，如 A,A,C,A,A,A,A,A,A,A,A,A,A,C,B,A")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        result = evaluate(parse_answers(args.answers))
    except ValueError as exc:
        print("答案有误: %s" % exc)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
