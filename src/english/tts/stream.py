import io
import edge_tts
from typing import Optional


async def text_to_audio_stream(text: str, voice: Optional[str] = "en-GB-LibbyNeural") -> bytes:
    """
    Convert input text to speech (MP3) and return the audio as bytes.
    """
    communicate = edge_tts.Communicate(text, voice=voice)
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    return buf.getvalue()
