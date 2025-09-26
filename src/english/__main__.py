import asyncio
import argparse
from pathlib import Path

from english.tts.stream import text_to_audio_stream


def main():
    parser = argparse.ArgumentParser(description="English TTS CLI")
    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument("-o", "--out", default="out.mp3", help="Output mp3 path")
    parser.add_argument("--voice", default="en-GB-LibbyNeural", help="Voice name")
    args = parser.parse_args()

    async def run():
        audio = await text_to_audio_stream(args.text, voice=args.voice)
        Path(args.out).write_bytes(audio)
        print(f"Saved -> {args.out}")

    asyncio.run(run())


if __name__ == "__main__":
    main()
