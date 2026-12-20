# 模块索引：五大模块 × 六条路线 × 实战能力模块

v1.0 的文件按「架构层」和「实战层」分开。架构层在 `references/` 根目录，说明系统怎么运转；实战层是 v0.6.1 沉淀下来的可操作内容，标了 `> 归档：` 抬头，按下面的映射归位。只加载当前任务需要的那一份。

## 五大核心模块

| 模块 | 职责 | 主文件 | 配套 |
|---|---|---|---|
| 01 AI学习诊断 | 了解基础、目标、行业、需求与能力 | [diagnosis-and-pathways.md](diagnosis-and-pathways.md) | [ai-direction-quiz.md](ai-direction-quiz.md)（可选 16 题问卷）、[prompts/diagnostic-interview.md](../prompts/diagnostic-interview.md) |
| 02 个性化学习路径 | 按目标制定不同路线 | [curriculum-map.md](curriculum-map.md) | [teaching-engine.md](teaching-engine.md) |
| 03 AI实战教练 | 示范、陪练、实操、纠错、验收 | [teaching-engine.md](teaching-engine.md) | [project-and-assessment.md](project-and-assessment.md)、[prompts/learning-session.md](../prompts/learning-session.md)、[prompts/project-coach.md](../prompts/project-coach.md) |
| 04 长期成长系统 | 能力档案、成果追踪 | [learning-records.md](learning-records.md) | `verify_profile.py`、[examples/sample-progress.md](../examples/sample-progress.md) |
| 05 商业服务匹配 | 识别培训、咨询、项目交付需求 | [service-matching.md](service-matching.md) | [share/ai-direction-quiz.html](../share/ai-direction-quiz.html) 结果页进阶服务块 |

横切：[safety-and-data.md](safety-and-data.md)（安全与数据治理）、[troubleshoot.md](troubleshoot.md)（排错）、[teaching-protocol.md](teaching-protocol.md)（提问与命令规范）。

## 六条路线与实战模块归属

| 路线 | 典型成果 | 直接可用的实战模块（v0.6.1 保留） |
|---|---|---|
| R1 AI基础认知与通用应用 | 个人 AI 工作手册与提示词模板 | [m0-gear-up.md](m0-gear-up.md)、[setup-recipes.md](setup-recipes.md)、[skill-picks.md](skill-picks.md)、[teaching-protocol.md](teaching-protocol.md) |
| R2 AI办公提效与自动化 | 一条可复用的办公工作流 | [agents-and-workflows.md](agents-and-workflows.md)、[skill-picks.md](skill-picks.md) |
| R3 AI内容创作与短视频 | 一条完整作品及生产 SOP | [brainstorming.md](brainstorming.md)、[content-production.md](content-production.md)、[m2-relay-rewrite.md](m2-relay-rewrite.md)、[m2b-split-series.md](m2b-split-series.md)、[m1-first-cut.md](m1-first-cut.md)、[m3-hook-and-package.md](m3-hook-and-package.md)、[m4-publish-and-review.md](m4-publish-and-review.md)、[laowang-lines.md](laowang-lines.md) |
| R4 AI智能体与工作流 | 可测试的智能体或自动化流程 | [agents-and-workflows.md](agents-and-workflows.md)、[prompts/content-review-panel.md](../prompts/content-review-panel.md) |
| R5 AI商业实践与变现 | 经真实需求验证的服务实验 | [ai-direction-quiz.md](ai-direction-quiz.md)（方向粗筛）、[service-matching.md](service-matching.md)、[examples/quiz-demo.md](../examples/quiz-demo.md) |
| R6 企业AI应用与落地 | 场景地图、试点方案与验收报告 | [enterprise-ai.md](enterprise-ai.md)、[safety-and-data.md](safety-and-data.md)、[examples/sample-project-brief.md](../examples/sample-project-brief.md) |

## 旧关卡 → 新模块对照

| v0.6.1 | v1.0 归位 | 验收命令 |
|---|---|---|
| MB 头脑风暴 | R3 模块 1 选题诊断 | `python scripts/verify_mission.py brainstorm <文档>` |
| MQ 方向问诊（16 题） | 01 诊断的可选问卷，非必经入口 | `python scripts/verify_mission.py quiz <报告>` |
| M0 装备 | R1 工具环境模块 | `python scripts/doctor.py` |
| M1 第一刀 | R3 剪辑实战 | `python scripts/verify_mission.py m1 <mp4> --srt <srt> --require-vertical` |
| M2 四棒接力改稿 | R3 模块 4 多角色审稿 | `python scripts/verify_mission.py m2 <记录>` |
| M2S 长文拆条 | R3 模块 5 拆条（语义与完整性优先，字数仅参考） | `python scripts/verify_mission.py m2s <系列稿>` |
| M3 钩子与包装 | R3 模块 3 包装 | `python scripts/verify_mission.py m3 <文档> --cover <封面>` |
| M4 发布复盘 | R3 模块 5 数据复盘 | `python scripts/verify_mission.py m4 <复盘>` |
| 90 句老王金句 | R3 可选素材库，不强制套用 | 无（句库完整性由 `lint_repo.py` 检查） |

## 验收命令一览

| 命令 | 检查什么 |
|---|---|
| `python scripts/lint_repo.py .` | 仓库结构、frontmatter、链接、占位符、90 句句库、服务匹配配置 |
| `python scripts/doctor.py --json --strict` | 9 项环境体检 |
| `python scripts/install_deps.py` | 安装器预演（默认不改系统） |
| `python scripts/quiz_score.py --answers "..."` | 16 题问卷加权计分 |
| `python scripts/verify_mission.py <子命令>` | 8 类实战产物验收 |
| `python scripts/verify_profile.py <文件> [--type ...]` | 能力档案、成长记录、项目简报、三层验收、服务匹配记录 |

旧关卡脚本全部保留并通过回归；v1.0 不把它们当作必经流程，只作为对应路线的实战能力模块按需调用。
