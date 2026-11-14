# 💻 命令行制作表情

用 pip 安装后可以直接使用 `meme` 命令；若命令不在 `PATH` 中，用模块方式等价调用：

```bash
meme -h                                # 查看总帮助
python -m meme_generator.cli meme -h   # 等价写法
```

## 命令总览

| 命令 | 别名 | 作用 |
| --- | --- | --- |
| `meme list` | `ls` | 列出所有已加载的表情 |
| `meme info KEY` | `show` | 查看某个表情的详细信息 |
| `meme preview KEY` | — | 用默认（随机）参数生成一张预览图 |
| `meme generate KEY ...` | `make` | 指定图片/文字制作表情 |
| `meme run` | `start` | 启动 web server，供 HTTP API 调用 |
| `meme download` | — | 下载内核内置表情所需的图片 |

## `meme list` 列出表情

```bash
meme list
```

输出形如：

```
1. 5000choyen (5000兆円/5000兆元)
2. ace_attorney_dialog (逆转裁判对话框)
...
```

只想确认本仓库的表情是否加载成功：

```bash
# Linux
meme list | wc -l
meme list | grep -i 新闻

# Windows PowerShell
(meme list).Count
meme list | Select-String 新闻
```

## `meme info` 查看表情详情

```bash
meme info nvidia_news
```

会输出关键词、快捷指令、需要几张图片 / 几段文字、默认文字、可选参数等信息。
**做表情前先看这个，可以少踩一半的坑。**

## `meme preview` 生成预览图

```bash
meme preview nvidia_news
```

> [!NOTE]
> 预览图固定输出到**当前工作目录**的 `result.png` / `result.gif`，没有 `--output` 参数。
> 想放到别处，先 `cd` 到目标目录再执行。

## `meme generate` 制作表情

基本语法：

```bash
meme generate KEY --images <图片路径...> --texts <文字...>
```

以本仓库的 `nvidia_news` 为例（需要 1 张图片、0~1 段文字）：

```bash
# 只给图片，名字自动取「他」
meme generate nvidia_news --images avatar.jpg

# 指定名字
meme generate nvidia_news --images avatar.jpg --texts 张三
```

带额外参数的表情，用 `-h` 查看该表情的专属选项：

```bash
meme generate petpet -h
```

例如 `petpet` 支持 `--circle`（把头像裁成圆形）：

```bash
meme generate petpet --images avatar.jpg --circle
```

### 参数书写约定

| 约定 | 说明 | 示例 |
| --- | --- | --- |
| `--images` 可跟多个路径 | 按表情要求的图片数量依次传入 | `--images a.jpg b.jpg` |
| `--texts` 可跟多段文字 | 段与段之间用空格分隔 | `--texts 第一段 第二段` |
| 含空格的文字 | 用引号包裹 | `--texts "hello world"` |
| 布尔/数字参数 | 直接跟在命令后 | `--circle`、`--number 3` |

### 一次生成多张

命令行一次只能生成一个结果。需要批量时用 shell 循环：

```bash
for img in ./avatars/*.jpg; do
  meme generate nvidia_news --images "$img" --texts "$(basename "$img" .jpg)"
  mv result.png "./out/$(basename "$img" .png)"
done
```

## `meme run` 启动 web server

```bash
meme run
```

默认监听 `http://127.0.0.1:2233`，监听地址与端口在配置文件的 `[server]` 段调整，见 [Configuration](Configuration)。

启动后可访问自动生成的交互式文档：<http://127.0.0.1:2233/docs>

## `meme download` 下载内置表情图片

> [!TIP]
> **本仓库的图片随 Git 一起拉取，不需要执行这一步。**
> 只有当你使用 pip 安装的**内核内置表情**（`load_builtin_memes = true`）时，才需要下载它们所需的图片资源。

```bash
meme download
# 临时指定资源站
meme download --url https://cdn.jsdelivr.net/gh/MemeCrafters/meme-generator@
```

官网/镜像都不通时，可在配置文件 `[resource]` 段的 `resource_urls` 里换成可达的镜像。

## 从源码运行

不用 `meme` 命令时，等价写法：

```bash
python -m meme_generator.cli meme list
python -m meme_generator.cli meme info nvidia_news
python -m meme_generator.cli meme generate nvidia_news --images avatar.jpg
python -m meme_generator.app          # 启动 web server
```

## 常见问题

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `表情 "xxx" 不存在！` | key 拼错 / 该表情未加载 / 被禁用 | `meme list` 确认，检查 `meme_dirs` 与 `meme_disabled_list` |
| `图片路径 "xxx" 不存在！` | 相对路径基准是当前目录 | 用绝对路径或先 `cd` |
| `需要至少 N 段文字` | `min_texts` 未满足 | 按 `meme info` 提示补 `--texts` |
| `文字过长` | 超出该表情文本框容量 | 缩短文字，或换表情 |
| 生成的 gif 糊 / 掉帧 | 触发了 `[gif]` 体积/帧数限制 | 调大 `gif_max_size`、`gif_max_frames` |
| `result.png` 找不到 | 输出在**当前目录** | `cd` 到执行的目录或改用绝对路径查找 |

更多问题见 [FAQ](FAQ)。
