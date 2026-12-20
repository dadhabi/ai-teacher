# 装哪些 skill：按槽位挑，不按名字囤
> 归档：v1.0 实战能力模块 · R1 AI基础认知与通用应用
> 定位：工具与 skill 选型槽位；由 [curriculum-map.md](curriculum-map.md) 与 [module-index.md](module-index.md) 按需加载。
> 验收：doctor.py


原则：**一个槽位装一个，装完立刻用一次**。囤十个 skill 不会让片子变好，只会让 AI 每次都挑错工具。

## 五个槽位

| 槽位 | 解决什么 | 搜索关键词 | M 几用 |
|---|---|---|---|
| 剪辑执行 | 切、拼、变速、调色、竖屏重构、导出 | `ffmpeg` `video edit` `口播 剪辑` | M1 |
| 字幕 | 转录、断句、改错字、烧录 | `subtitle` `字幕` `transcribe` | M1 |
| 文案改写 | 改稿、审稿、洗稿、标题钩子 | `copywriting` `文案` `rewrite` | M2 / M3 |
| 合规审稿 | 违禁词、绝对化用语、平台规则 | `compliance` `敏感词` `违禁词` | M2 / M3 |
| 封面 | 封面字、版式、出图 | `cover` `封面` | M3 |

## 怎么找

```bash
npx skills find "口播 剪辑"
npx skills find subtitle
```

或到 skills.sh 搜关键词，看星标、最近更新时间、SKILL.md 里的 description 写得清不清楚。

## 判断一个 skill 值不值得装（5 条）

1. `description` 写清了**何时触发**，不只是「一个很棒的技能」。
2. `SKILL.md` 正文不超过几百行，细节挪进 `references/`（渐进披露）。
3. 带 `scripts/` 并且能跑验收，不靠 AI 口头保证「已完成」。
4. 不要求你把 API key、账号密码贴进对话。
5. 近期有维护记录，issue 有人回。

5 条里中了 3 条以下，跳过。

## 安装命令模板

```bash
# 装一个仓库里的指定 skill，装到用户级，默认 agent 自动识别
npx skills add <owner>/<repo> --skill <skill-name> -g -y

# 指定客户端 + 安装到当前项目
npx skills add <owner>/<repo> --skill <skill-name> -a claude-code -y

# 看装了哪些
npx skills list
```

Node 低于 22.20 时 `npx skills` 装不上，改手动复制：把 skill 文件夹放进 `~/.claude/skills/<name>/`（或对应客户端的目录），确认 `<name>/SKILL.md` 存在。

## 已在本机或技能市场见到的现成组合（示例，装前先搜确认来源）

| 槽位 | 可搜的名字 / 系列 | 备注 |
|---|---|---|
| 剪辑执行 | `ffmpeg-skill` | 覆盖剪切/拼接/变速/字幕/响度，自带脚本 |
| 口播全流程 | 「剪口播」系列（chengfeng-cut / chengfeng-subtitle / chengfeng-export） | 转录→删词→字幕→导出，分段交付 |
| 字幕 / 洗稿 | `jianying-subtitle`、`koubo-jingjian` | 剪映草稿方向 |
| 合规 | `copy-compliance` | 违禁词清单 + 谐音替换 |
| 封面 | `ai-cover` / `video-cover` | 四字封面方向 |

示例只说明「这个槽位长什么样」，不是必装清单；同名 skill 可能有多个作者，装前用 `npx skills find` 核对仓库。

## 老师要做的检查

学生装完一个，让他回答三句话：

1. 这个 skill 什么时候会触发？
2. 它最后交给你什么文件？
3. 它自己怎么证明做对了？

三问答不上来，说明装的是黑盒，换掉或先用 M1 的纯 ffmpeg 路线。
