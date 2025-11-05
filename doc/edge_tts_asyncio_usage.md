# Edge TTS with AsyncIO — Python Example

## 1. Basic Usage

```python
import edge_tts
import asyncio

async def main():
    words = ["apple", "banana", "cherry"]  # 测试的3个单词
    voice = "en-GB-LibbyNeural"  # 英式英语，女声

    for word in words:
        file_name = f"{word}.mp3"
        communicate = edge_tts.Communicate(word, voice=voice)
        await communicate.save(file_name)
        print(f"生成完成: {file_name}")

if __name__ == "__main__":
    asyncio.run(main())
```

该示例展示了如何使用 **edge_tts** 将文本转换为语音文件，并保存为 MP3。

---

## 2. 保存为内存流（BytesIO）

下面的示例演示如何将语音结果写入内存流，而不是直接保存为文件。

```python
import asyncio
import io
import edge_tts

async def text_to_audio_stream(text: str, voice: str = "en-GB-LibbyNeural") -> bytes:
    """
    输入文本，返回音频流（bytes）
    """
    communicate = edge_tts.Communicate(text, voice=voice)
    buf = io.BytesIO()

    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])  # 累积音频数据

    return buf.getvalue()  # 返回字节流

# 示例：调用函数
async def main():
    audio_bytes = await text_to_audio_stream("Hello world", voice="en-GB-LibbyNeural")

    # audio_bytes 现在是内存中的 MP3 数据，可选择写入文件
    with open("hello.mp3", "wb") as f:
        f.write(audio_bytes)

    print("已生成 hello.mp3")

if __name__ == "__main__":
    asyncio.run(main())
```

---

### ✅ 说明

* `edge_tts.Communicate(text, voice)` 用于初始化语音生成。
* `await communicate.save(file_name)` 将语音直接保存到文件。
* `communicate.stream()` 可用于逐步获取音频块，实现流式处理。
* 通过 `BytesIO` 可将语音数据存储在内存中，方便在网络接口、Web应用或数据库中使用。
