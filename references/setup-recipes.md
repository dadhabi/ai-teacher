# 各系统安装速查
> 归档：v1.0 实战能力模块 · R1 AI基础认知与通用应用
> 定位：各系统安装速查与国内镜像；由 [curriculum-map.md](curriculum-map.md) 与 [module-index.md](module-index.md) 按需加载。
> 验收：install_deps.py


`install_deps.py` 跑不通时照这里手动装。原则：一律走官方源或系统包管理器，装完重开终端。

## Windows

| 工具 | winget | 其他 |
|---|---|---|
| Python | `winget install -e --id Python.Python.3.12` | python.org 下载，勾 Add to PATH |
| git | `winget install -e --id Git.Git` | git-scm.com 下载 |
| ffmpeg | `winget install -e --id Gyan.FFmpeg` | gyan.dev 下 full 包，解压后把 `bin` 加进 PATH |
| Node LTS | `winget install -e --id OpenJS.NodeJS.LTS` | nodejs.org 下载 LTS |

- ffmpeg 手动版：解压到 `C:\ffmpeg`，把 `C:\ffmpeg\bin` 加进「系统环境变量 Path」，验证 `ffmpeg -version` 与 `ffprobe -version`。
- 执行策略拦脚本：改用 Git Bash；或 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`。
- npm 慢：`npm config set registry https://registry.npmmirror.com`

## macOS

```bash
xcode-select --install        # git
brew install ffmpeg node      # 没 brew 先装 brew.sh
```

## Linux（Debian / Ubuntu）

```bash
sudo apt update
sudo apt install -y git ffmpeg python3 python3-pip
# Node 22：用 NodeSource 或 nvm，不用发行版自带的老版本
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
```

## pip / npm 国内镜像

```bash
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
npm config set registry https://registry.npmmirror.com
```

本 skill 的脚本只用标准库，不需要 pip 装任何东西。
