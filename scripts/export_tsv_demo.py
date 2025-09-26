# scripts/export_tsv_demo.py
import asyncio
import argparse
from pathlib import Path
from typing import Iterable, Tuple, Set

from english.anki.tsv_builder import TextUnit, WordCard, cards_to_tsv
from english.tts.stream import text_to_audio_stream
from english.utils.paths import ensure_default_anki_media_writable


def collect_audio_jobs(cards: Iterable[WordCard]) -> Set[Tuple[str, str]]:
    """
    从卡片中收集需要生成的音频任务集合。
    返回去重后的 (filename, text) 集合。
    """
    jobs: Set[Tuple[str, str]] = set()
    for c in cards:
        if c.head.audio:
            jobs.add((c.head.audio, c.head.text))
        for ex in c.examples:
            if ex.audio:
                jobs.add((ex.audio, ex.text))
    return jobs


async def synthesize_and_save_audios(jobs: Set[Tuple[str, str]], media_dir: Path, voice: str) -> None:
    """
    生成并保存音频到 Anki 媒体目录。
    jobs: {(filename, text), ...}
    """
    for filename, text in jobs:
        print(f"[TTS] generating: {filename!r} from text={text!r}")
        audio = await text_to_audio_stream(text, voice=voice)
        (media_dir / filename).write_bytes(audio)
        print(f"[TTS] saved -> {media_dir / filename}")


async def main():
    parser = argparse.ArgumentParser(description="Export cards TSV and generate audio into Anki media folder")
    parser.add_argument("-o", "--out", default="anki_notes.tsv", help="Output TSV path (default: anki_notes.tsv)")
    parser.add_argument("--voice", default="en-GB-LibbyNeural", help="TTS voice name")
    args = parser.parse_args()

    media_dir = ensure_default_anki_media_writable()
    if not media_dir:
        print("❌ No writable Anki media folder found. Please open Anki once or check permissions.")
        print("   (Expected under: %USERPROFILE%/AppData/Roaming/Anki2/<Profile>/collection.media)")
        raise SystemExit(1)

    print(f"✅ Using Anki media folder: {media_dir}")

    # === 你的卡片数据（示例） ===
    cards = [
        WordCard(
            head=TextUnit(text="Hello", ipa="/həˈloʊ/", audio="hello.mp3"),
            meaning_cn="你好；问候",
            examples=[
                TextUnit(text="Hello, nice to meet you.", audio=None),
                TextUnit(text="They said hello to each other.", audio="hello_ex1.mp3"),
            ],
        ),
        WordCard(
            head=TextUnit(text="Hello world", audio="hello_world.mp3"),
            meaning_cn="你好，世界（程序示例）",
            examples=[],
        ),
    ]

    # 1) 生成并写入音频到 Anki 媒体目录
    jobs = collect_audio_jobs(cards)
    await synthesize_and_save_audios(jobs, media_dir, voice=args.voice)

    # 2) 生成 TSV（在项目根目录或你指定的路径）
    out_path = cards_to_tsv(cards, args.out)
    print(f"📄 TSV saved -> {Path(out_path).resolve()}")
    print("✅ Done. Now you can import the TSV in Anki (the audio is already in collection.media).")


if __name__ == "__main__":
    asyncio.run(main())
