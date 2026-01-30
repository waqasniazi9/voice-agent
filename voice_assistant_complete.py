"""
COMPLETE VOICE ASSISTANT - All Features Combined
================================================================================
Features:
- System diagnostics and monitoring
- Voice recognition (Google Speech API)
- Text-to-speech (pyttsx3)
- Bilingual support (English + Urdu)
- Application automation (PyAutoGUI)
- AI chat (DeepSeek/OpenAI)
- Call-style continuous interaction
- Auto-reconnection and error recovery
- Health status monitoring

Author: Combined from multiple modules
Version: 1.0 Complete
================================================================================
"""

import subprocess
import os
import asyncio
import sys
import time
import tempfile
import wave
import io
import socket
from openai import AsyncOpenAI

print("=" * 80)
print("🎙️ COMPLETE VOICE ASSISTANT - ALL FEATURES")
print("=" * 80)
print("\nInitializing all systems...")

# ============================================================================
# SYSTEM IMPORTS AND INITIALIZATION
# ============================================================================

# Try to import automation libraries
try:
    import pyautogui
    pyautogui.FAILSAFE = True  # Move mouse to corner to stop
    automation_available = True
    print("✓ Application automation loaded (PyAutoGUI)")
except ImportError:
    automation_available = False
    print("⚠ Automation not available - install: pip install pyautogui")

# Try to import audio libraries
try:
    import sounddevice as sd
    import soundfile as sf
    import numpy as np
    audio_lib = "sounddevice"
    print("✓ High-quality audio capture loaded (sounddevice)")
except ImportError:
    audio_lib = "none"
    print("⚠ Using basic audio capture - install: pip install sounddevice soundfile")

# Try to import speech recognition
try:
    import speech_recognition as sr
    # Check if we can create a recognizer without PyAudio error
    speech_lib_available = True
    recognizer = sr.Recognizer()

    # Test if microphone works - speech_recognition will try to use PyAudio
    # If PyAudio is not available, we'll catch it here
    try:
        # This will fail if PyAudio is missing
        mic_list = sr.Microphone.list_microphone_names()
        print("✓ Google Speech Recognition loaded")
    except Exception as mic_error:
        # PyAudio is missing, but we can still use speech recognition with audio files
        print("⚠ PyAudio not found - microphone access limited")
        print("  Note: Install PyAudio for microphone support or use sounddevice fallback")
        speech_lib_available = True  # We can still use it with recorded audio
except ImportError:
    speech_lib_available = False
    recognizer = None
    print("⚠ Speech recognition not available - install: pip install SpeechRecognition")

# Try to import text-to-speech
try:
    import pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('rate', 165)
    engine.setProperty('volume', 0.95)
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    tts_available = True
    print("✓ Text-to-speech ready")
except Exception as e:
    tts_available = False
    engine = None
    print(f"⚠ TTS not available - install: pip install pyttsx3")

# Initialize AI Client
if os.getenv("DEEPSEEK_API_KEY"):
    client = AsyncOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1"
    )
    model = "deepseek-chat"
    ai_provider = "DeepSeek"
    print("✓ Using DeepSeek AI")
elif os.getenv("OPENAI_API_KEY"):
    client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    model = "gpt-4o-mini"
    ai_provider = "OpenAI"
    print("✓ Using OpenAI")
else:
    print("\n❌ ERROR: No API key found!")
    print("Set DEEPSEEK_API_KEY or OPENAI_API_KEY environment variable")
    print("\nExample: setx DEEPSEEK_API_KEY \"your-key-here\"")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Global variables
conversation_history = []
current_language = "auto"  # auto, en-US, ur-PK
call_active = False
current_task_steps = []
waiting_for_next_step = False

# System status tracking
system_status = {
    "audio": False,
    "speech_recognition": False,
    "ai_api": False,
    "automation": False,
    "internet": False,
    "last_check": None
}


# ============================================================================
# SYSTEM DIAGNOSTICS AND MONITORING
# ============================================================================

def check_internet():
    """Check internet connection"""
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False


def check_microphone():
    """Check if microphone is available"""
    try:
        if audio_lib == "sounddevice":
            devices = sd.query_devices()
            default_input = sd.query_devices(kind='input')
            if default_input:
                return True, default_input['name']
        return False, None
    except Exception:
        return False, None


