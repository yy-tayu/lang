# src/english/anki/tsv_builder.py
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, List, Optional, Union

TSV_HEADER = "#separator:tab\n#html:true\nFront\tBack\n"


# ---- A：最小单元 ----
@dataclass
class TextUnit:
    """
    Minimal unit for card composition.
    - text:  word / entry / example sentence
    - ipa:   optional IPA (e.g. "/həˈloʊ/")
    - audio: optional media file name in Anki collection.media (e.g. "hello.mp3")
    """
    text: str
    ipa: Optional[str] = None
    audio: Optional[str] = None


# ---- 卡片类型：单词卡片 ----
@dataclass
class WordCard:
    """
    Word card composed from TextUnit atoms.
    - head:       the word (can carry IPA & audio)
    - meaning_cn: Chinese meaning
    - examples:   example sentences, each can carry its own audio
    """
    head: TextUnit
    meaning_cn: str
    examples: List[TextUnit] = field(default_factory=list)


Card = Union[WordCard]  # 后续可继续扩展别的卡片类型时加进来


# ---- 渲染工具 ----
def _sanitize_field(text: str) -> str:
    """安全处理制表符/换行，避免破坏 TSV 结构。"""
    return (
        text.replace("\t", "    ")
            .replace("\r\n", "\n")
            .replace("\r", "\n")
            .replace("\n", "<br/>")
    )


def _sound_tag(filename: Optional[str]) -> str:
    return f"[sound:{filename}]" if filename else ""


def _render_textunit_inline(u: TextUnit, *, bold: bool = False, show_ipa: bool = True, show_audio: bool = True) -> str:
    """将 TextUnit 渲染为一段 HTML（同一行）。"""
    text_html = _sanitize_field(u.text)
    ipa_html = f" <span style='color:#666'>{_sanitize_field(u.ipa)}</span>" if (show_ipa and u.ipa) else ""
    if bold:
        text_html = f"<b>{text_html}</b>"
    parts = [f"<div>{text_html}{ipa_html}</div>"]
    if show_audio and u.audio:
        parts.append(f"<div>{_sound_tag(u.audio)}</div>")
    return "".join(parts)


def _render_examples_list(examples: List[TextUnit]) -> str:
    """例句列表（每条可带音频）。"""
    if not examples:
        return ""
    items = []
    for ex in examples:
        line = _sanitize_field(ex.text)
        tail = f" {_sound_tag(ex.audio)}" if ex.audio else ""
        items.append(f"<li>{line}{tail}</li>")
    return f"<ul>{''.join(items)}</ul>"


# ---- 卡片渲染 ----
def _render_front_back(card: Card) -> tuple[str, str]:
    if isinstance(card, WordCard):
        # Front: 词条（粗体）+ IPA + 可点击音频
        front = _render_textunit_inline(card.head, bold=True, show_ipa=True, show_audio=True)
        # Back: 中文释义 + 例句（每条可带音频）
        back_blocks = [f"<div>{_sanitize_field(card.meaning_cn)}</div>"]
        back_blocks.append(_render_examples_list(card.examples))
        back = "".join(back_blocks)
        return front, back

    raise TypeError(f"Unsupported card type: {type(card)}")


# ---- 导出为 TSV ----
def cards_to_tsv(cards: Iterable[Card], output_path: str | Path) -> Path:
    """
    将卡片对象序列化为 Anki 可导入的 TSV 文件（两列：Front / Back），自动写入 TSV 头。
    """
    lines: List[str] = [TSV_HEADER]
    for c in cards:
        front, back = _render_front_back(c)
        lines.append(f"{front}\t{back}\n")
    out = Path(output_path)
    out.write_text("".join(lines), encoding="utf-8")
    return out


# ---- 独立运行演示 ----
if __name__ == "__main__":
    demo_cards: List[Card] = [
        WordCard(
            head=TextUnit(text="Hello", ipa="/həˈloʊ/", audio="hello.mp3"),
            meaning_cn="你好；问候",
            examples=[
                TextUnit(text="Hello, nice to meet you.", audio=None),
                TextUnit(text="They said hello to each other.", audio=None),
            ],
        ),
        WordCard(
            head=TextUnit(text="World", ipa="/wɜːrld/", audio="world.mp3"),
            meaning_cn="世界；领域",
            examples=[
                TextUnit(text="The whole world is watching.", audio="world_example.mp3"),
            ],
        ),
    ]
    p = cards_to_tsv(demo_cards, "anki_notes_demo.tsv")
    print("Saved:", p.resolve())
