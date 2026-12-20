# AI-teacher v1.0 架构说明

## 定位

从「以 AI 视频剪辑为主的教学 Skill」升级为「真正能教会人使用 AI 的智能私教系统」。核心使命：不只是告诉用户 AI 怎么用，而是通过诊断、教学、陪练、实战和评估，让用户真正掌握 AI，用 AI 解决实际问题、创造价值。

不追求更复杂的 AI 助手，追求有教学能力、实战能力和商业价值的系统。

## 三个设计原则

1. 教学效果优先于功能数量。
2. 真实能力优先于流程打卡。
3. 长期成长优先于单次交付。

## 五大核心模块

| 模块 | 职责 | 输入 | 输出 | 主文件 |
|---|---|---|---|---|
| 01 AI学习诊断 | 了解基础、目标、行业、需求与能力 | 用户自述、已有记录、可选问卷 | 诊断结论（事实/观察/推断分开）、主路线建议 | [references/diagnosis-and-pathways.md](../references/diagnosis-and-pathways.md) |
| 02 个性化学习路径 | 按目标制定不同路线 | 诊断结论 | 主路线 + 最多两条辅助路线 + 30 天节奏 | [references/curriculum-map.md](../references/curriculum-map.md) |
| 03 AI实战教练 | 示范、陪练、实操、纠错、验收 | 真实任务 | 教学卡、可用产物、验收结果 | [references/teaching-engine.md](../references/teaching-engine.md) |
| 04 长期成长系统 | 能力档案与成果追踪 | 每次任务表现 | profile / progress / projects 记录 | [references/learning-records.md](../references/learning-records.md) |
| 05 商业服务匹配 | 识别培训、咨询、项目交付需求 | 用户主动表达的需求 | 服务匹配记录（范围、交付、验收、费用状态） | [references/service-matching.md](../references/service-matching.md) |

横切：[references/safety-and-data.md](../references/safety-and-data.md)、[references/project-and-assessment.md](../references/project-and-assessment.md)、[references/module-index.md](../references/module-index.md)。

## 六条学习路线

R1 基础认知与通用应用 / R2 办公提效与自动化 / R3 内容创作与短视频 / R4 智能体与工作流 / R5 商业变现与副业实践 / R6 企业 AI 应用与落地。

路线 = 能力域，不是课程表。允许组合，允许切换；不为了完成课程强行学无关模块。每条路线的模块、典型成果与实战文件见 [references/curriculum-map.md](../references/curriculum-map.md) 和 [references/module-index.md](../references/module-index.md)。

## 教学引擎

**诊断需求 → 明确目标 → 讲解原理 → 示范操作 → 用户陪练 → 独立完成 → 项目验收 → 能力评估 → 下一步提升。**

教学卡字段：`task.title / user_goal / context / mode / route / deliverable / acceptance{must,improve,advanced} / status`。

四种教学模式：手把手（零基础）、陪练（用户操作 AI 指导）、专家协作（有基础，直接解决复杂问题）、项目（围绕真实业务目标完成完整项目）。用户随时切换，不要求重新开始。

反馈格式固定：做对了什么 / 当前差距 / 为什么 / 下一步 / 是否掌握（证据不足标「待验证」）。

## 验收体系

三层：必须通过（安全、正确性、可用性、关键交付物）、建议提升（效率、稳定性、体验）、进阶挑战（迁移、优化、量化收益）。

能力等级 L0 了解 → L1 跟做 → L2 独立 → L3 迁移 → L4 设计。没有独立复现的证据不升级等级。

脚本裁判：
- `scripts/lint_repo.py`：仓库与配置自检。
- `scripts/doctor.py` / `install_deps.py`：环境体检与安装预演。
- `scripts/verify_mission.py`：8 类实战产物验收（旧关卡降为 R3 等路线的实战模块）。
- `scripts/verify_profile.py`：能力档案、成长记录、项目简报、三层验收、服务匹配记录。
- `scripts/quiz_score.py`：可选 16 题诊断问卷计分。
- `.github/workflows/ci.yml`：上述全部在 CI 冒烟。

## 长期成长系统

`.ai-teacher/profile.md`、`.ai-teacher/progress.md`、`.ai-teacher/projects/`。没有文件系统时给可复制的记录，不声称已写文件。更新前区分用户明确陈述、观察到的表现、教练推断。

## 商业转化：教学与销售分离

教学流程里不出现课程推荐。系统先帮用户拿到成果，只有用户主动表达培训、咨询、企业落地、项目交付、采购或商业化需求时，才进入 05 模块做需求识别与服务匹配。

服务分五类：个人 AI 学习培训、AI 实战训练与陪练、企业 AI 诊断与咨询、企业 AI 私教/团队陪跑、AI 工作流/智能体/业务项目交付。对应四门推荐课程（王小龙 · AI 课程、企业 AI 私教课程、营销课、流量课），配置与推广开关在 [references/service-matching.md](../references/service-matching.md) 文末，默认 `on` 只代表模块可用，不授权插播。费用、案例、效果未知一律标「待确认」，不承诺收益，未成年人不可见。

## 与 v0.6.1 的关系

有价值内容不丢弃，重新归类成对应路线的实战能力模块：头脑风暴、四棒审稿、长文拆条、剪辑、钩子包装、发布复盘归入 R3；装环境与工具选型归入 R1；16 题问卷归入 01 诊断的可选工具；90 句老王句库降为可选素材。

被调整的规则：只动嘴不动手 → 四模式可切换；固定关卡链与统一验收 → 按需模块 + 三层验收；16 题问卷强制入口 → 可选；机械按字数拆条与强制金句数量 → 语义与完整性优先；课程推广嵌入教学 → 独立服务匹配模块。

逐项迁移清单见 [docs/MIGRATION-v0.6.1-to-v1.0.md](MIGRATION-v0.6.1-to-v1.0.md)。
