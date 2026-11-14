# 🐳 Docker 部署

适合不想在宿主机装 Python 环境的场景。镜像由上游提供，本仓库只负责挂载表情目录。

> [!WARNING]
> 镜像若已升级到 **Rust 版**（对应 `meme_generator >= 0.2.0`），将无法加载本仓库的 Python 表情目录。
> 请固定到 0.1.x 兼容的镜像标签，或参考 [Compatibility](Compatibility) 改用 Rust 镜像仓库。

## 最快跑起来

```bash
docker run -d \
  --name=meme-generator \
  -p 2233:2233 \
  --restart always \
  meetwq/meme-generator:latest
```

启动后即可通过 API 调用：<http://127.0.0.1:2233/docs>

此时只加载了镜像内置表情。要加载本仓库，继续看下一节。

## 加载本仓库表情

镜像默认把额外表情目录指向容器内的 `/data/memes`（由 `MEME_DIRS` 控制）。
把宿主机上本仓库的 `emoji` 目录挂到这个位置即可：

```bash
# 1) 先在宿主机拉取本仓库
git clone --depth 1 https://github.com/anyliew/meme_emoji /opt/meme_emoji

# 2) 启动容器并挂载
docker run -d \
  --name=meme-generator \
  -p 2233:2233 \
  --restart always \
  -v /opt/meme_emoji/emoji:/data/memes:ro \
  -e MEME_DIRS='["/data/memes"]' \
  meetwq/meme-generator:latest
```

> [!TIP]
> - 只挂载 `emoji` 子目录，不要挂整个仓库根目录
> - 加 `:ro` 只读挂载，避免容器误改宿主机文件
> - Windows 宿主机路径写法：`-v C:/meme_emoji/emoji:/data/memes:ro`

## 环境变量

| 变量名 | 默认值 | 说明 |
| --- | --- | --- |
| `MEME_DIRS` | `'["/data/memes"]'` | 额外表情目录，JSON 数组字符串 |
| `MEME_DISABLED_LIST` | `'[]'` | 禁用的表情 key，JSON 数组字符串 |
| `GIF_MAX_SIZE` | `10.0` | gif 体积上限（MB） |
| `GIF_MAX_FRAMES` | `100` | gif 帧数上限 |
| `BAIDU_TRANS_APPID` | `''` | 百度翻译 APP ID |
| `BAIDU_TRANS_APIKEY` | `''` | 百度翻译密钥 |
| `LOG_LEVEL` | `'INFO'` | 日志等级 |

完整的运行示例：

```bash
docker run -d \
  --name=meme-generator \
  -p 2233:2233 \
  --restart always \
  -v /opt/meme_emoji/emoji:/data/memes:ro \
  -e MEME_DIRS='["/data/memes"]' \
  -e MEME_DISABLED_LIST='[]' \
  -e GIF_MAX_SIZE=10.0 \
  -e GIF_MAX_FRAMES=100 \
  -e LOG_LEVEL='INFO' \
  meetwq/meme-generator:latest
```

## docker-compose

```yaml
services:
  meme-generator:
    image: meetwq/meme-generator:latest
    container_name: meme-generator
    restart: always
    ports:
      - "2233:2233"
    volumes:
      - /opt/meme_emoji/emoji:/data/memes:ro
    environment:
      MEME_DIRS: '["/data/memes"]'
      MEME_DISABLED_LIST: '[]'
      GIF_MAX_SIZE: "10.0"
      GIF_MAX_FRAMES: "100"
      LOG_LEVEL: "INFO"
```

```bash
docker compose up -d
```

## 更新

```bash
# 更新表情仓库
cd /opt/meme_emoji && git pull

# 更新镜像
docker pull meetwq/meme-generator:latest
docker compose up -d      # 或 docker restart meme-generator
```

> [!IMPORTANT]
> 表情目录是挂载进去的，`git pull` 后**必须重启容器**，否则容器内进程不会重新扫描表情目录。

## 验证

```bash
# 看容器日志
docker logs --tail 50 meme-generator

# 调接口验证某个表情是否存在
curl -X POST "http://127.0.0.1:2233/memes/nvidia_news/" \
  -F "images=@avatar.jpg" \
  --output result.png
```

## 常见问题

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 容器启动后没有本仓库表情 | 挂载路径错 / 挂成了仓库根目录 | 必须挂 `.../emoji` 到 `/data/memes` |
| 表情列表为空 | `MEME_DIRS` JSON 写错（少了引号或括号） | 保持 `'["/data/memes"]'` 的完整格式 |
| 文字显示为方块 | 镜像内字体不全 | 换带字体的镜像，或自定义 Dockerfile 装字体 |
| 端口冲突 | 2233 已被占用 | 改 `-p 2234:2233` |
| API 返回 500 | 表情素材缺失 / 参数不足 | `docker logs` 看堆栈，按 [FAQ](FAQ) 排查 |

更多 API 用法见 [Usage-Bot](Usage-Bot)。
