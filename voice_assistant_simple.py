"""
SIMPLE VOICE ASSISTANT - Quick Start Version
Lightweight, reliable, and easy to debug
"""

import subprocess
import os
import asyncio
import time
import sys
from datetime import datetime
import shutil
import webbrowser
import pyautogui

# AI Libraries
try:
    from openai import AsyncOpenAI
    ai_available = True
except ImportError:
    ai_available = False

try:
    import sounddevice as sd
    import soundfile as sf
    import numpy as np
    audio_available = True
except ImportError:
    audio_available = False

try:
    import speech_recognition as sr
    speech_available = True
except ImportError:
    speech_available = False

try:
    import pyttsx3
    tts_available = True
except ImportError:
    tts_available = False

print("=" * 80)
print("🚀 SIMPLE VOICE ASSISTANT - QUICK START")
print("=" * 80)

# Initialize components
if audio_available:
    print("✓ Audio system ready")
if speech_available:
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 4000
    print("✓ Speech recognition ready")
if tts_available:
    engine = pyttsx3.init()
    engine.setProperty('rate', 165)
    print("✓ Text-to-speech ready")

# AI Client setup
if ai_available:
    if os.getenv("DEEPSEEK_API_KEY"):
        client = AsyncOpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com/v1"
        )
        model = "deepseek-chat"
        print("✓ DeepSeek AI ready")
    elif os.getenv("OPENAI_API_KEY"):
        client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        model = "gpt-4o-mini"
        print("✓ OpenAI ready")
    else:
        client = None
        print("⚠ No API key found")

def speak(text):
    """Simple text-to-speech"""
    print(f"🤖 {text}")
    if tts_available and engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass

def listen():
    """Simple listening with timeout"""
    if not speech_available or not audio_available:
        print("⚠ Audio system not available")
        return None

    print("🎤 Listening...")
    
    try:
        # Record for max 10 seconds
        print("Recording... (stop after 3 seconds of silence)")
        
        # Simple recording using sounddevice
        sample_rate = 16000
        max_duration = 10
        silence_duration = 1.5
        
        print(f"Recording from {sd.query_devices(kind='input')['name']}")
        
        # Record audio
        audio_data = sd.rec(int(sample_rate * max_duration), 
                           samplerate=sample_rate, 
                           channels=1, 
                           dtype='int16',
                           timeout=max_duration + 2)
        
        # Show that we're recording
        for i in range(max_duration):
            time.sleep(1)
            print(f"  {i+1}s...", end=" ", flush=True)
        
        print("\n✓ Recording complete")
        
        # Convert to WAV
        import io
        audio_bytes = io.BytesIO()
        sf.write(audio_bytes, audio_data, sample_rate, format='WAV', subtype='PCM_16')
        audio_bytes.seek(0)
        
        # Recognize speech
        print("Processing audio...")
        with sr.AudioFile(audio_bytes) as source:
            audio = recognizer.record(source)
        
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✓ You said: {text}")
        return text
        
    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

async def get_ai_response(text):
    """Get AI response"""
    if not client:
        return "AI not available. Please set API key."
    
    try:
        print("💭 Thinking...")
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": text}],
            max_tokens=300,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

async def execute_action(command):
    """Execute simple commands"""
    cmd = command.lower()
    
    if 'open word' in cmd or 'open microsoft word' in cmd:
        speak("Opening Word")
        try:
            subprocess.Popen("start winword.exe", shell=True)
            return True
        except:
            speak("Could not open Word")
            return False
    
    elif 'open chrome' in cmd or 'open google' in cmd:
        speak("Opening Chrome")
        try:
            webbrowser.open("https://www.google.com")
            return True
        except:
            return False
    
    elif 'open calculator' in cmd:
        speak("Opening Calculator")
        subprocess.Popen("calc.exe")
        return True
    
    elif 'open notepad' in cmd:
        speak("Opening Notepad")
        subprocess.Popen("notepad.exe")
        return True
    
    elif 'what time' in cmd:
        time_str = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_str}")
        return True
    
    elif 'take screenshot' in cmd or 'screenshot' in cmd:
        filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            speak(f"Screenshot saved as {filename}")
            return True
        except:
            speak("Could not take screenshot")
            return False
    
    return False

async def main():
    """Main assistant loop"""
    print("\n" + "=" * 80)
    print("💬 CONTINUOUS CALL MODE")
    print("=" * 80)
    print("Say 'hang up' or 'exit' to end the call")
    print("=" * 80 + "\n")
    
    speak("Hello! I'm now listening. How can I help?")
    
    call_active = True
    while call_active:
        try:
            # Listen for command
            command = listen()
            
            if not command:
                print("⏱ No command detected, continuing to listen...")
                continue
            
            # Check for exit
            if any(word in command.lower() for word in ['hang up', 'exit', 'goodbye', 'bye']):
                speak("Thank you. Goodbye!")
                call_active = False
                break
            
            print(f"\n📞 Command: {command}")
            
            # Try to execute action
            executed = await execute_action(command)
            
            if not executed:
                # Get AI response
                response = await get_ai_response(command)
                speak(response)
            
            print()
            
        except KeyboardInterrupt:
            print("\n👋 Call ended")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            speak("Sorry, there was an error. Please try again.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
