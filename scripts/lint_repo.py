#!/usr/bin/env python3
"""AI-teacher 仓库自检：frontmatter、描述长度、SKILL.md 行数、相对链接、脚本语法、占位符。
用法: python scripts/lint_repo.py [repo_root]
"""
import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 350
MAX_DESC = 1024
REQUIRED_SECTIONS = ("核心使命", "五大核心模块", "六条学习路线", "教学引擎", "验收", "路由", "商业服务匹配")


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m:
        return None, text
    data = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if mm:
            data[mm.group(1)] = mm.group(2).strip().strip("'\"")
    return data, text[m.end():]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors, notes = [], []

    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        print("[FAIL] 缺少 SKILL.md")
        return 1
    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    if fm is None:
        errors.append("SKILL.md 没有合法的 YAML frontmatter")
        fm = {}

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        errors.append("name 必须是 kebab-case 小写: %r" % name)
    if not 20 <= len(desc) <= MAX_DESC:
        errors.append("description 长度 %d，要求 20–%d" % (len(desc), MAX_DESC))
    for kw in ("AI", "剪", "智能体", "企业"):
        if kw not in desc:
            notes.append("description 建议包含触发线索 %r" % kw)

    lines = body.splitlines()
    if len(lines) > MAX_SKILL_LINES:
        errors.append("SKILL.md 正文 %d 行，超过 %d 行上限（细节挪到 references/）" % (len(lines), MAX_SKILL_LINES))
    else:
        notes.append("SKILL.md 正文 %d 行" % len(lines))
    for sec in REQUIRED_SECTIONS:
        if sec not in text:
            errors.append("SKILL.md 缺少关键字小节: %s" % sec)

    # v1.0 架构层必备文件
    required = ["SKILL.md", "README.md", "CHANGELOG.md", "docs/architecture.md",
                "docs/MIGRATION-v0.6.1-to-v1.0.md", "share/ai-direction-quiz.html",
                "references/module-index.md"]
    required += ["references/" + n for n in (
        "teaching-engine.md", "diagnosis-and-pathways.md", "curriculum-map.md",
        "project-and-assessment.md", "learning-records.md", "enterprise-ai.md",
        "content-production.md", "agents-and-workflows.md", "service-matching.md",
        "safety-and-data.md", "ai-direction-quiz.md", "laowang-lines.md")]
    for rel in required:
        if not (root / rel).is_file():
            errors.append("v1.0 缺少必备文件: %s" % rel)
    else:
        if not errors:
            notes.append("v1.0 架构文件齐全（%d 项）" % len(required))

    # 相对链接 + 脚本引用
    md_files = sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)
    link_re = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    link_count = 0
    for md in md_files:
        content = md.read_text(encoding="utf-8")
        for target in link_re.findall(content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            link_count += 1
            if not (md.parent / path_part).exists():
                errors.append("%s 里的链接指向不存在的路径: %s" % (md.relative_to(root), target))

    for script in sorted((root / "scripts").glob("*.py")):
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError as exc:
            errors.append("脚本语法错误 %s: %s" % (script.name, exc))
    for name in re.findall(r"scripts/([A-Za-z0-9_]+\.py)", body):
        if not (root / "scripts" / name).is_file():
            errors.append("SKILL.md 提到不存在的脚本: scripts/%s" % name)

    # 内置句库完整性
    lw = root / "references" / "laowang-lines.md"
    if lw.is_file():
        ids = [int(x) for x in re.findall(r"(?m)^(\d+)\.\s", lw.read_text(encoding="utf-8"))]
        if sorted(ids) != list(range(1, 91)):
            errors.append("laowang-lines.md 应为 1–90 共 90 句，实际识别 %d 句" % len(ids))
        else:
            notes.append("老王句库 90 句完整")
    else:
        errors.append("缺少 references/laowang-lines.md")

    # 推广位配置：v1.0 归到 05 商业服务匹配（默认 on；开启时字段必须填实）
    quiz = root / "references" / "service-matching.md"
    if quiz.is_file():
        st = quiz.read_text(encoding="utf-8")
        sw = re.search(r"推广开关\s*[:：]\s*(on|off)", st, re.I)
        if not sw:
            errors.append("service-matching.md 缺「推广开关：on/off」")
        elif sw.group(1).lower() == "on":
            before = len(errors)
            mm = re.search(r"(?m)^\s*[-*]?\s*利益披露\s*[:：]\s*(.+)$", st)
            if not mm or "待补充" in mm.group(1):
                errors.append("推广位开关为 on，但「利益披露」还是待补充")
            rows = [ln for ln in st.splitlines() if ln.startswith("|") and "王小龙" in ln]
            if len(rows) < 4:
                errors.append("推广位课程表应有四门王小龙课程，实际 %d 行" % len(rows))
            for kw in ("王小龙 · 营销课", "王小龙 · 流量课"):
                if kw not in st:
                    errors.append("推广位课程表缺少「%s」" % kw)
            for ln in rows:
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                course = cells[1] if len(cells) > 1 else "?"
                if len(cells) < 6 or "待补充" in cells[2] or "待补充" in cells[4]:
                    errors.append("推广位开关为 on，但「%s」的一句话或链接还是待补充" % course)
            if len(errors) == before:
                notes.append("推广位：on，四门课程字段已填")
        else:
            notes.append("推广位：off（不展示）")
    page = root / "share" / "ai-direction-quiz.html"
    if not page.is_file():
        errors.append("缺少单文件网页 share/ai-direction-quiz.html")
    else:
        ht = page.read_text(encoding="utf-8")
        for kw in ("SPONSOR", "王小龙 · AI 课程", "王小龙 · 企业 AI 私教课程",
                   "王小龙 · 营销课", "王小龙 · 流量课", "evaluate"):
            if kw not in ht:
                errors.append("share/ai-direction-quiz.html 缺少关键内容: %s" % kw)

    # 占位符
    for p in sorted(root.rglob("*")):
        if (p.is_file() and p.suffix in (".md", ".py", ".yml") and ".git" not in p.parts
                and "prompts" not in p.parts and p.name != "lint_repo.py"):
            c = p.read_text(encoding="utf-8", errors="replace")
            for bad in ("TODO", "FIXME", "TBD"):
                if bad in c:
                    errors.append("%s 残留占位符 %s" % (p.relative_to(root), bad))

    for n in notes:
        print("[note] " + n)
    print("[note] 检查 md %d 个 / 链接 %d 条 / 脚本 %d 个" % (len(md_files), link_count, len(list((root / "scripts").glob("*.py")))))
    for e in errors:
        print("[FAIL] " + e)
    print("lint_repo: %s" % ("PASS" if not errors else "%d 项失败" % len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
