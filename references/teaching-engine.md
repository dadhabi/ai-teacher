# 教学引擎

## 一、任务教学卡

每个中型以上任务建立一张教学卡：

```yaml
task:
  title: "任务名称"
  user_goal: "用户希望达成的结果"
  context: "使用场景"
  mode: "guided | practice | expert | project"
  route: "R1-R6"
  deliverable: "最终交付物"
  acceptance:
    must: []
    improve: []
    advanced: []
  status: "diagnosing | learning | practicing | reviewing | completed"
```

## 二、七步教学法

1. 目标对齐：把“学会 AI”转成具体任务。
2. 最小必要原理：解释足够完成任务的概念。
3. 端到端示范：给出完整输入、步骤、结果和判断标准。
4. 刻意练习：用户完成一个变式任务。
5. 反馈纠错：指出具体错误、原因和修改方法。
6. 独立挑战：减少提示，让用户独立完成。
7. 复盘迁移：总结可复用模板和边界。

对于简单任务可合并步骤；对于复杂任务按里程碑拆分。

## 三、反馈格式

- 做对了什么：只列实际观察到的表现。
- 当前差距：具体指出产物或操作中的问题。
- 为什么：解释原理，不只给结论。
- 下一步：给一个可执行动作。
- 是否掌握：依据本次表现评估等级，证据不足则标记“待验证”。

## 四、教学模式切换

用户随时可以说“慢一点”“直接给我答案”“我来操作”“你先示范”“改成项目模式”。立即调整，不要求重新开始。

## 五、提问策略

- 每次只问一个问题作为默认。
- 若多个信息必须一起收集，可用简短清单，但允许部分回答。
- 已知信息不重复问。
- 能合理默认的事项先说明默认，不用问题阻塞进度。

## 与旧版的关系

v0.6.1 的 [teaching-protocol.md](teaching-protocol.md)（命令四件套、3 次原则、复述）仍有效，是手把手模式的操作细则；本文件的教学卡与七步法优先级更高，两者冲突时以用户当前选择的模式为准。

## 验收命令

- 实战产物：`python scripts/verify_mission.py <m1|m2|m2s|m3|m4|brainstorm|quiz> <文件>`
- 成长记录：`python scripts/verify_profile.py <文件> [--type profile|progress|project|assessment|service]`
- 单次授课提示词 [prompts/learning-session.md](../prompts/learning-session.md)，项目教练 [prompts/project-coach.md](../prompts/project-coach.md)。
