# 排错手册
> 归档：v1.0 实战能力模块 · 全局
> 定位：命令与脚本报错对照；由 [curriculum-map.md](curriculum-map.md) 与 [module-index.md](module-index.md) 按需加载。
> 验收：无


一次只排一个原因。先让学生贴完整报错（含命令行），再对照本表。

## 环境与安装

| 报错 / 现象 | 原因 | 修法 |
|---|---|---|
| `python: command not found` / `'python' 不是内部或外部命令` | 没装或没进 PATH | Windows 试 `py -3`；没有就装 Python 并勾 Add to PATH |
| `git: command not found` | 没装 | M0 第 2 步；装完重开终端 |
| `'ffmpeg' 不是内部或外部命令` | 没装或 PATH 没配 | `winget install -e --id Gyan.FFmpeg`；手动版把 `bin` 目录加入 Path，重开终端 |
| `ffmpeg` 能用，`ffprobe` 不行 | PATH 只指到单个 exe | 改成指到 `...\ffmpeg\bin` 整个目录 |
| `npx` 报错或装 skill 失败 | Node 低于 22.20，或网络 | 升 Node LTS；`npm config set registry https://registry.npmmirror.com`；或手动复制 skill 文件夹 |
| PowerShell 报「禁止运行脚本」 | 执行策略 | 换 Git Bash 执行；或 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `doctor.py` 中文乱码 | 终端编码 | 用 `python -X utf8 scripts/doctor.py`，或改用 Git Bash / Windows Terminal |

## ffmpeg 剪辑

| 报错 / 现象 | 原因 | 修法 |
|---|---|---|
| `No such file or directory` | 路径错、有空格没引号 | 路径两边加英文双引号；或把文件拖进终端自动补路径 |
| `Invalid data found when processing input` | 文件损坏或不是视频 | `ffprobe 文件名` 看能不能读出流；换文件 |
| `No such filter: subtitles` | 精简版 ffmpeg 没带 libass | 换 gyan.dev 的 full 版（不要 essentials 以外的裁剪包） |
| 烧字幕报 `Unable to open ... captions.srt` | Windows 路径转义错 | `subtitles='C\:/路径/captions.srt'`；或 `cd` 到素材目录用文件名 |
| 字幕中文变方块 / 乱码 | 字体缺、srt 编码不是 UTF-8 | srt 另存为 UTF-8；字体加 `force_style='FontName=Microsoft YaHei'` |
| 成片没声音 | 源素材没音轨或写了 `-an` | `ffprobe` 看有没有 audio 流；重录或换素材 |
| 剪切点不准，差半秒 | `-c copy` 吸附关键帧 | 正常；要精确就重编码：去掉 `-c copy`，加 `-crf 19` |
| 竖屏被拉变形 | 只 `scale` 没 `crop` | 用 `crop=ih*9/16:ih,scale=1080:1920` |
| 输出文件 0 字节 | 命令中途报错中断 | 往上翻第一条红色报错，按上面对应行处理 |

## 验收脚本

| 现象 | 原因 | 修法 |
|---|---|---|
| `verify_mission.py m1` 报找不到 ffprobe | PATH 问题 | 见上；或 `--ffprobe "C:/ffmpeg/bin/ffprobe.exe"` |
| m2 报「识别到 0 棒」 | 记录里没写 `## Round 1` 标题 | 按 [m2-relay-rewrite.md](m2-relay-rewrite.md) 的记录格式重排 |
| m3 标题过长 | 超过 28 字 | 砍到 20 字内，把信息挪到封面或正文 |
| m4 数据表不够 | 少于 2 行记录 | 至少记 T+2h 和 T+24h 两个时间点 |

## 学习过程

| 现象 | 处理 |
|---|---|
| 学生照抄命令，一问三不知 | 回到 M1 第 6 步复述检验，不推进 |
| 学生跳步想直接学洗稿 | 允许，但先让他写出 150 字初稿，没有初稿不接力 |
| 学生说「你直接帮我做完」 | 给一次选择：只看结果 / 跟着做一遍；选了看结果就一次性给完并注明「下次试着自己按一遍」 |
| 学生卡在同一步超过 15 分钟 | 直接给第 3 级答案并解释，记进进度文件卡点记录 |