async def test_ai_connection():
    """Test AI API connection"""
    try:
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "test"}],
            max_tokens=5
        )
        return True
    except Exception:
        return False


def validate_connections():
    """Validate all system connections and report status"""
    print("\n" + "=" * 80)
    print("🔍 VALIDATING SYSTEM CONNECTIONS...")
    print("=" * 80)

    # Check Audio System
    try:
        if audio_lib == "sounddevice":
            has_mic, mic_name = check_microphone()
            if has_mic:
                system_status["audio"] = True
                print(f"✓ Audio System: CONNECTED")
                print(f"  Microphone: {mic_name}")
            else:
                print("⚠ Audio System: No microphone detected")
        else:
            system_status["audio"] = True
            print("✓ Audio System: Available (basic mode)")
    except Exception as e:
        print(f"❌ Audio System: ERROR - {e}")
        system_status["audio"] = False

    # Check Speech Recognition
    if speech_lib_available:
        system_status["speech_recognition"] = True
        print("✓ Speech Recognition: READY")
    else:
        print("❌ Speech Recognition: NOT AVAILABLE")
        system_status["speech_recognition"] = False

    # Check Internet
    if check_internet():
        system_status["internet"] = True
        print("✓ Internet: CONNECTED")
    else:
        system_status["internet"] = False
        print("❌ Internet: NOT CONNECTED")

    # Check AI API
    print(f"  Testing {ai_provider} API...")
    try:
        loop = asyncio.get_event_loop()
        ai_connected = loop.run_until_complete(test_ai_connection())
        if ai_connected:
            system_status["ai_api"] = True
            print(f"✓ AI API ({ai_provider}): CONNECTED")
        else:
            system_status["ai_api"] = False
            print(f"❌ AI API: CONNECTION FAILED")
    except Exception as e:
        system_status["ai_api"] = False
        print(f"❌ AI API: ERROR - {e}")

    # Check Automation
    if automation_available:
        system_status["automation"] = True
        print("✓ Automation: READY (PyAutoGUI)")
    else:
        print("⚠ Automation: NOT AVAILABLE")

    system_status["last_check"] = time.time()

    # Summary
    print("\n" + "=" * 80)
    all_ready = all([
        system_status["audio"],
        system_status["speech_recognition"],
        system_status["ai_api"],
        system_status["internet"]
    ])

    if all_ready:
        print("✅ ALL CRITICAL SYSTEMS OPERATIONAL!")
        if not automation_available:
            print("⚠ Note: Automation features limited")
    else:
        print("⚠️ SOME SYSTEMS NEED ATTENTION")
        print("The assistant may work with limited functionality")

    print("=" * 80 + "\n")
    return all_ready


# ============================================================================
# SPEECH AND TEXT-TO-SPEECH FUNCTIONS
# ============================================================================

def speak(text, priority="normal"):
    """Speak text using TTS with visual feedback"""
    if priority == "high":
        print(f"\n🤖 AI Assistant: {text}")
    else:
        print(f"🤖 {text}")

    if tts_available and engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"⚠ TTS Error: {e}")


def detect_language(text):
    """Detect if text is primarily Urdu or English"""
    urdu_chars = sum(1 for char in text if '\u0600' <= char <= '\u06FF')
    total_chars = len(text.replace(' ', ''))

    if total_chars == 0:
        return "en-US"

    urdu_ratio = urdu_chars / total_chars
    return "ur-PK" if urdu_ratio > 0.3 else "en-US"


