import sys
from pathlib import Path
from typing import Any
from datetime import datetime, timezone, timedelta

import filetype
from arclet.alconna import TextFormatter
from meme_generator import get_memes
from meme_generator.meme import Meme
from pil_utils import BuildImage

_SGT = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S")

memes = sorted(get_memes(), key=lambda meme: meme.key)

current_path = Path(__file__).parent.parent
image_path = current_path / "images"
thumb_path = current_path / "thumbs"
md_path = current_path / "emoji_list.md"

image_path.mkdir(exist_ok=True, parents=True)
thumb_path.mkdir(exist_ok=True, parents=True)

# 是否强制重建已有预览图（GitHub Actions 每次生成都带 --force）
FORCE = "--force" in sys.argv

# 历史残留文件（同名不同扩展名）会被移到这里，而不是直接删除，便于回溯。
# 放在仓库父目录（同一磁盘）以避免跨盘 rename 失败。
STALE_DIR = current_path.parent / ".preview_stale"
STALE_DIR.mkdir(exist_ok=True)


def _discard(path: Path) -> None:
    """把不再使用的预览文件移出仓库（不直接删除，避免误删）。"""
    try:
        path.rename(STALE_DIR / f"{path.parent.name}_{path.name}")
    except OSError:
        pass


def _write_preview(folder: Path, name: str, content: bytes, ext: str) -> None:
    """写入预览文件，并顺手清掉同名前缀但扩展名不同的历史残留。"""
    target = folder / f"{name}.{ext}"
    with open(target, "wb") as f:
        f.write(content)
    for old in folder.glob(f"{name}.*"):
        if old != target:
            _discard(old)


def generate_preview_images():
    for meme in memes:

        def generate_image(name: str, args: dict[str, Any] = {}):
            if not FORCE and any(image_path.glob(f"{name}.*")):
                return

            result = meme.generate_preview(args=args)
            content = result.getvalue()
            ext = filetype.guess_extension(content)
            _write_preview(image_path, name, content, ext)

            img = BuildImage.open(result)
            if img.width > 150:
                result_resized = img.convert("RGBA").resize_width(150).save_jpg()
            else:
                result_resized = img.save_jpg()
            content_resized = result_resized.getvalue()
            ext_resized = filetype.guess_extension(content_resized)
            _write_preview(thumb_path, name, content_resized, ext_resized)

        generate_image(meme.key)
        if args := meme.params_type.args_type:
            if examples := args.args_examples:
                for i, example in enumerate(examples):
                    generate_image(f"{meme.key}_instance{i}", example.dict())


def meme_doc(meme: Meme) -> str:
    keywords = "、".join([f"`{keyword}`" for keyword in meme.keywords])
    shortcuts = "、".join(
        [f'"{shortcut.humanized or shortcut.key}"' for shortcut in meme.shortcuts]
    )
    tags = "、".join([f'"{tag}"' for tag in sorted(meme.tags)])

    image_num = f"`{meme.params_type.min_images}`"
    if meme.params_type.max_images > meme.params_type.min_images:
        image_num += f" ~ `{meme.params_type.max_images}`"

    text_num = f"`{meme.params_type.min_texts}`"
    if meme.params_type.max_texts > meme.params_type.min_texts:
        text_num += f" ~ `{meme.params_type.max_texts}`"

    default_texts = (
        f"{', '.join([f'`{text}`' for text in meme.params_type.default_texts])}"
    )

    def arg_info(name: str, info: dict[str, Any]) -> str:
        text = (
            f"    - `{name}`\n"
            f"        - 描述：{info.get('description', '')}\n"
            f"        - 类型：`{info.get('type', '')}`\n"
            f"        - 默认值：`{info.get('default', '')}`"
        )
        if enum := info.get("enum", []):
            assert isinstance(enum, list)
            text += f"\n        - 可选值：{'、'.join([f'`{e}`' for e in enum])}"
        return text

    if args := meme.params_type.args_type:
        model = args.args_model
        properties: dict[str, dict[str, Any]] = (
            model.schema().get("properties", {}).copy()
        )
        properties.pop("user_infos")
        args_info = "\n" + "\n".join(
            [arg_info(name, info) for name, info in properties.items()]
        )
    else:
        args_info = ""

    parser_info = ""
    if args_type := meme.params_type.args_type:
        formater = TextFormatter()
        for option in args_type.parser_options:
            opt = option.option()
            alias_text = (
                " ".join(opt.requires)
                + (" " if opt.requires else "")
                + "│".join(sorted(opt.aliases, key=len))
            )
            parser_info += (
                f"    - {alias_text}{opt.separators[0]}"
                f"{formater.parameters(opt.args)} {opt.help_text}\n"
            )

    def image_doc(name: str) -> str:
        def pick(folder: Path) -> Path | None:
            matched = [p for p in folder.iterdir() if p.stem == name]
            return matched[0].relative_to(current_path) if matched else None

        img_path = pick(image_path)
        tmb_path = pick(thumb_path)
        if img_path is None:
            return "> ⚠️ 预览生成失败"
        if tmb_path is None:
            return f"[{img_path.as_posix()}]({img_path.as_posix()})"
        # 统一用正斜杠，避免 Windows 下的反斜杠被 Markdown 当作转义符
        return f"[![]({tmb_path.as_posix()})]({img_path.as_posix()})"

    preview_image = ""
    if args := meme.params_type.args_type:
        if examples := args.args_examples:
            preview_image = "\n\n".join(
                [
                    f"> 参数：{example.json(exclude={'user_infos'})}\n\n"
                    + image_doc(meme.key + f"_instance{i}")
                    for i, example in enumerate(examples)
                ]
            )
    if not preview_image:
        preview_image = image_doc(meme.key)

    return (
        f"## {meme.key}\n\n"
        + f"- 关键词：{keywords}\n"
        + (f"- 快捷指令：{shortcuts}\n" if shortcuts else "")
        + (f"- 标签：{tags}\n" if tags else "")
        + f"- 需要图片数目：{image_num}\n"
        + f"- 需要文字数目：{text_num}\n"
        + (f"- 默认文字：[{default_texts}]\n" if default_texts else "")
        + (f"- 其他参数：{args_info}\n" if args_info else "")
        + (f"- 其他参数（命令行选项）：\n{parser_info}\n" if parser_info else "")
        + "- 预览：（点击图片查看原图）\n\n"
        + f"{preview_image}"
    )


def generate_toc():
    return "\n".join(
        f"{i}. [{meme.key} ({'/'.join(meme.keywords)})](#{meme.key})"
        for i, meme in enumerate(memes, start=1)
    )


def generate_doc():
    doc = (
        "# ✨ 表情列表（按 key 排序）\n\n"
        f"**🎈总表情数：{len(memes)}**\n\n"
        f"> 🤖 由 GitHub Actions 自动更新 · 执行时间（SGT/UTC+8）：{_SGT}\n\n"
        "以下为表情的关键词、所需参数等信息及表情预览\n\n按照表情的 `key` 排列\n\n\n"
    )
    doc += generate_toc() + "\n\n\n"
    doc += "\n\n".join(meme_doc(meme) for meme in memes) + "\n"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(doc)


def main():
    generate_preview_images()
    generate_doc()


if __name__ == "__main__":
    main()
