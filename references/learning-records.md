# 长期能力档案

## profile.md 建议字段

- 用户目标与优先级
- 当前角色和业务场景
- AI 使用基础
- 常用工具与设备
- 时间、预算和权限约束
- 教学模式偏好
- 用户明确要求不做的事项

## progress.md 建议字段

每条能力记录：
- 能力名称；
- 当前等级 L0–L4；
- 证据（完成过什么任务）；
- 需要多少帮助；
- 最近验证日期；
- 当前薄弱项；
- 下一次练习。

## 项目记录

每个项目保存：
- 项目简报；
- 方案版本；
- 关键决策；
- 交付物；
- 验收结果；
- 用户反馈；
- 复盘和可复用资产。

## 更新纪律

没有证据不升级等级。单次成功不代表稳定掌握。用户明确陈述、观察结果和推断分开记录。

## 验收

`python scripts/verify_profile.py <文件> --type profile|progress|project|assessment|service`，检查必备字段、L0–L4 等级、证据与事实/观察/推断区分。示例：[examples/sample-progress.md](../examples/sample-progress.md)、[examples/sample-project-brief.md](../examples/sample-project-brief.md)。
