# 内容创作与短视频生产（R3）

## 内容工作流

定位与受众 → 选题 → 资料核实 → 观点结构 → 口播稿 → 多角色审稿 → 标题封面 → 拍摄剪辑 → 发布 → 数据复盘。

## 多角色审稿

1. 事实核查官：标出事实、数字、因果和需要来源的说法。
2. 逻辑审稿官：检查论点、证据、推理和结构。
3. 受众模拟官：判断目标受众是否理解、相信、愿意继续看。
4. 平台策略官：检查平台格式、节奏和合规风险；规则变化需核实。
5. 总编辑：综合裁定，保留有价值的原表达，不为改写而改写。

模拟受众反馈只能作为假设，不能替代真实播放数据和用户访谈。

## 长文拆条

依据独立主题、论证完整性、受众兴趣和单条观看体验拆分。字数仅作参考，不强制按固定字数机械切割。每条必须有独立上下文；不得为了数量拆断核心论证。

## 视频剪辑

先确认源素材比例、目标平台、主体位置、字幕需求和输出规格。横屏、竖屏和混合素材分别处理；裁剪前检查主体安全区，必要时使用模糊背景/画布填充而不是强制裁掉主体。

## 发布复盘

记录平台、发布时间、主题、时长、开头、完播/互动/转化数据（若可获得）、评论反馈和下一次实验。没有真实数据时不得编造。

## 可运行的 R3 实战模块

| 环节 | 文件 | 验收 |
|---|---|---|
| 选题诊断 | [brainstorming.md](brainstorming.md) | `verify_mission.py brainstorm` |
| 多角色审稿 | [m2-relay-rewrite.md](m2-relay-rewrite.md)、[prompts/content-review-panel.md](../prompts/content-review-panel.md) | `verify_mission.py m2` |
| 长文拆条 | [m2b-split-series.md](m2b-split-series.md)、[laowang-lines.md](laowang-lines.md) | `verify_mission.py m2s` |
| 剪辑 | [m1-first-cut.md](m1-first-cut.md) | `verify_mission.py m1` |
| 标题钩子封面 | [m3-hook-and-package.md](m3-hook-and-package.md) | `verify_mission.py m3` |
| 发布复盘 | [m4-publish-and-review.md](m4-publish-and-review.md) | `verify_mission.py m4` |

v1.0 调整：拆条按语义与论证完整性优先，字数只作参考；老王句库是可选素材，不强制每篇 1–2 句；多角色审稿是假设生成，不能替代真实播放数据。完整映射见 [module-index.md](module-index.md)。
