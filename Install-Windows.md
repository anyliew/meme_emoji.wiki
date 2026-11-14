# 🪟 Windows 系统使用教程

本页讲解如何在 Windows 10 / 11 上安装 `meme_generator` 并加载 `meme_emoji` 表情包。

> [!NOTE]
> 命令默认在 **PowerShell** 中执行，演示路径统一放在 `C:\meme_emoji`。其他盘符/目录请自行替换。

## 0. 前置检查

打开 PowerShell（`Win + R` → 输入 `powershell` → 回车），逐条确认：

| 检查项 | 命令 | 要求 |
| --- | --- | --- |
| Python 版本 | `python --version` | ≥ 3.9（推荐 3.10 ~ 3.12） |
| pip 是否可用 | `pip --version` | 有输出即可 |
| git 是否安装 | `git --version` | 用于拉取与更新仓库 |

> [!WARNING]
> 如果执行 `python` 后**弹出了 Microsoft Store**，说明系统里只有应用商店的占位别名，
> 需要在「设置 → 应用 → 高级应用设置 → 应用执行别名」中关闭 `python.exe` / `python3.exe` 别名，
> 或改用 `py -3` 调用已安装的 Python。

缺失时补充安装：

- **Python**：官网 <https://www.python.org/downloads/> 下载 3.10 ~ 3.12 安装包，
  安装向导第一屏务必勾选 **Add python.exe to PATH**
- **Git**：官网 <https://git-scm.com/download/win> 下载安装，全程默认选项即可

## 1. 安装 meme_generator

> [!WARNING]
> 必须锁定 `0.1.14`。`0.2.0` 起是 Rust 版（meme-generator-rs）的 Python Binding，API 不兼容，
> 本仓库表情会全部加载失败。

```powershell
pip install "meme_generator==0.1.14"
```

国内网络慢可加镜像：

```powershell
pip install "meme_generator==0.1.14" -i https://pypi.tuna.tsinghua.edu.cn/simple
```

验证：

```powershell
python -c "import meme_generator; print(meme_generator.__version__)"
# 期望输出：0.1.14
```

### 可选：使用虚拟环境（推荐）

```powershell
python -m venv C:\meme-venv
C:\meme-venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install "meme_generator==0.1.14"
```

> [!TIP]
> 若提示 `无法加载文件 ...Activate.ps1，因为在此系统上禁止运行脚本`，先执行一次：
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

## 2. 下载本仓库

```powershell
git clone https://github.com/anyliew/meme_emoji C:\meme_emoji
```

> [!TIP]
> 国内网络访问 GitHub 不稳定时，可使用加速前缀：
>
> ```powershell
> git clone https://ghfast.top/https://github.com/anyliew/meme_emoji C:\meme_emoji
> ```

确认目录结构：

```powershell
Get-ChildItem C:\meme_emoji\emoji | Select-Object -First 10
# 应看到大量表情目录，如 ace_taffy、kurogames_rover_say ...
```

## 3. 安装字体

> [!IMPORTANT]
> 表情中的中文/日文文字依赖系统字体渲染。**字体缺失会导致文字变成方块，或直接抛出 `Text is too long`。**

需要把上游仓库的字体装进系统：

1. 下载字体文件：<https://github.com/MemeCrafters/meme-generator/tree/main/resources/fonts>
2. 逐个**双击 → 安装**，或全选后右键 → **安装**
3. 也可直接复制到系统字体目录（需管理员权限）：

```powershell
Copy-Item .\fonts\*.ttf C:\Windows\Fonts\
Copy-Item .\fonts\*.otf C:\Windows\Fonts\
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
C:\Users\<你的用户名>\AppData\Roaming\meme_generator\config.toml
```

> [!IMPORTANT]
> - 把 `<你的用户名>` 换成实际的账户名（示例中的 `Administrator` 仅作演示）
> - 快速跳转：`Win + R` → 输入 `%APPDATA%\meme_generator` → 回车
> - `meme_generator` 首次导入时会自动创建一个**空**配置文件；目录不存在时需手动创建
> - `meme_dirs` 必须写**绝对路径**，且指向仓库下的 `emoji` 目录（不是仓库根目录）
> - **路径统一用正斜杠 `/`**。TOML 中反斜杠是转义符，写成 `"C:\meme_emoji"` 会解析失败

```powershell
mkdir "$env:APPDATA\meme_generator" -Force
notepad "$env:APPDATA\meme_generator\config.toml"
```

最小可用配置：

```toml
[meme]
load_builtin_memes = true                  # 是否加载内核内置表情
meme_dirs = ["C:/meme_emoji/emoji"]        # 本仓库表情目录（正斜杠）
```

完整的可选项（gif 限制、禁用单个表情、web server 端口等）见 [Configuration](Configuration)。

## 5. 验证是否加载成功

```powershell
# 方式一：列出全部表情并统计条数
(meme list).Count
# 期望：430+（随仓库更新变化）

# 方式二：确认某个本仓库表情存在
meme info nvidia_news

# 方式三：生成预览图（输出到当前目录的 result.png / result.gif）
cd $env:TEMP
meme preview nvidia_news
Get-ChildItem result.*
```

若 `meme` 命令不存在，说明 Scripts 目录未进 `PATH`，可改用模块方式：

```powershell
python -m meme_generator.cli meme info nvidia_news
```

## 6. 日常更新

```powershell
cd C:\meme_emoji
git pull
```

> [!CAUTION]
> `git pull` 只更新仓库内容。**如果是 `meme_generator` 内核被升级，必须先确认版本仍是 `0.1.14`**，
> 否则本仓库表情可能因 API 变更而无法加载：
>
> ```powershell
> pip install "meme_generator==0.1.14" --force-reinstall
> ```
>
> 更新后请重启调用方（机器人 / web server），Python 进程不会热加载表情目录。

## 7. 卸载 / 回滚

```powershell
# 移除本仓库
Remove-Item -Recurse -Force C:\meme_emoji

# 移除内核
pip uninstall -y meme_generator

# 回滚到兼容版本
pip install "meme_generator==0.1.14" --force-reinstall
```

## 8. 常见问题速查

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 输入 `python` 弹出应用商店 | 应用执行别名劫持 | 关闭别名，或用 `py -3` |
| `meme: 无法将...识别为 cmdlet` | Scripts 目录不在 `PATH` | 用 `python -m meme_generator.cli meme ...` |
| `Activate.ps1 禁止运行脚本` | PowerShell 执行策略 | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| 配置读取失败 / 表情全不加载 | TOML 里用了反斜杠路径 | 改成正斜杠 `C:/meme_emoji/emoji` |
| 表情数量明显偏少 | `meme_dirs` 指到了仓库根目录 | 必须指向 `...\emoji` |
| 文字全是方块 | 系统缺中文字体 | 安装字体后**重启终端** |
| 中文输出乱码 | 控制台代码页非 UTF-8 | 先执行 `chcp 65001` |
| 拉取仓库超时 | GitHub 网络受限 | 用 `ghfast.top` 前缀或配置代理 |

更多问题见 [FAQ](FAQ)。