def listen_with_google():
    """Listen for voice using Google Speech Recognition (bilingual support)"""
    if not speech_lib_available:
        print("❌ Speech recognition not available")
        return None, None

    try:
        # Use sounddevice to record audio instead of PyAudio
        if audio_lib == "sounddevice":
            print("\n🎤 Listening... (speak in English or Urdu)")

            # Recording parameters
            duration = 10  # Maximum recording duration
            sample_rate = 16000

            # Record audio
            audio_data = sd.rec(int(duration * sample_rate),
                                samplerate=sample_rate,
                                channels=1,
                                dtype='int16')

            # Wait for recording or stop on silence detection (simplified)
            print("⏳ Recording... (speak now)")
            import threading
            import time

            # Simple voice activity detection - record for up to 10 seconds
            # but stop after 2 seconds of silence
            start_time = time.time()
            last_sound_time = start_time
            silence_threshold = 500  # Adjust based on your environment

            while time.time() - start_time < duration:
                sd.wait(100)  # Wait 100ms
                # Check if there's significant audio
                if len(audio_data) > 0:
                    current_frame = audio_data[int((time.time() - start_time) * sample_rate):int(
                        (time.time() - start_time) * sample_rate) + sample_rate//10]
                    if len(current_frame) > 0 and np.abs(current_frame).mean() > silence_threshold:
                        last_sound_time = time.time()

                    # If 2 seconds of silence, stop recording
                    if time.time() - last_sound_time > 2.0 and time.time() - start_time > 1.0:
                        break

            sd.stop()

            # Convert to AudioData format for speech_recognition
            audio_bytes = io.BytesIO()
            sf.write(audio_bytes, audio_data, sample_rate,
                     format='WAV', subtype='PCM_16')
            audio_bytes.seek(0)

            # Use speech_recognition with the recorded audio file
            with sr.AudioFile(audio_bytes) as source:
                audio = recognizer.record(source)

        else:
            # Fallback to PyAudio if sounddevice not available
            with sr.Microphone() as source:
                print("\n🎤 Listening... (speak in English or Urdu)")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(
                    source, timeout=10, phrase_time_limit=15)

        print("⏳ Processing speech...")

        # Try to recognize based on current language setting
        if current_language == "auto":
            # Try English first
            try:
                text_en = recognizer.recognize_google(audio, language="en-US")
                detected_lang = "en-US"
                text = text_en
            except:
                # Try Urdu
                try:
                    text_ur = recognizer.recognize_google(
                        audio, language="ur-PK")
                    detected_lang = "ur-PK"
                    text = text_ur
                except:
                    print("❌ Could not understand in either language")
                    return None, None
        else:
            # Use specified language
            text = recognizer.recognize_google(
                audio, language=current_language)
            detected_lang = current_language

        # Display recognized text
        lang_emoji = "🇵🇰" if detected_lang == "ur-PK" else "🇺🇸"
        print(f"✓ {lang_emoji} You said: {text}")

        return text, detected_lang

    except sr.WaitTimeoutError:
        print("⏱ No speech detected (timeout)")
        return None, None
    except sr.UnknownValueError:
        print("❌ Could not understand the audio")
        return None, None
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"   If you're missing PyAudio, the sounddevice fallback should work")
        return None, None


# ============================================================================
# AI INTERACTION FUNCTIONS
# ============================================================================

async def get_ai_response(user_text, language="auto", detected_lang=None):
    """Get AI response with bilingual support"""
    # Add language context to system message if needed
    system_message = {
        "role": "system",
        "content": """You are a helpful bilingual AI assistant that speaks both English and Urdu.
        - Respond in the same language the user speaks
        - If user speaks Urdu (اردو), respond in Urdu
        - If user speaks English, respond in English
        - Keep responses concise and natural
        - For automation tasks, be specific and actionable"""
    }

    # Build conversation with system message
    messages = [system_message] + conversation_history + [
        {"role": "user", "content": user_text}
    ]

    try:
        response = await client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=500,
            temperature=0.7
        )

        ai_text = response.choices[0].message.content

        # Add to conversation history
        conversation_history.append({"role": "user", "content": user_text})
        conversation_history.append({"role": "assistant", "content": ai_text})

        # Keep conversation history manageable
        if len(conversation_history) > 20:
            conversation_history.pop(0)
            conversation_history.pop(0)

        return ai_text

    except Exception as e:
        error_msg = f"Sorry, AI error: {str(e)}"
        if detected_lang == "ur-PK":
            error_msg = f"معذرت، خرابی: {str(e)}"
        print(f"❌ AI Error: {e}")
        return error_msg


# ============================================================================
# AUTOMATION AND ACTION EXECUTION
# ============================================================================

