#!/usr/bin/env python3
"""
WORKING VOICE ASSISTANT - Reliable & Simple
No complex features, just pure functionality
"""

import os
import sys
import subprocess
import asyncio
import time
from datetime import datetime

# Speech to Text
try:
    import speech_recognition as sr
    print("✓ Speech Recognition loaded")
except:
    print("❌ Install: pip install SpeechRecognition")
    sys.exit(1)

# Text to Speech
try:
    import pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('rate', 165)
    print("✓ Text-to-Speech loaded")
except:
    print("❌ Install: pip install pyttsx3")
    engine = None

# AI
try:
    from openai import AsyncOpenAI
    print("✓ OpenAI loaded")
except:
    print("❌ Install: pip install openai")
    AsyncOpenAI = None

# Web
try:
    import webbrowser
    print("✓ Web Browser available")
except:
    pass

try:
    import pyautogui
    print("✓ PyAutoGUI available")
except:
    pyautogui = None

print("\n" + "="*80)
print("🚀 WORKING VOICE ASSISTANT")
print("="*80 + "\n")

# Setup AI
ai_client = None
model = None

if AsyncOpenAI:
    api_key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
    if api_key:
        if os.getenv("DEEPSEEK_API_KEY"):
            ai_client = AsyncOpenAI(
                api_key=os.getenv("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com/v1"
            )
            model = "deepseek-chat"
            print("✓ Using DeepSeek AI")
        else:
            ai_client = AsyncOpenAI(api_key=api_key)
            model = "gpt-4o-mini"
            print("✓ Using OpenAI")
    else:
        print("⚠ No API key - AI features disabled")

# Setup recognizer
recognizer = sr.Recognizer()
recognizer.energy_threshold = 4000
recognizer.dynamic_energy_threshold = True

def speak(text):
    """Speak text"""
    print(f"🤖 {text}")
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass

def listen():
    """Listen for voice input"""
    print("🎤 Listening...")
    try:
        with sr.Microphone() as source:
            # Listen with 30 second timeout
            audio = recognizer.listen(source, timeout=30, phrase_time_limit=15)
            print("⏳ Processing...")
            text = recognizer.recognize_google(audio, language="en-US")
            print(f"✓ You: {text}")
            return text
    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
        return None
    except sr.Timeout:
        print("⏱ Timeout - no input")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

async def get_ai_response(text):
    """Get AI response"""
    if not ai_client or not model:
        return "AI not available"
    
    try:
        print("💭 Thinking...")
        response = await ai_client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": text}],
            max_tokens=200,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

async def handle_command(command):
    """Handle voice commands"""
    cmd = command.lower()
    
    # Open applications
    if 'open word' in cmd or 'microsoft word' in cmd:
        speak("Opening Microsoft Word")
        try:
            os.startfile("winword.exe")
            await asyncio.sleep(2)
            return
        except:
            try:
                subprocess.Popen("winword.exe")
                await asyncio.sleep(2)
                return
            except:
                speak("Could not open Word")
                return
    
    if 'open chrome' in cmd or 'open google' in cmd:
        speak("Opening Chrome")
        try:
            webbrowser.open("https://www.google.com")
            return
        except:
            speak("Could not open browser")
            return
    
    if 'open notepad' in cmd:
        speak("Opening Notepad")
        subprocess.Popen("notepad.exe")
        return
    
    if 'open calculator' in cmd or 'open calc' in cmd:
        speak("Opening Calculator")
        subprocess.Popen("calc.exe")
        return
    
    if 'open excel' in cmd:
        speak("Opening Excel")
        try:
            subprocess.Popen("excel.exe")
        except:
            speak("Excel not found")
        return
    
    # System info
    if 'what time' in cmd or 'current time' in cmd:
        time_str = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_str}")
        return
    
    if 'what date' in cmd or 'today' in cmd:
        date_str = datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {date_str}")
        return
    
    # Web search
    if 'search' in cmd or 'google' in cmd:
        query = cmd.replace('search for', '').replace('search', '').replace('google', '').strip()
        if query:
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return
    
    if 'youtube' in cmd:
        query = cmd.replace('youtube', '').replace('search', '').strip()
        if query:
            speak(f"Searching YouTube for {query}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
            return
    
    # Screenshot
    if 'screenshot' in cmd or 'take picture' in cmd:
        if pyautogui:
            try:
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                pyautogui.screenshot(filename)
                speak(f"Screenshot saved: {filename}")
                return
            except:
                speak("Could not take screenshot")
                return
    
    # Volume control
    if 'volume up' in cmd:
        speak("Increasing volume")
        if pyautogui:
            for _ in range(5):
                pyautogui.press('volumeup')
        return
    
    if 'volume down' in cmd:
        speak("Decreasing volume")
        if pyautogui:
            for _ in range(5):
                pyautogui.press('volumedown')
        return
    
    if 'mute' in cmd:
        speak("Toggling mute")
        if pyautogui:
            pyautogui.press('volumemute')
        return
    
    # Type text
    if cmd.startswith('type '):
        text_to_type = cmd.replace('type ', '', 1)
        if pyautogui:
            speak(f"Typing: {text_to_type}")
            await asyncio.sleep(1)
            pyautogui.write(text_to_type)
            return
    
    # Default: ask AI
    if ai_client:
        response = await get_ai_response(command)
        speak(response)
    else:
        speak("I don't understand. Please try another command or set up AI.")

async def main():
    """Main loop"""
    print("📞 CONTINUOUS CALL MODE - Always Listening")
    print("="*80)
    print("Say 'hang up', 'exit', or 'quit' to end call")
    print("="*80 + "\n")
    
    speak("Hello! I'm now connected and listening. How can I help you?")
    
    while True:
        try:
            command = listen()
            
            if not command:
                print("⏭ Waiting for command...\n")
                continue
            
            # Check for exit
            if any(word in command.lower() for word in ['hang up', 'exit', 'quit', 'goodbye', 'bye']):
                speak("Thank you for calling. Goodbye!")
                break
            
            print()
            await handle_command(command)
            print()
            
        except KeyboardInterrupt:
            print("\n👋 Call ended by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")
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
