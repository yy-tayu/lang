import asyncio
import pytest
from english.tts.stream import text_to_audio_stream
import logging
logger = logging.getLogger(__name__)

async def test_text_to_audio_stream_bytes_nonempty():
    logger.warning("starting test_text_to_audio_stream_bytes_nonempty")
    audio = await text_to_audio_stream("hello")
    logger.info("got audio length=%s", len(audio))
    assert isinstance(audio, (bytes, bytearray))
    assert len(audio) > 100  # 有一定长度，避免空输出
