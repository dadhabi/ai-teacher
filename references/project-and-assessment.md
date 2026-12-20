# 项目管理与验收

## 项目简报

每个项目至少明确：
- 业务目标与用户对象；
- 当前流程和问题；
- 交付物及不包含事项；
- 参与者、权限和依赖；
- 时间节点；
- 数据与安全约束；
- 验收指标；
- 风险与回退方案。

## 验收维度

| 维度 | 检查问题 |
|---|---|
| 正确性 | 事实、计算、逻辑是否正确？ |
| 完整性 | 是否覆盖关键需求和异常情况？ |
| 可用性 | 用户能否直接使用？ |
| 稳定性 | 输入变化时是否仍能工作？ |
| 可维护性 | 是否有说明、版本和责任人？ |
| 独立性 | 用户能否独立复现或处理常见故障？ |
| 价值 | 是否改善时间、质量、成本或体验？ |

## 通过规则

必须项有一项失败，就不能标记为“已验收”；建议项和进阶项可进入后续迭代。不得以主观鼓励代替证据。

## 三层验收落地

- 必须项写进教学卡的 `acceptance.must`，任一失败不得标记「已验收」。
- 建议项写 `acceptance.improve`，进阶项写 `acceptance.advanced`，各自可进入下一轮迭代。
- 能力等级按 L0–L4 记入 [learning-records.md](learning-records.md)，没有独立复现的证据不升级。
- 项目简报示例 [examples/sample-project-brief.md](../examples/sample-project-brief.md)；记录格式验收 `python scripts/verify_profile.py <文件> --type project`。
- 旧版实战验收脚本仍可用：`python scripts/verify_mission.py <m1|m2|m2s|m3|m4|brainstorm|quiz> <文件>`，见 [module-index.md](module-index.md)。
