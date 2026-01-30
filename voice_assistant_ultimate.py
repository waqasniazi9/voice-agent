#!/usr/bin/env python3
"""
VOICE ASSISTANT - CLEAN WORKING VERSION
Simple, tested, reliable
"""

import os
import sys
import subprocess
import asyncio
from datetime import datetime
import webbrowser

print("=" * 80)
print("🎤 VOICE ASSISTANT - INITIALIZING")
print("=" * 80)

# Import speech recognition
try:
    import speech_recognition as sr
    print("✓ Speech Recognition")
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 3000
except ImportError:
    print("❌ Missing: pip install SpeechRecognition")
    sys.exit(1)

# Import text to speech
try:
    import pyttsx3
    print("✓ Text-to-Speech")
    engine = pyttsx3.init()
    engine.setProperty('rate', 165)
    tts_ok = True
except ImportError:
    print("⚠ Text-to-Speech (optional)")
    tts_ok = False
    engine = None

# Import AI
try:
    from openai import AsyncOpenAI
    print("✓ AI Client")
    ai_ok = True
except ImportError:
    print("⚠ AI (optional)")
    ai_ok = False

# Import automation
try:
    import pyautogui
    print("✓ Automation")
    auto_ok = True
except ImportError:
    print("⚠ Automation (optional)")
    auto_ok = False

print("=" * 80)
print()

# Setup AI
client = None
model = None
if ai_ok:
    api_key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
    if api_key and os.getenv("DEEPSEEK_API_KEY"):
        client = AsyncOpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com/v1"
        )
        model = "deepseek-chat"
        print("✓ Using DeepSeek API\n")
    elif api_key:
        client = AsyncOpenAI(api_key=api_key)
        model = "gpt-4o-mini"
        print("✓ Using OpenAI API\n")


def speak(text):
    """Text to speech"""
    print(f"🤖 {text}")
    if tts_ok and engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass


def listen():
    """Listen for voice input"""
    print("🎤 Listening... (15 seconds max)")
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=15, phrase_time_limit=10)

        print("⏳ Processing...")
        text = recognizer.recognize_google(audio)
        print(f"✓ You: {text}\n")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand\n")
        return None
    except sr.RequestError:
        print("❌ Network error\n")
        return None
    except Exception as e:
        print(f"❌ Error: {e}\n")
        return None


async def ai_response(text):
    """Get AI response"""
    if not client or not model:
        return None
    try:
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": text}],
            max_tokens=150
        )
        return response.choices[0].message.content
    except:
        return None


async def do_action(cmd):
    """Execute command"""
    cmd = cmd.lower()

    if 'open word' in cmd:
        speak("Opening Word")
        subprocess.Popen("winword.exe")
        return True

    if 'open chrome' in cmd or 'open google' in cmd:
        speak("Opening Chrome")
        webbrowser.open("https://google.com")
        return True

    if 'open notepad' in cmd:
        speak("Opening Notepad")
        subprocess.Popen("notepad.exe")
        return True

    if 'open calc' in cmd:
        speak("Opening Calculator")
        subprocess.Popen("calc.exe")
        return True

    if 'time' in cmd:
        t = datetime.now().strftime("%I:%M %p")
        speak(f"It is {t}")
        return True

    if 'date' in cmd:
        d = datetime.now().strftime("%A, %B %d")
        speak(f"Today is {d}")
        return True

    if 'search' in cmd:
        q = cmd.replace('search', '').replace('for', '').strip()
        if q:
            speak(f"Searching for {q}")
            webbrowser.open(f"https://google.com/search?q={q}")
            return True

    if 'youtube' in cmd:
        q = cmd.replace('youtube', '').replace('search', '').strip()
        if q:
            speak(f"YouTube search for {q}")
            webbrowser.open(f"https://youtube.com/results?search_query={q}")
            return True

    return False


async def main():
    """Main loop"""
    print("📞 VOICE ASSISTANT READY\n")
    speak("Hello, I'm listening")

    while True:
        print()
        cmd = listen()

        if not cmd:
            continue

        if any(w in cmd.lower() for w in ['exit', 'quit', 'bye', 'goodbye']):
            speak("Goodbye")
            break

        done = await do_action(cmd)

        if not done and client:
            resp = await ai_response(cmd)
            if resp:
                speak(resp)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
