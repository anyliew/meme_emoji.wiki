# 🧩 版本兼容说明（含 Rust 版说明）

本页说明 `meme_emoji` 对 `meme_generator` 的版本要求，以及**为什么本仓库不能用于 Rust 版**。

## 一句话结论

> [!WARNING]
> **本仓库的内容不支持 Rust 版 meme-generator。**
>
> 使用 Rust 版（[meme-generator-rs](https://github.com/MemeCrafters/meme-generator-rs)）的用户请移步
> [**anyliew/meme-emoji**](https://github.com/anyliew/meme-emoji) —— 本项目表情的 Rust 镜像移植仓库。

## 支持的依赖版本

| 依赖库 | 最高兼容版本 | 说明 |
| --- | --- | --- |
| `meme_generator` | `0.1.14` | 0.2.0 起是 Rust 版的 Python Binding，API 与 0.1.x 不兼容 |
| `nonebot-plugin-memes` | `0.7.12` | 与上述内核版本配套 |

> [!IMPORTANT]
> 为确保功能正常运行，**请勿使用高于上表的依赖库版本**。

## 为什么不支持 Rust 版

| 维度 | Python 版（`meme_generator` 0.1.x） | Rust 版（`meme-generator-rs`） |
| --- | --- | --- |
| 表情定义方式 | Python 源码：`emoji/<key>/__init__.py` | Rust 源码：`src/memes/<key>.rs` |
| 入口 | `add_meme("key", func, ...)` | `#[meme(...)]` 宏 + `impl Meme` 转译层 |
| 图像库 | `pil_utils` / `Pillow` | `image` / `tiny-skia` 等 |
| 调用方式 | `pip install` 后 `meme` 命令 / Python API | 编译为二进制或 `.dll`/`.so` 动态库 |
| 表情复用 | 放入 `meme_dirs` 即可自动加载 | 需要**逐个重写**后静态编译进库 |

关键点：**两边的表情是两套代码，不是同一份资源的两种加载方式。** Python 表情目录无法被 Rust 版识别，
反过来 Rust 表情也无法被 Python 版加载。

因此本仓库的 `emoji/*/__init__.py` 对 Rust 版完全无效，必须使用已移植好的
[meme-emoji](https://github.com/anyliew/meme-emoji)。该仓库持续跟进本仓库的表情，但**覆盖度可能略有滞后**，
具体以对方 `resources/images` 与 `src/memes` 的现状为准。

## 如何确认当前版本

```bash
# 通用
python -c "import meme_generator; print(meme_generator.__version__)"

# 也可用 pip 查询
pip show meme_generator | grep -i version     # Linux / macOS
pip show meme_generator | findstr /i version  # Windows
```

期望输出：`0.1.14`

## 版本调整（降级）

### 通用 / meme-generator 直接使用

```bash
pip install "meme_generator==0.1.14"
```

### NoneBot 用户

插件与内核必须**同时**降级，否则会出现"插件已装好但表情全部加载失败"：

```bash
pip install "nonebot-plugin-memes==0.7.12" "meme_generator==0.1.14"
```

并在 NoneBot 项目根目录的 `pyproject.toml` 中启用插件：

```toml
[tool.nonebot]
plugins = ["nonebot_plugin_memes"]
```

### 强制回滚（已装错版本时）

```bash
pip install "meme_generator==0.1.14" --force-reinstall
```

## 版本不匹配的典型症状

| 现象 | 说明 |
| --- | --- |
| `meme: command not found` | 装到了 0.2.0+（Rust Binding 不含 CLI） |
| `ImportError: cannot import name 'add_meme'` | 内核 API 已变化，版本过高 |
| 表情列表为空 / 只有内置表情 | 表情目录因 API 不兼容被跳过，开 `log_level = "DEBUG"` 可看到原因 |
| `TextOverLength` / `Text is too long` 大量出现 | 字体缺失，也可能叠加版本问题，先装字体再验证 |
| NoneBot 启动报插件加载失败 | `nonebot-plugin-memes` 与内核版本不配套 |

## 相关页面

- 安装部署：[Install-Linux](Install-Linux) · [Install-Windows](Install-Windows) · [Install-Docker](Install-Docker)
- 配置项：[Configuration](Configuration)
- 出错排查：[FAQ](FAQ)
