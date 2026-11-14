# 🤖 接入聊天机器人

加载了 `meme_emoji` 之后，可以让机器人直接调用表情包能力。下面按主流框架分别说明。

> [!IMPORTANT]
> 所有框架都依赖同一个内核 `meme_generator`。**请务必锁定 `0.1.14`**，否则本仓库表情会加载失败，
> 详见 [Compatibility](Compatibility)。

## 方案对比

| 方案 | 适用框架 | 交互方式 | 说明 |
| --- | --- | --- | --- |
| 插件直连 | NoneBot2 | 进程内调用 | 部署最省事，表情目录直接复用 |
| HTTP API | 任意语言 / 任意框架 | `POST /memes/{key}/` | 需要单独起一个 web server，可跨机部署 |

## NoneBot2

插件：[MemeCrafters/nonebot-plugin-memes](https://github.com/MemeCrafters/nonebot-plugin-memes)

### 安装

```bash
pip install "nonebot-plugin-memes==0.7.12" "meme_generator==0.1.14"
```

### 启用

在 NoneBot 项目根目录的 `pyproject.toml` 中注册插件：

```toml
[tool.nonebot]
plugins = ["nonebot_plugin_memes"]
```

或者写在 `.env` 里：

```dotenv
COMMAND_START=["/", ""]
```

### 指向本仓库

`nonebot-plugin-memes` 读取的正是 `meme_generator` 的配置文件，所以只需要在
[Configuration](Configuration) 里把 `meme_dirs` 指向本仓库的 `emoji` 目录，机器人即可用上全部表情：

```toml
[meme]
load_builtin_memes = true
meme_dirs = ["/opt/meme_emoji/emoji"]
```

改完重启 NoneBot 进程。发送表情包制作相关的帮助指令（如 `表情包制作`）即可看到表情列表，
具体指令集以插件 README 为准。

### 轻量替代：API 版插件

不想在本机加载全部表情（体积大、启动慢）时，可用
[nonebot-plugin-memes-api](https://github.com/MemeCrafters/nonebot-plugin-memes-api)，
让机器人把请求转发给独立的 web server。

## HTTP API 方式

### 启动服务

```bash
meme run
# 或
python -m meme_generator.app
```

默认监听 `http://127.0.0.1:2233`，交互式 API 文档：<http://127.0.0.1:2233/docs>

### 接口格式

```
POST /memes/{key}/
Content-Type: multipart/form-data
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `images` | file（可多个） | 输入图片，数量按表情要求 |
| `texts` | form 字段（可多个） | 输入文字 |
| `args` | form 字段（JSON 字符串） | 表情的可选参数 |

### curl 示例

```bash
curl -X POST "http://127.0.0.1:2233/memes/nvidia_news/" \
  -F "images=@avatar.jpg" \
  -F "texts=张三" \
  --output result.png
```

### Python 示例

```python
import asyncio
import json

import httpx


async def main():
    files = [("images", open("avatar.jpg", "rb"))]
    texts = ["张三"]
    args = {}
    data = {"texts": texts, "args": json.dumps(args)}

    url = "http://127.0.0.1:2233/memes/nvidia_news/"
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, files=files, data=data)

    with open("result.png", "wb") as f:
        f.write(resp.content)


if __name__ == "__main__":
    asyncio.run(main())
```

### 注意事项

- 服务默认只监听 `127.0.0.1`，跨机调用需把 `[server] host` 改为 `0.0.0.0`，并自行做好鉴权与防火墙
- 返回的是二进制流，扩展名取决于表情类型（`.png` / `.gif`）
- 高频调用建议在服务前加一层缓存或限流，表情生成是 CPU 密集操作

## 部署检查清单

- [ ] `meme_generator` 版本是 `0.1.14`
- [ ] `meme_dirs` 指向本仓库 `emoji` 目录的**绝对路径**
- [ ] 系统字体已安装（否则文字可能是方块）
- [ ] 重启过调用方进程
- [ ] `meme info <表情 key>` 能查到本仓库的表情
