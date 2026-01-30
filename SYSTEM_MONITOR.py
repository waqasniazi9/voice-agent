"""
VOICE ASSISTANT - SYSTEM MONITOR & CONNECTION MANAGER
Monitors all system connections and ensures reliable operation
"""

import os
import time
import subprocess
import sys

print("="*80)
print("🔧 VOICE ASSISTANT - SYSTEM CONNECTION MONITOR")
print("="*80)


def check_api_key():
    """Check if API key is configured"""
    print("\n1️⃣ Checking API Configuration...")

    deepseek = os.getenv("DEEPSEEK_API_KEY")
    openai = os.getenv("OPENAI_API_KEY")

    if deepseek:
        print("✓ DeepSeek API Key: FOUND")
        return True, "DeepSeek"
    elif openai:
        print("✓ OpenAI API Key: FOUND")
        return True, "OpenAI"
    else:
        print("❌ No API Key: NOT CONFIGURED")
        print("\nTo fix:")
        print(
            "  1. Get API key from https://api.deepseek.com or https://platform.openai.com")
        print("  2. Set environment variable:")
        print("     setx DEEPSEEK_API_KEY \"your-key-here\"")
        print("  3. Restart terminal")
        return False, None


def check_python_packages():
    """Check if required packages are installed"""
    print("\n2️⃣ Checking Python Packages...")

    required = {
        "sounddevice": "Audio capture",
        "soundfile": "Audio processing",
        "numpy": "Audio data",
        "speech_recognition": "Voice recognition",
        "pyttsx3": "Text-to-speech",
        "pyautogui": "Automation",
        "openai": "AI client"
    }

    missing = []

    for package, description in required.items():
        try:
            __import__(package)
            print(f"✓ {package}: INSTALLED ({description})")
        except ImportError:
            print(f"❌ {package}: MISSING ({description})")
            missing.append(package)

    if missing:
        print(f"\n⚠️ Missing packages: {', '.join(missing)}")
        print("\nTo install:")
        print(f"  pip install {' '.join(missing)}")
        return False

    return True


def check_microphone():
    """Check if microphone is available"""
    print("\n3️⃣ Checking Microphone...")

    try:
        import sounddevice as sd
        devices = sd.query_devices()
        default_input = sd.query_devices(kind='input')

        if default_input:
            print(f"✓ Microphone: FOUND")
            print(f"  Device: {default_input['name']}")
            print(f"  Channels: {default_input['max_input_channels']}")
            print(f"  Sample Rate: {default_input['default_samplerate']} Hz")
            return True
        else:
            print("❌ Microphone: NOT FOUND")
            print("\nTo fix:")
            print("  1. Connect a microphone")
            print("  2. Set as default in Windows Sound settings")
            print("  3. Check microphone permissions")
            return False
    except Exception as e:
        print(f"❌ Error checking microphone: {e}")
        return False


def check_internet():
    """Check internet connection"""
    print("\n4️⃣ Checking Internet Connection...")

    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        print("✓ Internet: CONNECTED")
        return True
    except OSError:
        print("❌ Internet: NOT CONNECTED")
        print("\nTo fix:")
        print("  1. Check WiFi/Ethernet connection")
        print("  2. Restart router if needed")
        return False


def test_google_api():
    """Test Google Speech Recognition API"""
    print("\n5️⃣ Testing Google Speech Recognition...")

    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()

        # Create a simple audio for testing
        print("  Creating test audio...")
        import io
        import soundfile as sf
        import numpy as np

        # Generate 1 second of silence
        audio_data = np.zeros(16000, dtype=np.int16)
        audio_bytes = io.BytesIO()
        sf.write(audio_bytes, audio_data, 16000,
                 format='WAV', subtype='PCM_16')
        audio_bytes.seek(0)

        with sr.AudioFile(audio_bytes) as source:
            audio = recognizer.record(source)

        # Try to recognize (will fail but tests API connection)
        try:
            recognizer.recognize_google(audio, language="en-US")
        except sr.UnknownValueError:
            # Expected - no actual speech
            print("✓ Google API: ACCESSIBLE (connection successful)")
            return True
        except sr.RequestError as e:
            print(f"❌ Google API: ERROR - {e}")
            return False

    except Exception as e:
        print(f"❌ Error testing Google API: {e}")
        return False