async def execute_action(command, retry_count=0):
    """Execute automation actions based on voice commands"""
    if not automation_available:
        return False

    command_lower = command.lower()
    action_executed = False

    try:
        # Application launching
        if 'open chrome' in command_lower or 'کروم کھولو' in command:
            speak("Opening Chrome browser")
            os.startfile("chrome")
            action_executed = True

        elif 'open notepad' in command_lower or 'نوٹ پیڈ کھولو' in command:
            speak("Opening Notepad")
            os.system("notepad")
            action_executed = True

        elif 'open calculator' in command_lower or 'کیلکولیٹر کھولو' in command:
            speak("Opening Calculator")
            os.system("calc")
            action_executed = True

        elif 'open file explorer' in command_lower or 'فائل ایکسپلورر کھولو' in command:
            speak("Opening File Explorer")
            os.system("explorer")
            action_executed = True

        elif 'open settings' in command_lower or 'سیٹنگز کھولو' in command:
            speak("Opening Windows Settings")
            os.system("start ms-settings:")
            action_executed = True

        # Mouse and keyboard automation
        elif 'click' in command_lower and automation_available:
            speak("Clicking mouse")
            pyautogui.click()
            action_executed = True

        elif 'type' in command_lower and automation_available:
            # Extract text to type
            text_to_type = command_lower.split('type', 1)[1].strip()
            if text_to_type:
                speak(f"Typing: {text_to_type}")
                pyautogui.write(text_to_type)
                action_executed = True

        elif 'press enter' in command_lower and automation_available:
            speak("Pressing Enter")
            pyautogui.press('enter')
            action_executed = True

        elif 'screenshot' in command_lower and automation_available:
            speak("Taking screenshot")
            screenshot = pyautogui.screenshot()
            filename = f"screenshot_{int(time.time())}.png"
            screenshot.save(filename)
            speak(f"Screenshot saved as {filename}")
            action_executed = True

        # System commands
        elif 'shutdown' in command_lower or 'بند کرو کمپیوٹر' in command:
            speak("Shutting down in 30 seconds. Say cancel to stop.")
            os.system("shutdown /s /t 30")
            action_executed = True

        elif 'cancel shutdown' in command_lower or 'منسوخ کرو' in command:
            speak("Shutdown cancelled")
            os.system("shutdown /a")
            action_executed = True

        elif 'restart' in command_lower or 'دوبارہ شروع کرو' in command:
            speak("Restarting in 30 seconds")
            os.system("shutdown /r /t 30")
            action_executed = True

        # Volume control (Windows specific)
        elif 'volume up' in command_lower or 'آواز بڑھاؤ' in command:
            speak("Increasing volume")
            for _ in range(5):
                pyautogui.press('volumeup')
            action_executed = True

        elif 'volume down' in command_lower or 'آواز کم کرو' in command:
            speak("Decreasing volume")
            for _ in range(5):
                pyautogui.press('volumedown')
            action_executed = True

        elif 'mute' in command_lower or 'خاموش کرو' in command:
            speak("Muting")
            pyautogui.press('volumemute')
            action_executed = True

        return action_executed

    except Exception as e:
        print(f"❌ Action execution error: {e}")
        return False


# ============================================================================
# MAIN ASSISTANT MODES
# ============================================================================

