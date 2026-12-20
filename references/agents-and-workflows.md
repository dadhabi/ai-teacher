# 智能体与工作流（R4）

## 设计前先问

- 任务是否重复且规则相对稳定？
- 输入是否可获得且有权限？
- 输出是否可定义并可验收？
- 错误的成本是什么？
- 哪些步骤必须由人确认？

## 工作流设计卡

```yaml
workflow:
  name: ""
  trigger: ""
  inputs: []
  steps: []
  tools: []
  outputs: []
  human_checkpoints: []
  failure_modes: []
  fallback: ""
  evaluation_cases: []
  data_policy: ""
```

## 可靠性要求

- 工具权限最小化；
- 输入做校验；
- 输出做结构和事实检查；
- 关键操作设置人工确认；
- 失败时停止或回退，不伪装成功；
- 记录版本、日志、成本和异常；
- 用真实代表性样本建立评估集。

## 智能体边界

不要为了“智能体”而智能体化。若固定流程、模板或普通自动化更可靠、更便宜，应优先采用简单方案。

## 与实战模块的衔接

需要多角色审稿或流程编排的提示词见 [prompts/content-review-panel.md](../prompts/content-review-panel.md)；旧版四棒接力的输出契约（VERDICT / P0 / P1 / P2 / REWRITE / CHANGELOG）见 [m2-relay-rewrite.md](m2-relay-rewrite.md)，可作为评估集设计的参考，但不再强制套用。
