# M0 装备关：把工具装齐
> 归档：v1.0 实战能力模块 · R1 AI基础认知与通用应用
> 定位：工具环境准备（原 M0 装备）；由 [curriculum-map.md](curriculum-map.md) 与 [module-index.md](module-index.md) 按需加载。
> 验收：doctor.py


**产出**：`doctor.py` 里 Python / git / node / ffmpeg / ffprobe 全绿，且已装至少 2 个 skill。
**用时**：20–40 分钟，取决于网速。

## 第 1 步：体检

```bash
python scripts/doctor.py
```

Windows 上 `python` 不存在就试 `py -3 scripts/doctor.py`。Python 也没有时先装 Python（见 [setup-recipes.md](setup-recipes.md)），因为后面所有脚本靠它。

把输出的缺失项念给学生听，一次只修一个。

## 第 2 步：补齐工具

- 推荐路径：`python scripts/install_deps.py` 先看计划，确认后 `python scripts/install_deps.py --yes`。
- 国内网络慢、winget / brew 不可用：按 [setup-recipes.md](setup-recipes.md) 手动装。
- 三条硬规则：
  1. 装完**重开终端**再检查，PATH 才会刷新。
  2. 每条命令执行完，用 `git --version`、`ffmpeg -version`、`node -v` 逐个确认，四个都出版本号才算过。
  3. `ffmpeg` 和 `ffprobe` 必须成对可用，只装一半后面烧字幕会报错。

## 第 3 步：认识你要用的 AI 客户端

问学生用哪个客户端跑这个 skill（Claude Code / Codex / Cursor / WorkBuddy / 其他）。告诉他：skill 就是一个装着 `SKILL.md` 的文件夹，放进客户端认的目录，新开一个会话说触发词就生效。

## 第 4 步：装 skill

**方式 A：命令行（推荐，Node ≥ 22.20）**

```bash
npx skills add <owner>/AI-teacher --skill ai-teacher -g -y
```

`<owner>` 换成仓库所属的 GitHub 用户名。装完 `npx skills list` 能看到 `ai-teacher`。

**方式 B：手动复制**

把仓库整个文件夹复制到下列任一目录（看客户端）：

| 客户端 | 目录 |
|---|---|
| Claude Code | `~/.claude/skills/ai-teacher/` |
| Codex / 通用 | `~/.agents/skills/ai-teacher/` |
| WorkBuddy | `~/.workbuddy/skills/ai-teacher/` |
| Cursor | `~/.cursor/skills/ai-teacher/` |
| 只在本项目用 | `<项目>/.agents/skills/ai-teacher/` |

确认 `~/.claude/skills/ai-teacher/SKILL.md` 这个文件真的存在。

**方式 C：什么都不装，先试一节课**

把 `SKILL.md` 全文贴进任意 AI 对话框当系统提示，也能跑通 M2 洗稿接力。

## 第 5 步：再装 2 个生产 skill

按 [skill-picks.md](skill-picks.md) 挑两个：

- 一个**剪辑类**（剪口播 / 字幕 / 导出）
- 一个**文案合规类**（违禁词 / 合规审稿）

用 `npx skills find <关键词>` 找，安装命令模板和判断标准都在 skill-picks 里。

## 第 6 步：验收

```bash
python scripts/doctor.py
```

- Python / git / node / ffmpeg / ffprobe 全是 `[OK ]`
- `skills` 一项显示已装 ≥ 2 个
- 新开一个会话，说「列出你现在能用的 skill」能说出 `ai-teacher`

全过写进度：M0 完成，下一关 M1。

## 常见卡点

| 现象 | 原因 | 修法 |
|---|---|---|
| 装完还是 `未找到` | PATH 没刷新 | 关掉终端重开；Windows 注销重登 |
| `ffmpeg` 能用 `ffprobe` 不行 | PATH 只加了 ffmpeg.exe | 把整个 bin 目录加进 PATH |
| `npx` 报 Node 版本低 | 低于 22.20 | 装 Node LTS，或改走方式 B |
| `npx skills add` 卡住 | 网络 | `npm config set registry https://registry.npmmirror.com` 后重试 |
| PowerShell 报脚本禁止运行 | 执行策略 | 用 Git Bash 跑，或只手动复制文件 |