async def conversation_mode():
    """Standard conversation mode with AI"""
    global current_language

    print("\n" + "=" * 80)
    print("💬 CONVERSATION MODE")
    print("=" * 80)
    print("\n📢 Instructions:")
    print("  • Speak naturally in English or Urdu")
    print("  • Ask questions or give commands")
    print("  • Say 'exit', 'quit', or 'خدا حافظ' to stop")
    print("  • Say 'change language' to cycle language modes")
    print("=" * 80 + "\n")

    while True:
        try:
            # Listen for command
            command, detected_lang = listen_with_google()

            if not command:
                continue

            is_urdu_text = detected_lang == "ur-PK"

            # Check for language change commands
            if 'change language' in command.lower() or 'زبان تبدیل' in command.lower():
                if current_language == "auto":
                    current_language = "en-US"
                    speak("Language switched to English only")
                elif current_language == "en-US":
                    current_language = "ur-PK"
                    speak("زبان اردو میں تبدیل ہو گئی")
                else:
                    current_language = "auto"
                    speak("Auto-detect mode - Both English and Urdu")
                continue

            # Check for exit (bilingual)
            exit_commands = ['exit', 'quit', 'goodbye', 'stop',
                             'bye', 'خدا حافظ', 'بند کرو', 'رکو', 'الوداع']
            if any(cmd in command.lower() for cmd in exit_commands):
                if is_urdu_text:
                    speak("خدا حافظ! اللہ حافظ! آپ کا دن اچھا گزرے")
                else:
                    speak("Goodbye! Have a great day!")
                break

            # Try to execute action first
            action_executed = await execute_action(command)

            if action_executed:
                print("✅ Action completed successfully")
            else:
                # No action matched - get AI response
                lang_emoji = "🇵🇰" if detected_lang == "ur-PK" else "🇺🇸"
                print(f"💭 {lang_emoji} Getting AI response...")

                response = await get_ai_response(command, current_language, detected_lang)
                speak(response)

        except KeyboardInterrupt:
            print("\n\n⏭ Skipping to next...")
            continue
        except Exception as e:
            print(f"❌ Error: {e}")
            speak("Sorry, I encountered an error. Please try again.")


async def call_mode():
    """Phone call-style continuous interaction mode"""
    global call_active, waiting_for_next_step

    print("\n" + "=" * 80)
    print("📞 CALL MODE - Continuous Connection")
    print("=" * 80)
    print("\n📢 Instructions:")
    print("  • Natural phone call experience")
    print("  • AI guides you step-by-step")
    print("  • Say 'next' to proceed with tasks")
    print("  • Say 'hang up' or 'end call' to exit")
    print("=" * 80 + "\n")

    call_active = True
    speak("Hello! I'm your AI assistant. How can I help you today?")

    while call_active:
        try:
            command, detected_lang = listen_with_google()

            if not command:
                continue

            # Check for hang up
            if any(word in command.lower() for word in ['hang up', 'end call', 'disconnect', 'خدا حافظ']):
                speak("Thank you for calling. Goodbye!")
                call_active = False
                break

            # Check for next step
            if waiting_for_next_step and 'next' in command.lower():
                if current_task_steps:
                    step = current_task_steps.pop(0)
                    speak(f"Step: {step}")
                    await execute_action(step)
                    if not current_task_steps:
                        speak("All steps completed!")
                        waiting_for_next_step = False
                else:
                    speak("No more steps")
                    waiting_for_next_step = False
                continue

            # Get AI response in call context
            response = await get_ai_response(command, "auto", detected_lang)
            speak(response)

        except KeyboardInterrupt:
            print("\n\n⏭ Skipping...")
            continue
        except Exception as e:
            print(f"❌ Error: {e}")
            speak("Sorry, there was an error. Could you repeat that?")


# ============================================================================
# MAIN PROGRAM
# ============================================================================

async def main():
    """Main program loop"""
    print("\n" + "=" * 80)
    print("🚀 INITIALIZING COMPLETE VOICE ASSISTANT")
    print("=" * 80)

    # Validate all connections first
    all_ready = validate_connections()

    if not all_ready:
        print("\n⚠️ Warning: Some systems are not ready")
        response = input("Continue anyway? (y/n): ").strip().lower()
        if response != 'y':
            print("Exiting...")
            return

    # Main menu
    while True:
        print("\n" + "=" * 80)
        print("MAIN MENU - Choose Mode:")
        print("=" * 80)
        print("1. 💬 Conversation Mode (Standard chat with AI)")
        print("2. 📞 Call Mode (Continuous connection)")
        print("3. 🔍 System Diagnostics (Check all systems)")
        print("4. ❌ Exit")
        print("=" * 80)

        choice = input("\nEnter choice (1-4): ").strip()

        if choice == "1":
            await conversation_mode()
        elif choice == "2":
            await call_mode()
        elif choice == "3":
            validate_connections()
        elif choice == "4":
            print("\n👋 Goodbye!")
            speak("Goodbye! Have a great day!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user")
    except Exception as e:
        print(f"\n❌ Fatal Error: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")
