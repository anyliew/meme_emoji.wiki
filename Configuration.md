# ⚙️ 配置文件

`meme_generator` 通过一个 `config.toml` 控制加载哪些表情、gif 体积上限、web server 端口等。

## 配置文件位置

| 系统 | 路径 |
| --- | --- |
| 🪟 Windows | `C:\Users\<用户名>\AppData\Roaming\meme_generator\config.toml` |
| 🐧 Linux | `~/.config/meme_generator/config.toml`（root 用户即 `/root/.config/...`） |
| 🍎 macOS | `~/Library/Application Support/meme_generator/config.toml` |

> [!IMPORTANT]
> - 首次 `import meme_generator` 时会自动创建一个**空文件**；目录不存在时需手动 `mkdir` 后再创建
> - 空文件是合法的，此时全部使用默认值
> - 修改配置后必须**重启**调用方进程才会生效

快速打开：

```powershell
# Windows PowerShell
notepad "$env:APPDATA\meme_generator\config.toml"
```

```bash
# Linux
nano ~/.config/meme_generator/config.toml
```

## 最小可用配置（接入本仓库）

只需要这一段，就能加载 `meme_emoji`：

```toml
[meme]
load_builtin_memes = true                  # 是否加载内核内置表情
meme_dirs = ["/opt/meme_emoji/emoji"]      # 本仓库表情目录（绝对路径）
```

> [!WARNING]
> Windows 下务必用**正斜杠**：`meme_dirs = ["C:/meme_emoji/emoji"]`。
> 反斜杠在 TOML 中是转义符，写成 `"C:\meme_emoji\emoji"` 会解析报错。

## 完整配置项

### `[meme]` 表情加载

| 配置项 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `load_builtin_memes` | bool | `true` | 是否加载内核内置表情。设为 `false` 则只用 `meme_dirs` 里的表情 |
| `meme_dirs` | list[str] | `[]` | 额外表情目录列表，填**绝对路径**。可写多个，逗号分隔 |
| `meme_disabled_list` | list[str] | `[]` | 禁用的表情 `key` 列表，见下方说明 |

```toml
[meme]
load_builtin_memes = true
meme_dirs = [
  "/opt/meme_emoji/emoji",
  "/opt/other_emoji/emoji",
]
meme_disabled_list = ["nvidia_news", "petpet"]
```

`meme_disabled_list` 里填的是表情的 **key**（目录名），不是关键词。
查 key 的两种方式：

```bash
meme list | grep -i 新闻        # 从关键词反查
ls /opt/meme_emoji/emoji        # 直接看目录名
```

### `[resource]` 内置表情图片下载源

| 配置项 | 类型 | 说明 |
| --- | --- | --- |
| `resource_urls` | list[str] | 下载内置表情图片时依次尝试的资源站，选最快的 |
| `resource_url` | str \| null | 单个资源站，优先级高于 `resource_urls` |

> [!TIP]
> **使用本仓库时通常不需要关心这一段**：本仓库的图片随 Git 一起拉取，不存在"下载图片"这一步。
> 只有当你也使用内核内置表情（`load_builtin_memes = true`）且用 pip 安装、需要 `meme download` 时才相关。

### `[gif]` 动图限制

| 配置项 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `gif_max_size` | float | `10.0` | 生成的 gif 体积上限，单位 MB |
| `gif_max_frames` | int | `100` | 生成的 gif 帧数上限 |

超过限制时不会报错，而是**自动降级**：体积超限先按 `gif_max_frames` 减帧，帧数已在上限内则缩小画布尺寸；
帧数本身超过 `gif_max_frames` 会直接截断。追求画质时按需调大：

```toml
[gif]
gif_max_size = 20.0
gif_max_frames = 200
```

### `[translate]` 百度翻译

仅个别表情（如 `dianzhongdian`）需要机器翻译。

| 配置项 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `baidu_trans_appid` | str | `""` | 百度翻译 APP ID |
| `baidu_trans_apikey` | str | `""` | 百度翻译密钥 |

申请地址：<http://api.fanyi.baidu.com>（通用翻译 → 开发者信息）

### `[server]` Web Server

| 配置项 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `host` | str | `127.0.0.1` | 监听地址。需要外部访问时改 `0.0.0.0` |
| `port` | int | `2233` | 监听端口 |

### `[log]` 日志

| 配置项 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `log_level` | str \| int | `INFO` | 日志等级：`DEBUG` / `INFO` / `WARNING` / `ERROR` |

排查表情加载问题时临时改成 `DEBUG`：

```toml
[log]
log_level = "DEBUG"
```

## 一份完整的示例配置

```toml
[meme]
load_builtin_memes = true
meme_dirs = ["/opt/meme_emoji/emoji"]
meme_disabled_list = []

[resource]
resource_urls = [
  "https://raw.githubusercontent.com/MemeCrafters/meme-generator/",
  "https://cdn.jsdelivr.net/gh/MemeCrafters/meme-generator@",
  "https://raw.gitmirror.com/MemeCrafters/meme-generator/",
]

[gif]
gif_max_size = 10.0
gif_max_frames = 100

[translate]
baidu_trans_appid = ""
baidu_trans_apikey = ""

[server]
host = "127.0.0.1"
port = 2233

[log]
log_level = "INFO"
```

## 配置是否生效？

```bash
# 确认表情总数
meme list | wc -l

# 确认某个被禁用的表情是否已消失
meme info nvidia_news     # 禁用后应提示「不存在」
```

也可以直接用 Python 读取运行时配置：

```bash
python -c "from meme_generator.config import meme_config; print(meme_config.meme.meme_dirs)"
```

## 相关页面

- 安装部署：[Install-Linux](Install-Linux) · [Install-Windows](Install-Windows) · [Install-Docker](Install-Docker)
- 使用方法：[Usage-CLI](Usage-CLI) · [Usage-Bot](Usage-Bot)
- 出错排查：[FAQ](FAQ)
