"""
Microphone Test and Troubleshooting
Quick test to verify your microphone is working
"""

print("="*70)
print("MICROPHONE TROUBLESHOOTING TOOL")
print("="*70)
print()

# Try to import speech_recognition
try:
    import speech_recognition as sr
    print("✅ SpeechRecognition library found!")
except ImportError:
    print("❌ SpeechRecognition not installed!")
    print("Install with: pip install SpeechRecognition")
    input("\nPress Enter to exit...")
    exit(1)

# List microphones
print("\nStep 1: Detecting microphones...")
print("-"*70)
try:
    mic_list = sr.Microphone.list_microphone_names()
    print(f"Found {len(mic_list)} microphone(s):\n")
    for index, name in enumerate(mic_list):
        print(f"  {index}: {name}")
    print()
except Exception as e:
    print(f"ERROR: Could not list microphones - {e}")
    print("\nPyAudio installation issue detected!")
    print("\nFOR WINDOWS - Try this:")
    print("  1. Download PyAudio wheel from:")
    print("     https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")
    print("  2. Install with: pip install PyAudio‑0.2.14‑cp314‑cp314‑win_amd64.whl")
    print("\nOR use alternative method:")
    print("  pip install sounddevice")
    print()

    # Try alternative method without PyAudio listing
    print("Attempting to test microphone anyway...")
    print()

    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("✅ Microphone access successful!")
            print("\nCalibrating for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            print(f"Energy threshold: {recognizer.energy_threshold}")
            print()

            print("🎤 SPEAK NOW! Say something (you have 5 seconds)...")
            print("Example: 'Testing one two three'")
            print()

            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Processing...")

            text = recognizer.recognize_google(audio)
            print()
            print("="*70)
            print("✅ SUCCESS!")
            print("="*70)
            print(f"\nI heard: '{text}'")
            print("\nYour microphone is working perfectly!")
            print("You can now use the voice agent.")
            print()
            input("\nPress Enter to exit...")
            exit(0)

    except Exception as test_error:
        print(f"\n❌ Microphone test failed: {test_error}")
        print("\nCheck:")
        print("  1. Microphone is plugged in")
        print("  2. Windows microphone privacy settings")
        print("  3. Microphone is not muted")
        print()
        input("\nPress Enter to exit...")
        exit(1)

# Test microphone (if listing worked)
print("Step 2: Testing microphone...")
print("-"*70)
recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print("Calibrating for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print(f"Energy threshold: {recognizer.energy_threshold}")
        print()

        print("🎤 SPEAK NOW! Say something (you have 5 seconds)...")
        print("Example: 'Testing one two three'")
        print()

        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        print("Processing...")

        text = recognizer.recognize_google(audio)
        print()
        print("="*70)
        print("✅ SUCCESS!")
        print("="*70)
        print(f"\nI heard: '{text}'")
        print("\nYour microphone is working perfectly!")
        print("You can now use the voice agent.")
        print()

except sr.WaitTimeoutError:
    print()
    print("="*70)
    print("❌ TIMEOUT!")
    print("="*70)
    print("\nNo speech detected. Possible issues:")
    print("  1. Microphone is muted")
    print("  2. Microphone volume too low")
    print("  3. Not speaking loud enough")
    print("  4. Wrong microphone selected")
    print("\nFixes:")
    print("  • Right-click speaker icon → Sounds → Recording")
    print("  • Make sure correct mic is set as default")
    print("  • Test microphone in Windows settings")
    print("  • Increase microphone volume/boost")
    print()

except sr.UnknownValueError:
    print()
    print("="*70)
    print("❌ UNCLEAR!")
    print("="*70)
    print("\nCould not understand what you said.")
    print("  • Speak more clearly")
    print("  • Speak louder")
    print("  • Reduce background noise")
    print()

except sr.RequestError as e:
    print()
    print("="*70)
    print("❌ CONNECTION ERROR!")
    print("="*70)
    print(f"\nError: {e}")
    print("\nCheck your internet connection.")
    print("Google Speech Recognition requires internet.")
    print()

except Exception as e:
    print()
    print("="*70)
    print("❌ ERROR!")
    print("="*70)
    print(f"\nError: {e}")
    print("\nPossible fixes:")
    print("  1. Check microphone is plugged in")
    print("  2. Grant Python microphone access:")
    print("     Windows Settings → Privacy → Microphone")
    print("  3. Reinstall packages:")
    print("     pip install --upgrade SpeechRecognition pyaudio")
    print()

input("\nPress Enter to exit...")
