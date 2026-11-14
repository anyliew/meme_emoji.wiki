<div align="center">

<img src="./picture/logo.png" width="180" alt="meme_emoji" />

# meme_emoji Wiki

**基于 [meme-generator](https://github.com/MemeCrafters/meme-generator) 的表情包扩展仓库**

中文文档 · 安装部署 · 配置详解 · 使用示例 · 排错手册

</div>

---

## 这是什么

`meme_emoji` 是一个**纯表情素材仓库**：每个表情以独立目录存在（`emoji/<key>/__init__.py` + `images/`），
只要在上游 `meme-generator` 的配置里把 `meme_dirs` 指向本仓库的 `emoji` 目录，就能直接使用全部表情，
**不需要修改上游任何代码**。

<img src="./picture/meme_emoji.jpg" alt="搭配演示架构图（仅供参考）" />

> [!WARNING]
> 本仓库为 **Python 版**扩展，**不支持 Rust 版 meme-generator**。
> Rust 用户请移步 [anyliew/meme-emoji](https://github.com/anyliew/meme-emoji)。
> 原因与版本对照见 [Compatibility](Compatibility)。

## 快速开始

```bash
# 1) 安装内核（版本必须锁定）
pip install "meme_generator==0.1.14"

# 2) 拉取本仓库
git clone https://github.com/anyliew/meme_emoji

# 3) 在 config.toml 里挂载表情目录
#    [meme]
#    meme_dirs = ["/opt/meme_emoji/emoji"]
```

三步之后执行 `meme list`，能看到 430+ 个表情即为成功。详细步骤见下方对应教程。

## 📚 文档地图

### 安装部署

| 页面 | 内容 |
| --- | --- |
| [Install-Linux](Install-Linux) | Linux（Debian/Ubuntu）从零部署，含字体、验证、卸载 |
| [Install-Windows](Install-Windows) | Windows 10/11 部署，含 PowerShell 常见坑 |
| [Install-Docker](Install-Docker) | 容器化部署与环境变量、目录挂载 |

### 配置与使用

| 页面 | 内容 |
| --- | --- |
| [Configuration](Configuration) | `config.toml` 全部配置项解析与示例 |
| [Usage-CLI](Usage-CLI) | `meme` 命令行的 list / info / preview / generate / run |
| [Usage-Bot](Usage-Bot) | 接入 NoneBot2，以及 HTTP API 调用 |

### 兼容与排错

| 页面 | 内容 |
| --- | --- |
| [Compatibility](Compatibility) | 版本要求、为什么不支持 Rust 版、降级方法 |
| [FAQ](FAQ) | 24 条高频问题，按安装/加载/生成/更新/平台分类 |

### 表情列表

| 页面 | 排序 | 内容 |
| --- | --- | --- |
| [emoji_list](emoji_list) | 按 `key` A-Z | 关键词、参数、预览图 |
| [emoji_keywords](emoji_keywords) | 按上线时间 新→旧 | 关键词、图片/文字数、源码链接 |

> 这两个页面由 GitHub Actions 在每次表情变更后自动重建，无需手动维护。

## 🔗 相关链接

| 分类 | 项目 | 地址 |
| --- | --- | --- |
| 上游 | meme-generator | <https://github.com/MemeCrafters/meme-generator> |
| 上游 | meme-generator Wiki | <https://github.com/MemeCrafters/meme-generator/wiki> |
| 文档 | meme_emoji Wiki | <https://github.com/anyliew/meme_emoji/wiki> |
| Python | meme_emoji | <https://github.com/anyliew/meme_emoji> |
| Python | crazy_emoji | <https://github.com/anyliew/crazy_emoji> |
| Python | furina_emoji | <https://gitcode.com/anyliew/furina_emoji> |
| Rust | meme-emoji | <https://github.com/anyliew/meme-emoji> |
| Rust | crazy-emoji | <https://github.com/anyliew/crazy-emoji> |
| Rust | jj-emoji | <https://github.com/anyliew/jj-emoji> |

## 参与贡献

- **投稿素材**：使用 [素材投稿模板](https://github.com/anyliew/meme_emoji/issues/new?template=feature.yml)
- **提 PR**：参考上游 [新表情编写指北](https://github.com/MemeCrafters/meme-generator/wiki/%E6%96%B0%E8%A1%A8%E6%83%85%E7%BC%96%E5%86%99%E6%8C%87%E5%8C%97)
- **修文档**：直接编辑本 Wiki，或提 issue 指出错误

## 许可

沿用上游 [meme-generator](https://github.com/MemeCrafters/meme-generator) 的 **MIT License**，
本仓库许可证全文见 [LICENSE](https://github.com/anyliew/meme_emoji/blob/main/LICENSE)。
