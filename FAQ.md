# ❓ 常见问题

按「安装 → 加载 → 生成 → 更新 → 平台」的顺序整理，遇到问题时先定位属于哪一类。

---

## 一、安装相关

### Q1. `meme: command not found` / 无法将 `meme` 识别为 cmdlet

说明 `meme_generator` 的脚本目录没进 `PATH`。两种处理：

```bash
# 方式一：改用模块方式调用（最稳）
python -m meme_generator.cli meme list

# 方式二：把 Scripts 目录加进 PATH
# Windows: C:\Users\<用户名>\AppData\Local\Programs\Python\Python310\Scripts
# Linux:   /usr/local/bin 或 ~/.local/bin
```

### Q2. 装完发现没有 `meme` 命令，版本是 0.2.x

`0.2.0` 起是 Rust 版的 Python Binding，**不包含 CLI，也不兼容本仓库**。降级：

```bash
pip install "meme_generator==0.1.14" --force-reinstall
```

### Q3. `pip install` 报 `No matching distribution found`

常见于 Python 版本过新（如 3.13）或系统过旧（GLIBC 不满足）。处理顺序：

1. 升级 pip：`python -m pip install -U pip`
2. 换 3.10 ~ 3.12 的 Python
3. 用镜像：`-i https://pypi.tuna.tsinghua.edu.cn/simple`

### Q4. 克隆仓库很慢或直接超时

```bash
git clone https://ghfast.top/https://github.com/anyliew/meme_emoji
```

仓库图片资源较大（约 1 GB），只想要最新一版、不要历史时可浅克隆：

```bash
git clone --depth 1 https://github.com/anyliew/meme_emoji
```

> [!NOTE]
> 浅克隆后 `git pull` 依然可用，但不要用 `git log` 追溯历史。

---

## 二、表情加载相关

### Q5. `meme list` 里只有内置表情，没有本仓库的表情

按顺序排查：

1. **`meme_dirs` 路径是否指到 `emoji` 目录**（最常见的错误：指到了仓库根目录）
   ```toml
   # ✅ 正确
   meme_dirs = ["/opt/meme_emoji/emoji"]
   # ❌ 错误
   meme_dirs = ["/opt/meme_emoji"]
   ```
