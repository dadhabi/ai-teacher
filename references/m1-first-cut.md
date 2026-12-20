# M1 第一刀：剪出第一条带字幕的竖屏成片
> 归档：v1.0 实战能力模块 · R3 AI内容创作与短视频
> 定位：模块 5 剪辑实战（原 M1 第一刀）；由 [curriculum-map.md](curriculum-map.md) 与 [module-index.md](module-index.md) 按需加载。
> 验收：verify_mission.py m1


**产出**：一条 15–90 秒、1080×1920 或 720×1280、有人声、有字幕的 mp4。
**验收**：`python scripts/verify_mission.py m1 out.mp4 --srt captions.srt --require-vertical`

## 路线选择（先问学生，别替他选）

| 选项 | 适合谁 | 形式 |
|---|---|---|
| A 用剪辑 skill | 已装齐 M0 的 skill | 让 skill 出剪辑计划，确认后再导出 |
| B 纯 ffmpeg 手剪 | 不想装 skill / 想懂原理 | 下面 4 条命令，照着改路径 |
| C AI 给时间码 + 手动切 | 有剪映 / 剪映专业版 | AI 读完稿给切点，人按时间码拖 |

## 第 1 步：先有 30 秒稿

不给稿就别开剪。让学生写三句：

1. 开头一句钩子（≤ 15 字，不出现「大家好」）
2. 中间一个具体例子或步骤
3. 结尾一句动作（「先收藏，今晚照着改」）

想直接练改稿的，写完跳到 [m2-relay-rewrite.md](m2-relay-rewrite.md)，改完再回来剪。

## 第 2 步：录素材（或找现成素材）

- 手机竖屏拍 30 秒，正对镜头，离麦近一点。
- 已有素材直接跳到第 3 步。
- 记住素材文件名和路径，后面命令要用；路径有空格必须加英文双引号。

## 第 3 步：三条 ffmpeg 命令（路线 B）

**① 切掉头尾**（保留 00:03 到 00:35）

```bash
ffmpeg -ss 00:00:03 -to 00:00:35 -i raw.mp4 -c copy cut.mp4
```

`-c copy` 不重编码，秒出；切点会吸附到最近关键帧，差半秒正常。

**② 横屏改竖屏（中心裁切）+ 烧字幕**

```bash
ffmpeg -i cut.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,subtitles=captions.srt" -c:v libx264 -crf 19 -c:a aac -b:a 128k out.mp4
```

Windows 的 subtitles 过滤器路径必须转义成 `subtitles='C\:/Users/你/videos/captions.srt'`；最省事的做法是 `cd` 到素材目录用相对路径。

**③ 还没字幕？先出一版无字幕成片**

```bash
ffmpeg -i cut.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:v libx264 -crf 19 -c:a aac -b:a 128k out.mp4
```

字幕文件 `captions.srt` 格式（存成 UTF-8，注意空行）：

```srt
1
00:00:00,000 --> 00:00:02,500
为什么你剪的视频没人看完

2
00:00:02,600 --> 00:00:06,000
因为开头三秒就劝退了
```

## 第 4 步：导出参数为什么这么定

| 参数 | 值 | 原因 |
|---|---|---|
| 编码 | libx264 | 平台通吃 |
| 质量 | crf 18–20 | 越小越清晰，18 够用 |
| 帧率 | 30 | 竖屏平台默认 |
| 分辨率 | 1080×1920 | 竖屏满格；720×1280 也能过验收 |
| 音频 | aac 128k | 口播够用 |
| 快启 | `-movflags +faststart` | 网页边下边播 |

加 `-movflags +faststart` 放在输出文件前即可。

## 第 5 步：验收

```bash
python scripts/verify_mission.py m1 out.mp4 --srt captions.srt --require-vertical
```

全部 `[PASS]` 才过关。常见 FAIL：

- `时长 7.8 秒`：素材太短，回去检查剪切时间点
- `没有音频流`：源素材没录到声音或用了 `-an`
- `短边 480`：分辨率不够，检查 `scale` 写没写
- `字幕文件有效 0 条`：srt 时间轴格式不对，检查逗号和小数位

## 第 6 步：复述检验（必须做）

合上命令，让学生用三句话说出：切了哪几秒、字幕怎么烧进去的、成片为什么是竖屏。
说不清就重做这一步，不急着进 M2。
