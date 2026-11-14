# 🐧 Linux 系统使用教程

本页以 **Debian / Ubuntu** 为主线，讲解如何在 Linux 服务器上安装 `meme_generator` 并加载 `meme_emoji` 表情包。

> [!NOTE]
> 命令默认以 `root` 执行，路径统一放在 `/opt/meme_emoji`。非 root 用户请自行替换路径，并在需要时加 `sudo`。

## 0. 前置检查

| 检查项 | 命令 | 要求 |
| --- | --- | --- |
| Python 版本 | `python3 -V` | ≥ 3.9（推荐 3.10 ~ 3.12，3.13 部分依赖轮子不全） |
| pip 是否可用 | `python3 -m pip -V` | 有输出即可 |
| git 是否安装 | `git --version` | 用于拉取与更新仓库 |
| 磁盘空间 | `df -h /opt` | ≥ 1.5 GB（仓库图片资源约 1 GB） |

缺失时先补齐：

```bash
# Debian / Ubuntu
apt update
apt install -y python3 python3-pip python3-venv git

# CentOS / Rocky / AlmaLinux
dnf install -y python3 python3-pip git
```

## 1. 安装 meme_generator

> [!WARNING]
> 必须锁定 `0.1.14`。`0.2.0` 起是 Rust 版（meme-generator-rs）的 Python Binding，API 不兼容，本仓库表情会全部加载失败。

```bash
python3 -m pip install "meme_generator==0.1.14"
```

国内网络慢可加镜像：

```bash
python3 -m pip install "meme_generator==0.1.14" \
  -i https://pypi.tuna.tsinghua.edu.cn/simple
```

验证：

```bash
python3 -c "import meme_generator; print(meme_generator.__version__)"
# 期望输出：0.1.14
```

### 可选：使用虚拟环境（推荐）

避免污染系统 Python，也方便回滚版本：

```bash
python3 -m venv /opt/meme-venv
source /opt/meme-venv/bin/activate
python3 -m pip install -U pip
python3 -m pip install "meme_generator==0.1.14"
```

后续所有命令都需先 `source /opt/meme-venv/bin/activate`。

## 2. 下载本仓库

```bash
git clone https://github.com/anyliew/meme_emoji /opt/meme_emoji/
```

> [!TIP]
> 国内网络访问 GitHub 不稳定时，可使用加速前缀：
>
> ```bash
> git clone https://ghfast.top/https://github.com/anyliew/meme_emoji /opt/meme_emoji/
> ```

克隆完成后确认目录结构：

```bash
ls /opt/meme_emoji/emoji | head
# 应看到大量表情目录，如 ace_taffy、kurogames_rover_say ...
```

## 3. 安装字体

> [!IMPORTANT]
> 表情中的中文/日文文字依赖系统字体渲染。**字体缺失会导致文字变成方块，或直接抛出 `Text is too long`。**

把 `meme-generator` 仓库的字体装进系统：

```bash
# 1) 新建字体目录
mkdir -p /usr/share/fonts/meme

# 2) 把上游仓库的字体文件复制进去
#    字体清单见 https://github.com/MemeCrafters/meme-generator/tree/main/resources/fonts
cp /path/to/meme-generator/resources/fonts/* /usr/share/fonts/meme/

# 3) 建立字体缓存
fc-cache -fv

# 4) 确认字体已被识别
fc-list | grep -iE "FZ|Noto Sans SC|Consolas" | head
```

同时安装 emoji 彩色字体（部分表情含 emoji 字符）：

```bash
# Debian / Ubuntu
apt install -y fonts-noto-color-emoji
```

常用字体与对应表情：

| 字体 | 文件名 | 相关表情 |
| --- | --- | --- |
| 方正卡通 | `FZKATJW.ttf` | `capoo_say`、`thermometer_gun` |
| 方正像素 14 | `FZXS14.ttf` | `nokia` |
| 方正手迹-青春日记 | `FZSJ-QINGCRJ.ttf` | `psyduck`、`nijika_holdsign` |
| 方正少儿 | `FZSEJW.ttf` | `raise_sign`、`nekoha_holdsign`、`atri_pillow` |
| Noto Sans / Serif SC | `NotoSansSC-Regular.ttf`、`NotoSerifSC-Regular.otf` | `5000choyen` |
| Consolas | `consola.ttf` | `charpic` |
| 庞门正道粗书体 | `庞门正道粗书体.ttf` | `ace_attorney_dialog` |

## 4. 添加配置文件

配置文件位置：

```
/root/.config/meme_generator/config.toml
```

> [!IMPORTANT]
> - 非 root 用户请把 `/root` 换成自己的家目录（`~/.config/meme_generator/config.toml`）
> - `meme_generator` 首次导入时会自动创建一个**空**配置文件；目录不存在时需手动创建
> - `meme_dirs` 必须写**绝对路径**，且指向仓库下的 `emoji` 目录（不是仓库根目录）

```bash
mkdir -p ~/.config/meme_generator
```

最小可用配置：

```toml
[meme]
load_builtin_memes = true                  # 是否加载内核内置表情
meme_dirs = ["/opt/meme_emoji/emoji"]      # 本仓库表情目录
```

完整的可选项（gif 限制、禁用单个表情、web server 端口等）见 [Configuration](Configuration)。

## 5. 验证是否加载成功

```bash
# 方式一：命令行列出全部表情，统计条数
meme list | wc -l
# 期望：430+（随仓库更新变化）

# 方式二：确认某个本仓库表情存在
meme info nvidia_news

# 方式三：直接生成一张预览图（输出到当前目录的 result.png / result.gif）
cd /tmp && meme preview nvidia_news && ls -l result.*
```

若 `meme` 命令不存在，说明脚本目录未进 `PATH`，可改用模块方式：

```bash
python3 -m meme_generator.cli meme info nvidia_news
```

## 6. 日常更新

仓库更新后，表情随 `git pull` 同步，无需重装依赖：

```bash
cd /opt/meme_emoji && git pull
```

> [!CAUTION]
> `git pull` 只更新仓库内容。**如果是 `meme_generator` 内核被升级，必须先确认版本仍是 `0.1.14`**，
> 否则本仓库表情可能因 API 变更而无法加载：
>
> ```bash
> python3 -m pip install "meme_generator==0.1.14" --force-reinstall
> ```
>
> 更新后请重启调用方（机器人 / web server），Python 进程不会热加载表情目录。

## 7. 卸载 / 回滚

```bash
# 移除本仓库
rm -rf /opt/meme_emoji

# 移除内核
python3 -m pip uninstall -y meme_generator

# 回滚到兼容版本
python3 -m pip install "meme_generator==0.1.14" --force-reinstall
```

## 8. 常见问题速查

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `meme: command not found` | 脚本目录不在 `PATH` | 改用 `python3 -m meme_generator.cli meme ...` |
| 表情数量明显偏少 | `meme_dirs` 路径写错，或指到了仓库根目录 | 必须指向 `.../emoji` |
| 文字全是方块 | 系统缺中文字体 | 装字体后执行 `fc-cache -fv` |
| `Text is too long` | 字体度量异常，或文本确实超长 | 先装字体；仍报错说明文字超长 |
| `pip install` 报 `No matching distribution` | Python 版本过高 / 系统过旧 | 换 3.10 ~ 3.12，或先升级 `pip` |
| 拉取仓库超时 | GitHub 网络受限 | 用 `ghfast.top` 前缀或配置代理 |

更多问题见 [FAQ](FAQ)。