2. **是否用了绝对路径**（相对路径会按进程工作目录解析，机器人里通常是错的）
3. **配置文件位置是否写对**：用 `python -c "from meme_generator.config import config_file_path; print(config_file_path)"` 打印实际读取的路径
4. **Windows 是否误用反斜杠**：TOML 中 `\` 是转义符，必须写 `C:/meme_emoji/emoji`
5. **是否改完没重启进程**：配置只在进程启动时读取

### Q6. 日志提示 `Meme with key "xxx" already exists!`

有表情 `key` 重复（通常是内置表情与本仓库表情同名）。内核的处理方式是**先注册者生效，后者直接跳过**。

处理：给自定义表情改一个不重复的 `key`，或在 `meme_disabled_list` 中禁用其中一个。

### Q7. 日志提示 `The key "xxx" is in the disabled list!`

该表情被 `meme_disabled_list` 禁用了，从配置里删掉对应 key 并重启即可。

### Q8. 某个表情完全没被加载，日志也没报错

开调试日志定位：

```toml
[log]
log_level = "DEBUG"
```

重启后看输出，通常会给出 `import` 失败的具体原因（缺依赖、语法错误、素材缺失等）。

---

## 三、生成效果相关

### Q9. 表情里的文字变成方块 / 出现豆腐块

系统缺少对应字体。按 [Install-Linux](Install-Linux#3-安装字体) 或
[Install-Windows](Install-Windows#3-安装字体) 安装字体后，Linux 记得 `fc-cache -fv`，Windows 记得重启终端。

### Q10. 报错 `Text is too long` / `文字过长`

两种可能：

1. 字体没装 → 字体度量退化成默认值，文字被判定为超长（先装字体）
2. 文字确实超出该表情的文本框容量 → 缩短文字，或换一个文字区更大的表情

### Q11. 生成的图是黑底 / 背景变黑

这通常是透明模板被按 JPEG 方式合成导致的。本仓库已统一使用 PNG 输出，请确认仓库是最新版本：

```bash
cd /opt/meme_emoji && git pull
```

若仍存在，请带上表情 `key` 与复现步骤提 issue。

### Q12. GIF 生成得很糊 / 掉帧严重

触发了 `[gif]` 段的体积与帧数限制（超限会自动减帧或缩小尺寸）。按需调大：

```toml
[gif]
gif_max_size = 20.0
gif_max_frames = 200
```

### Q13. `meme preview` 之后找不到图片

预览图输出到**当前工作目录**的 `result.png` / `result.gif`，没有 `--output` 参数。先 `cd` 到目标目录再执行。

### Q14. 生成的图里没有文字

部分表情的文字是可选的（`min_texts = 0`），未传文字时会使用默认文案或用户昵称；若默认值也为空，就不会绘制文字。
用 `meme info <key>` 查看该表情的 `default_texts`。

---

## 四、更新与维护

### Q15. `git pull` 之后新表情还是没出现

1. 确认确实拉到了新提交：`git log --oneline -3`
2. **重启调用方进程**（机器人 / web server），表情只在启动时加载
3. 若用虚拟环境，确认启动进程用的是同一个 Python

### Q16. 想把仓库放在别的盘 / 目录

可以，只要把 `meme_dirs` 改成新的绝对路径即可，代码里没有硬编码路径。

### Q17. 如何只启用部分表情

两种方式，按需选择：

```toml
[meme]
# 方式一：只加载本仓库，不加载内置
load_builtin_memes = false
meme_dirs = ["/opt/meme_emoji/emoji"]

# 方式二：全部加载后禁用个别 key
meme_disabled_list = ["nvidia_news", "petpet"]
```

### Q18. 磁盘占用太大能精简吗

可以，`emoji/` 下每个子目录都是一个独立表情，删掉不需要的目录即可，但要先 `git pull` 前想好
（删除属于工作区改动，会影响后续拉取）。更推荐用 `meme_disabled_list` 仅做逻辑禁用。

---

## 五、平台相关

### Q19. Windows 下执行 `python` 弹出微软应用商店

应用执行别名劫持了命令。到「设置 → 应用 → 高级应用设置 → 应用执行别名」关闭 `python.exe`/`python3.exe`，
或改用 `py -3` 调用。

### Q20. PowerShell 提示 `禁止运行脚本`（Activate.ps1）

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Q21. Linux 下 `Permission denied`

- 装到 `/opt` 需要 `sudo`，或改用户目录（如 `~/meme_emoji`）
- 用虚拟环境时确认已 `source .../bin/activate`
- 字体目录 `/usr/share/fonts` 需要 root

### Q22. Docker 里的表情目录怎么挂载

见 [Install-Docker](Install-Docker)。

---

## 六、参与贡献

### Q23. 我想投稿素材 / 提 PR

- 投稿：用 Issues 里的「素材投稿」模板 → [新建 issue](https://github.com/anyliew/meme_emoji/issues/new?template=feature.yml)
- 提 PR：表情放在 `emoji/<key>/` 下，`__init__.py` + `images/`，参考
  [新表情编写指北](https://github.com/MemeCrafters/meme-generator/wiki/%E6%96%B0%E8%A1%A8%E6%83%85%E7%BC%96%E5%86%99%E6%8C%87%E5%8C%97)

### Q24. 我可以把这个仓库的表情搬去 Rust 版吗

可以，但需要**逐个重写**为 Rust 实现，不能直接复用。详见 [Compatibility](Compatibility)。

---

## 还没解决？

请提 issue 并附上：

1. 运行环境（系统 / Python 版本 / `meme_generator` 版本）
2. 执行的完整命令
3. 完整报错日志
4. 相关截图

> <https://github.com/anyliew/meme_emoji/issues>
