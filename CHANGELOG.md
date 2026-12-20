# Changelog

## v1.0.0 (2026-12-21)

从「AI 视频剪辑教学 Skill」完整重构为「AI 实战私教系统」，架构方案落到可运行文件与脚本。

- 确立五大核心模块：AI 学习诊断、个性化学习路径、AI 实战教练、长期成长系统、商业服务匹配
- 新增六条学习路线（R1–R6）与四种教学模式（手把手 / 陪练 / 专家协作 / 项目），教学引擎九步闭环 + 教学卡
- 新增三层验收（必须 / 建议 / 进阶）与 L0–L4 能力等级；成长记录区分用户陈述、观察表现、教练推断
- 教学与销售分离：推广位从问诊文件拆到 `references/service-matching.md`，仅用户主动表达需求时匹配；`推广开关：on` 只表示模块可用
- 新增 10 份架构 references、`references/module-index.md`、`docs/architecture.md`、4 份提示词、5 份成长记录示例
- `scripts/verify_profile.py` 扩为成长系统验收（profile / progress / project / assessment / service）；`lint_repo.py` 校验 v1.0 结构与四门课配置；CI 增加 5 类记录验收与计分器冒烟
- v0.6.1 的 13 份 references、11 份提示词（7 旧 + 4 新）、9 份示例（4 旧 + 2 新 + 3 成长）、6 个脚本与单文件网页全部保留并回归；旧关卡降为对应路线的实战能力模块
- 调整：16 题问卷改为可选诊断；拆条改为语义与完整性优先、字数仅参考；老王句库降为可选素材，不强制每篇 1–2 句


## v0.6.1 (2026-12-21)

- 推广位开关默认改为 `on`：`references/ai-direction-quiz.md` 的开关、利益披露、四门课「一句话 / 链接 / 口令」填为初稿，与网页 `SPONSOR` 对齐，`lint_repo.py` 会按 on 状态校验四门课字段
- SKILL.md、README、README.en 同步「默认开启」口径

## v0.6.0 (2026-12-20)

方向问诊扩为 4 轮 16 题，推广课程增加到四门。

- MQ 题库从 8 题扩到 16 题、3 轮改 4 轮，每轮 4 题：新增 Q4 设备与投入、Q6 内容经历、Q7 谈客户、Q8 输出偏好、Q11 收入预期、Q12 三个月后、Q15 长期意愿、Q16 工具熟练度
- `scripts/quiz_score.py` 与 `share/ai-direction-quiz.html` 同步重写，权重与排序一致（Node 与 Python 3000 组随机答案比对 0 不一致）
- 推广位新增两门：王小龙 · 营销课（主推 C/E/H）、王小龙 · 流量课（主推 A/B/D/F）；网页 `pickCourse()` 按画像高亮一门
- 优先顺序固定：企业私教 → AI 课程（Q16 选 A）→ 流量课 → 营销课 → AI 课程兜底
- `references/ai-direction-quiz.md`、`prompts/direction-quiz.md`、`examples/quiz-demo.md`、`SKILL.md`、README、CI、`lint_repo.py`（改为校验四门课程）同步

## v0.5.0 (2026-12-20)

推广位与问答题合并到同一文件，并新增可直接发人的单文件网页测评。

- `references/sponsor.md` 并入 `references/ai-direction-quiz.md` 文末「推广位」一节，删除原文件
- 推广课程改为两门：王小龙 · AI 课程（个人）、王小龙 · 企业 AI 私教课程（团队/企业），按画像优先推荐
- 新增 `share/ai-direction-quiz.html`：零依赖单文件，3 轮 8 题，自动算分出报告（主推/备选/30 天路线/变现路径/风险止损），结果页含推广位，支持复制结果
- 网页计分逻辑与 `scripts/quiz_score.py` 逐项对齐（Node 与 Python 全组合比对）
- `lint_repo.py` 的推广位校验改读 `ai-direction-quiz.md`；README、SKILL.md、提示词、CI 同步

## v0.4.0 (2026-12-20)

新增 MQ 方向问诊（问答题）与可关闭的推广位。

- MQ：3 轮 8 道选择题，面向想做 AI 副业、靠 AI 赚钱/创业、想学 AI 的人；8 个方向（口播 IP 号、图文矩阵号、AI 接单服务、工具教程号、行业+AI、矩阵批量号、AI 自动化工具、老客户升级）
- 新增 `scripts/quiz_score.py`：8 题加权计分，输出画像、排名、主推与备选，支持 `--json`
- `verify_mission.py` 新增 `quiz`：重算得分，校验主推/备选与脚本一致、八个必备小节、30 天路线 ≥ 3 条、不承诺收益与止损、下一关
- 新增 `prompts/direction-quiz.md`、`examples/quiz-demo.md`、`references/ai-direction-quiz.md`
- 新增 `references/sponsor.md` 推广位：当前 `推广开关：off`；预置「王小龙 · AI 私教课程」占位（一句话、链接、利益披露待补充）；仅三处时机展示、每会话一行、标「推广」、未成年人不可见
- `lint_repo.py` 增加推广位配置校验；CI 增加 quiz 冒烟；README 增加推广声明

## v0.3.0 (2026-12-20)

新增 MB 头脑风暴关卡（拍前可选）。

- 方法论改写自 obra/superpowers 的 brainstorming（MIT, Jesse Vincent），场景换为短视频选题
- 流程：先看再问、一次一问、200–300 字复述、方案对比单独一条消息、方案文档、确认门槛
- 新增 `references/brainstorming.md`、`prompts/brainstorm-guide.md`、`examples/brainstorm-demo.md`
- `verify_mission.py` 新增 `brainstorm`：校验已确认状态、意图与受众、五个必要小节、至少 2 个带取舍的方案、推荐理由、学生选择
- `SKILL.md` 关卡地图、路由与开场规则接入 MB；README、CI 同步更新

## v0.2.0 (2026-12-20)

新增 M2S 长文拆条场景。

- 原稿超过 300 字时按 `ceil(字数 ÷ 300)` 拆成多篇：300–600 字 2 篇，600–900 字 3 篇，以此类推
- 四条硬要求：按意思的段落拆、每篇同款开场话术、每篇第一句后加 2 句钩子、每篇融入 1–2 句老王金句
- 新增 `references/laowang-lines.md`：内置 90 句胡说老王口语化金句、使用规则、4 条改写示范
- 新增 `references/m2b-split-series.md`、`prompts/relay-0-split.md`、`examples/split-demo.md`
- `verify_mission.py` 新增 `m2s`：校验篇数、四字段、钩子、老王编号、正文字数、开场同款
- `lint_repo.py` 新增 90 句句库完整性检查；CI 新增 m2s 冒烟步骤

## v0.1.0 (2026-12-20)

首个公开版本。

- 主入口 `SKILL.md`：三条铁律、开场定位、五关地图、洗稿接力摘要、路由
- 教学协议 `references/teaching-protocol.md`：一次一问、命令四件套、3 次原则、进度文件
- 五关：M0 装备 / M1 第一刀 / M2 洗稿接力 / M3 钩子包装 / M4 发布复盘
- 四个审稿提示词：挑刺者、受众模拟器、平台裁判、终审
- 四个脚本：`doctor.py`、`install_deps.py`、`verify_mission.py`、`lint_repo.py`
- 示例：`examples/relay-demo.md` 完整四棒实录
