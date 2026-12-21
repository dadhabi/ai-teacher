<p align="center"><img src="assets/banner.svg" alt="AI-teacher" width="100%"></p>

# AI-teacher v1.0

**真正能教会人使用 AI 的智能私教系统。**

不只是告诉用户 AI 怎么用，而是通过诊断、教学、陪练、实战和评估，让用户真正掌握 AI，用 AI 解决实际问题、创造价值。

[![License: MIT](https://img.shields.io/badge/license-MIT-0B1220?style=flat-square)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-F5B942?style=flat-square)](SKILL.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-2B4160?style=flat-square)](#参与贡献)

## 它是什么

一个装在 AI 客户端里的 Agent Skill。v1.0 从「以 AI 视频剪辑为主的教学 Skill」升级为覆盖个人与企业的私教系统：先诊断真实问题，再定路线，用四种模式带练，产出可用成果，做三层验收，把能力记进长期档案；商业服务匹配与教学流程完全分开。

不是教程合集，不是提示词大全，不是替你一键成片，也不是每句话都在卖课的助手。

三个设计原则：教学效果优先于功能数量；真实能力优先于流程打卡；长期成长优先于单次交付。

## 五大核心模块

| 模块 | 核心职责 | 主文件 |
|---|---|---|
| 01 AI学习诊断 | 了解用户基础、目标、行业、需求和能力 | [references/diagnosis-and-pathways.md](references/diagnosis-and-pathways.md) |
| 02 个性化学习路径 | 按用户目标制定不同的 AI 学习路线 | [references/curriculum-map.md](references/curriculum-map.md) |
| 03 AI实战教练 | 示范、陪练、实操、纠错、验收 | [references/teaching-engine.md](references/teaching-engine.md) |
| 04 长期成长系统 | 建立能力档案，追踪学习成果和成长 | [references/learning-records.md](references/learning-records.md) |
| 05 商业服务匹配 | 识别个人培训、企业培训、咨询和项目交付需求 | [references/service-matching.md](references/service-matching.md) |

核心工作流：**诊断需求 → 明确目标 → 讲解原理 → 示范操作 → 用户陪练 → 独立完成 → 项目验收 → 能力评估 → 下一步提升。**

完整架构见 [docs/architecture.md](docs/architecture.md)，文件与路线映射见 [references/module-index.md](references/module-index.md)。

## 六条学习路线

| 路线 | 目标 | 典型成果 |
|---|---|---|
| R1 AI基础认知与通用应用 | 生成式 AI、能力边界、提示词、工具选择 | 个人 AI 工作手册与提示词模板 |
| R2 AI办公提效与自动化 | 文档、表格、会议、研究、重复流程 | 一条可复用办公工作流 |
| R3 AI内容创作与短视频 | 定位、选题、脚本、剪辑、发布、复盘 | 一条完整内容作品及生产 SOP |
| R4 AI智能体与工作流 | 工具调用、知识库、流程编排、智能体 | 可测试的智能体或自动化流程 |
| R5 AI商业变现与副业实践 | 真实需求、服务设计、交付验证 | 一次经真实需求验证的实验 |
| R6 企业AI应用与落地 | 流程盘点、风险评估、试点、推广 | 场景地图、试点方案、验收报告 |

路线 = 能力域，不是课程表。允许组合和切换，不为刷课强行学无关模块。蓝图在 [references/curriculum-map.md](references/curriculum-map.md)。

## 四种教学模式

| 模式 | 怎么做 | 适合 |
|---|---|---|
| 手把手 | 一次一小步，给操作位置、输入、预期结果、常见错误 | 零基础 |
| 陪练 | 用户操作，教练看结果、指差距、给下一步 | 想自己动手 |
| 专家协作 | 直接分析、生成、调试复杂产物，并解释关键决策 | 有基础 |
| 项目 | 围绕真实业务目标拆里程碑、交付物、风险、验收 | 有业务目标 |

随时切换（「慢一点」「直接给我答案」「我来操作」「改成项目模式」）。每个中型任务建一张教学卡：`title / user_goal / context / mode / route / deliverable / acceptance / status`。

## 验收与能力评估

三层验收：**必须通过**（安全、正确性、基本可用性、关键交付物）、**建议提升**（效率、稳定性、体验）、**进阶挑战**（迁移、优化、量化收益）。

能力等级：**L0 了解 → L1 跟做 → L2 独立 → L3 迁移 → L4 设计**。看过教程、复制过提示词不等于掌握；没有独立复现的证据不升级等级。

## 长期成长系统

环境允许时维护 `.ai-teacher/profile.md`、`.ai-teacher/progress.md`、`.ai-teacher/projects/`。没有文件系统时给可复制的记录，不声称已写文件。更新前区分**用户明确陈述**、**观察到的表现**、**教练推断**，推断必须标出来。规范 [references/learning-records.md](references/learning-records.md)，示例 [examples/sample-progress.md](examples/sample-progress.md)。

## 30 秒安装

```bash
# 方式一：Skills CLI（推荐，Node ≥ 22.20）
npx skills add dadhabi/ai-longge-skills --skill ai-teacher -g -y

# 方式二：克隆到客户端 skills 目录
git clone https://github.com/dadhabi/ai-longge-skills.git ~/.claude/skills/ai-teacher

# 方式三：已经在本地有仓库的，复制过去
cp -r ai-longge-skills ~/.claude/skills/ai-teacher
```

WorkBuddy 用户把文件夹复制到 `~/.workbuddy/skills/ai-teacher/`。需要 Node ≥ 22.20 才能用 `npx skills`；手动复制无此限制。

## 怎么用

| 想做什么 | 说这句话 |
|---|---|
| 系统学习 | 给我做一次 AI 学习诊断 |
| 换教法 | 切换到陪练模式 / 改成项目模式 / 手把手教我 |
| 做项目 | 用项目模式帮我完成…… |
| 企业落地 | 帮我诊断企业的 AI 落地机会 |
| 记成长 | 生成本次能力成长记录 |
| 看服务 | 有没有人带 / 我想了解企业内训 |

用户已给出具体任务就直接从任务开始，不强制填问卷、不强制走关卡、不先推荐课程。可选 16 题诊断问卷见 [references/ai-direction-quiz.md](references/ai-direction-quiz.md)；能直接发给朋友的单文件网页测评 [share/ai-direction-quiz.html](share/ai-direction-quiz.html) 离线可开，答完自动出方向报告。

## 实战能力模块（v0.6.1 内容全部保留）

原来的剪辑教学没有丢弃，按 [references/module-index.md](references/module-index.md) 重新归类成各路线的实战模块：

- R1 工具环境：[references/m0-gear-up.md](references/m0-gear-up.md)、[references/setup-recipes.md](references/setup-recipes.md)、[references/skill-picks.md](references/skill-picks.md)
- R3 选题诊断：[references/brainstorming.md](references/brainstorming.md)（改写自 superpowers brainstorming）
- R3 多角色审稿接力：[references/m2-relay-rewrite.md](references/m2-relay-rewrite.md)，四棒输出 `VERDICT / P0 / P1 / P2 / REWRITE / CHANGELOG`，示范 [examples/relay-demo.md](examples/relay-demo.md)
- R3 长文拆条：[references/m2b-split-series.md](references/m2b-split-series.md)，示范 [examples/split-demo.md](examples/split-demo.md)；v1.0 改为语义与论证完整性优先，字数仅参考
- R3 剪辑 / 包装 / 复盘：[references/m1-first-cut.md](references/m1-first-cut.md)、[references/m3-hook-and-package.md](references/m3-hook-and-package.md)、[references/m4-publish-and-review.md](references/m4-publish-and-review.md)
- R3 可选句库：[references/laowang-lines.md](references/laowang-lines.md) 共 90 句，不强制套用、不冒充本人

逐项迁移清单见 [docs/MIGRATION-v0.6.1-to-v1.0.md](docs/MIGRATION-v0.6.1-to-v1.0.md)。

## 验收机制（脚本裁判，不靠口头过关）

| 命令 | 检查什么 |
|---|---|
| `python scripts/lint_repo.py .` | 仓库结构、frontmatter、链接、占位符、90 句句库、服务匹配配置 |
| `python scripts/doctor.py --json --strict` | 9 项环境体检 |
| `python scripts/install_deps.py` | 安装器预演，默认不改系统 |
| `python scripts/quiz_score.py --answers "..."` | 可选问卷 16 题加权计分 |
| `python scripts/verify_mission.py <子命令>` | 8 类实战产物：`m1` `m2` `m2s` `m3` `m4` `brainstorm` `quiz` |
| `python scripts/verify_profile.py <文件> [--type ...]` | 成长系统：`profile` `progress` `project` `assessment` `service` |

脚本只用 Python 标准库；`m1` 验收需 PATH 里有 ffprobe。CI 每次提交跑完整套：[.github/workflows/ci.yml](.github/workflows/ci.yml)。

## 仓库结构

```text
AI-teacher/
├── SKILL.md                        # 主入口：五大模块、六路线、四模式、教学引擎、路由
├── docs/
│   ├── architecture.md             # v1.0 架构说明
│   └── MIGRATION-v0.6.1-to-v1.0.md # 迁移清单
├── references/                     # 架构层 10 份 + module-index.md + 实战层 13 份
├── prompts/                        # 11 份：诊断访谈、单次授课、项目教练、审稿面板、四棒等
├── examples/                       # 9 份：实战示范 + 5 类成长记录示例
├── scripts/                        # 6 个 Python 脚本（全部保留自 v0.6.1 并升级）
├── share/ai-direction-quiz.html    # 单文件网页测评，可直接发人
└── assets/banner.svg
```

## 商业服务匹配（教学与销售分离）

教学流程里不出现课程推荐。系统先帮用户拿到成果，只有用户主动表达培训、咨询、企业落地、项目交付、采购或商业化需求时，才进入 05 模块。

五类服务：个人 AI 学习培训、AI 实战训练与陪练、企业 AI 诊断与咨询、企业 AI 私教/团队陪跑、AI 工作流/智能体/业务项目交付。四门推荐课程配置、推广开关（`推广开关：on`）与展示纪律统一在 [references/service-matching.md](references/service-matching.md) 文末。

| 课程 | 适合谁 |
|---|---|
| 王小龙 · AI 课程 | 想系统入门 AI、用到工作和副业里的个人 |
| 王小龙 · 企业 AI 私教课程 | 想带团队或企业落地 AI 的老板、管理者、业务负责人 |
| 王小龙 · 营销课 | 想靠内容获客、卖产品服务、提升转化的个人和商家 |
| 王小龙 · 流量课 | 账号没流量、想学选题和起号打法的创作者与商家 |

开关 `on` 只表示服务匹配模块可用，不授权在教学步骤、排错、验收、头脑风暴或复盘里插播。每次会话最多一次、最多两行，固定标「推广」；不写收益承诺、不绝对化、不制造稀缺；未成年人一律不展示。费用、案例、效果未知一律标「待确认」。关闭方式：把开关改成 `off` 并把网页 `SPONSOR.enabled` 改成 `false`。

## 参与贡献

- 新增路线或模块：在 `references/` 加文件，挂到 [references/module-index.md](references/module-index.md) 与 `SKILL.md` 路由表
- 新增提示词：放 `prompts/`；新增示范：放 `examples/`，并配一条 CI 验收命令
- 改完先跑 `python scripts/lint_repo.py .`，CI 跑同一套

## English

See [README.en.md](README.en.md).

## 致谢

- MB 头脑风暴方法论改写自 [obra/superpowers](https://github.com/obra/superpowers) 的 brainstorming skill（MIT License, Copyright 2025 Jesse Vincent）。
- 内置老王金句来自用户提供的 90 句整理稿，仅作句式与语气参考。

## License

[MIT](LICENSE)
