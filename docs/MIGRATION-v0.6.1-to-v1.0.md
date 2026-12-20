# v0.6.1 → v1.0 迁移说明（实际执行结果）

v1.0 不是在空地上重写：v0.6.1 的仓库、脚本、示例与句库全部保留，重新定位为实战能力模块；架构层新增诊断、路线、教学引擎、成长系统与服务匹配。

## 保留并重新归位

| v0.6.1 | v1.0 归位 | 验收 |
|---|---|---|
| MB 头脑风暴 | R3 模块 1 选题诊断 | `verify_mission.py brainstorm` |
| MQ 16 题方向问诊 | 01 诊断的可选问卷，非必经入口 | `verify_mission.py quiz` |
| M0 装备 / setup-recipes / skill-picks | R1 工具环境模块 | `doctor.py`、`install_deps.py` |
| M1 第一刀（ffmpeg 竖屏） | R3 剪辑实战 | `verify_mission.py m1` |
| M2 四棒接力改稿 | R3 模块 4 多角色审稿 | `verify_mission.py m2` |
| M2S 长文拆条 | R3 模块 5 拆条（语义优先） | `verify_mission.py m2s` |
| M3 钩子封面 | R3 模块 3 包装 | `verify_mission.py m3` |
| M4 发布复盘 | R3 模块 5 数据复盘 | `verify_mission.py m4` |
| 90 句老王金句 | R3 可选素材库，不强制套用 | `lint_repo.py` 校验完整性 |
| teaching-protocol / troubleshoot | 教学引擎细则与全局排错 | 无 |
| 单文件网页测评 | 01 诊断的可发人工具，结果页进阶服务块独立 | CI Node 计分冒烟 |
| 5 个 Python 脚本 | 全部保留并在 CI 回归 | 见下 |

映射总表：[references/module-index.md](../references/module-index.md)。所有旧版 references 保留原文件名与原有内部链接，只在抬头加 `> 归档：` 标注归属，因此历史链接与示例不失效。

## 规则调整

- 「只动嘴、不动手」「学生不动手 AI 不代劳」→ 四种教学模式可切换，按目标与用户选择决定参与程度。
- 固定关卡链、每关同一种验收 → 按需加载模块 + 三层验收（必须 / 建议 / 进阶）。
- 16 题问卷强制入口 → 可选诊断工具；用户有具体问题时直接从问题开始。
- 机械按字数拆条、强制同款开场与每篇 1–2 句金句 → 语义与论证完整性优先，字数仅参考，句库可选。
- 课程推广嵌入教学主流程 → 独立 05 商业服务匹配模块，配置从 `references/ai-direction-quiz.md` 拆到 `references/service-matching.md` 文末；推广开关默认 `on` 只代表模块可用，不授权插播。
- 多角色模拟不再被当作真实用户反馈与数据；发布复盘必须写真实数据，没有就标未取得。

## 新增

- 架构层 10 份 references + [module-index.md](../references/module-index.md) + [docs/architecture.md](architecture.md)。
- 4 份新提示词：诊断访谈、单次授课、项目教练、内容审稿面板。
- 2 份新示例：能力档案、项目简报。
- `scripts/verify_profile.py` 扩为成长系统验收（profile / progress / project / assessment / service）。
- `lint_repo.py` 适配 v1.0 结构与服务匹配配置；CI 增加成长记录验收。

## 脚本迁移状态（全部已迁移并回归）

| 脚本 | 状态 |
|---|---|
| `doctor.py` | 保留，9 项体检，CI 冒烟 |
| `install_deps.py` | 保留，默认预演不改系统 |
| `quiz_score.py` | 保留，16 题加权计分，与网页计分 3000 组随机比对 0 不一致 |
| `verify_mission.py` | 保留，8 类实战产物验收 |
| `lint_repo.py` | 升级，校验 v1.0 结构、链接、90 句句库、服务匹配四门课配置 |
| `verify_profile.py` | 升级为成长系统验收 |
| `.github/workflows/ci.yml` | 升级，覆盖上述全部 |

之前 v1.0 提案里写的「原脚本未提供源码、需单独迁移」已不成立：本仓库有完整 Git 历史，脚本逐行保留并实测通过。
