import asyncio
import edge_tts

async def generate_voice(text):
    communicate = edge_tts.Communicate(text, "en-US-GuyNeural")
    await communicate.save("voice.mp3")

def text_to_speech(text):
    asyncio.run(generate_voice(text))
    return "voice.mp3"