import asyncio
from pathlib import Path
from english.tts.stream import text_to_audio_stream

async def main():
    audio = await text_to_audio_stream("This is a test.")
    Path("test.mp3").write_bytes(audio)
    print("test.mp3 saved")

if __name__ == "__main__":
    asyncio.run(main())