def test_ai_connection():
    """Test AI API connection"""
    print("\n6️⃣ Testing AI Connection...")

    has_key, provider = check_api_key()
    if not has_key:
        return False

    try:
        from openai import OpenAI

        if provider == "DeepSeek":
            client = OpenAI(
                api_key=os.getenv("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com/v1"
            )
            model = "deepseek-chat"
        else:
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            model = "gpt-4o-mini"

        print(f"  Testing {provider} API...")

        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "test"}],
            max_tokens=5
        )
        result = response.choices[0].message.content

        print(f"✓ {provider} AI: CONNECTED")
        print(f"  Response: {result}")
        return True

    except Exception as e:
        print(f"❌ AI Connection: FAILED - {e}")
        print("\nTo fix:")
        print("  1. Verify API key is correct")
        print("  2. Check internet connection")
        print("  3. Verify API account has credits")
        return False


def generate_status_report():
    """Generate comprehensive status report"""
    print("\n" + "="*80)
    print("📊 COMPREHENSIVE SYSTEM STATUS REPORT")
    print("="*80)

    results = {
        "API Key": check_api_key()[0],
        "Python Packages": check_python_packages(),
        "Microphone": check_microphone(),
        "Internet": check_internet(),
        "Google Speech API": test_google_api(),
        "AI Connection": test_ai_connection()
    }

    print("\n" + "="*80)
    print("SUMMARY:")
    print("="*80)

    all_good = True
    for component, status in results.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {component}: {'READY' if status else 'NEEDS ATTENTION'}")
        if not status:
            all_good = False

    print("="*80)

    if all_good:
        print("\n🎉 ALL SYSTEMS OPERATIONAL!")
        print("✓ Voice assistant is ready to use")
        print("\nRun: VOICE.bat to start")
    else:
        print("\n⚠️ SOME SYSTEMS NEED ATTENTION")
        print("Please fix the issues marked with ❌ above")
        print("\nThe assistant may still work with limited functionality")

    print("="*80)

    return all_good


def auto_fix_common_issues():
    """Attempt to fix common issues automatically"""
    print("\n" + "="*80)
    print("🔧 AUTO-FIX: Attempting to resolve common issues...")
    print("="*80)

    # Check and install missing packages
    print("\n1. Checking and installing missing packages...")
    try:
        required = ["sounddevice", "soundfile", "numpy", "speech_recognition",
                    "pyttsx3", "pyautogui", "openai"]

        for package in required:
            try:
                __import__(package)
            except ImportError:
                print(f"  Installing {package}...")
                subprocess.run([sys.executable, "-m", "pip", "install", package],
                               check=True, capture_output=True)
                print(f"  ✓ {package} installed")

        print("✓ All packages checked/installed")

    except Exception as e:
        print(f"❌ Error installing packages: {e}")

    # Check microphone permissions
    print("\n2. Checking microphone permissions...")
    print("  Please ensure microphone permissions are enabled in:")
    print("  Settings > Privacy > Microphone > Allow apps to access microphone")

    # Suggest API key setup if missing
    if not os.getenv("DEEPSEEK_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("\n3. API Key Setup Required:")
        print("  Get free API key from: https://platform.deepseek.com")
        print("  Then run: setx DEEPSEEK_API_KEY \"your-key-here\"")

    print("\n" + "="*80)


if __name__ == "__main__":
    print("\nStarting system diagnostics...\n")
    time.sleep(1)

    # Run auto-fix first
    auto_fix_common_issues()

    # Generate full status report
    print("\n")
    all_ready = generate_status_report()

    # Offer to start assistant if everything is ready
    if all_ready:
        print("\n" + "="*80)
        response = input(
            "\nStart voice assistant now? (y/n): ").strip().lower()
        if response == 'y':
            print("\n🚀 Starting voice assistant...")
            script_dir = os.path.dirname(os.path.abspath(__file__))
            voice_script = os.path.join(script_dir, "voice_simple.py")
            python_exe = r"C:\Users\OTS\Downloads\autogen-main\.venv\Scripts\python.exe"
            subprocess.run([python_exe, voice_script])
    else:
        print("\n💡 TIP: Run this monitor again after fixing issues")
        print("Command: python SYSTEM_MONITOR.py")

    input("\nPress Enter to exit...")
