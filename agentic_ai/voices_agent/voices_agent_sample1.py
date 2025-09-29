
from dotenv import load_dotenv
from openai import OpenAI
from openai import AsyncOpenAI
import speech_recognition as sr
from openai.helpers import LocalAudioPlayer
import asyncio

load_dotenv()

asyncClient = AsyncOpenAI()

"""
for i, mic_name in enumerate(sr.Microphone.list_microphone_names()):
    print(i, mic_name)
"""

### print([f for f in dir(sr.Recognizer) if f.startswith("recognize")])

async def textToSpeech(textStr:str):
    async with asyncClient.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        instructions="Always speak in cheerful manner with full of delight and happy.",
        input=textStr,
        response_format="pcm"
    ) as response:
        await LocalAudioPlayer().play(response)

#asyncio.run(textToSpeech("Hello, Chirag!"))

def main():
    ### speech to text
    r = sr.Recognizer()
    ### accessing user microphone
    with sr.Microphone() as source:
        ### cancelling noise audio
        print("Adjusting for ambient noise...")
        r.adjust_for_ambient_noise(source, duration=2)
        ### if end user pause for two seconds then re-start recognition
        r.pause_threshold = 2
        ### taking audio voices from end user
        print(f"End user is speaking something in microphone...")
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
        # first 100 bytes
        print(f"Audio-Data-Length: {len(audio.get_raw_data())}")
        print(f"Processing collected end-user audio data into text format")

        ### convert audio to text via amazon provider
        try:
            audioToText = r.recognize_google(audio)
            print(f"👉 You said: {audioToText}")
        except sr.UnknownValueError:
            print("😕 Could not understand audio (empty or unclear speech)")
            return
        except sr.RequestError as e:
            print(f"🌐 API request failed: {e}")
            return
        except Exception as e:
            # Just in case something unexpected happens
            print(f"⚠️ Unexpected error: {e}")
            return

        ### openai llm
        client = OpenAI()
        SYSTEM_PROMPT = """
            You are an expert voice agent. You are given the transcript of what
            user has said using voice.
            You need to output as if you are an voice agent and whatever you speak
            will be converted back to audio using AI and played back to user.
        """
        llmRspObj = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role" : "user",
                    "content" : audioToText
                }
            ]
        )
        llmRspStr = llmRspObj.choices[0].message.content
        print(f"LLm-Response: {llmRspStr}")
        asyncio.run(textToSpeech(textStr=llmRspStr))

main()





