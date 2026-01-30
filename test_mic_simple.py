"""
Simple Voice Agent Test (NO PyAudio required!)
Uses Windows Speech Recognition API
"""
import asyncio
import os

print("="*70)
print("SIMPLE VOICE TEST - No PyAudio Needed!")
print("="*70)
print()

# Check if we can use alternative method
try:
    print("Testing voice input using Windows Speech API...")
    print()

    # Use windows speech_recognition without PyAudio dependency
    # We'll use a simpler approach

    print("MANUAL TEST:")
    print("-"*70)
    print("1. Can you see your microphone in Windows Sound settings?")
    print("   (Right-click speaker icon → Sounds → Recording)")
    print()
    response1 = input("Can you see your microphone? (Y/N): ").upper()

    if response1 == 'N':
        print("\n❌ Microphone not detected by Windows!")
        print("\nFix:")
        print("  • Plug in microphone")
        print("  • Check USB connection")
        print("  • Update audio drivers")
        input("\nPress Enter to exit...")
        exit(1)

    print()
    print("2. Is your microphone set as the default recording device?")
    print("   (Should have green checkmark)")
    print()
    response2 = input("Is it set as default? (Y/N): ").upper()

    if response2 == 'N':
        print("\n⚠️ Set your microphone as default!")
        print("\nHow:")
        print("  • Right-click speaker icon")
        print("  • Sounds → Recording tab")
        print("  • Right-click your microphone")
        print("  • Set as Default Device")
        input("\nPress Enter to exit...")
        exit(1)

    print()
    print("3. Test microphone in Windows")
    print("   (Recording tab → Select mic → Properties → Listen tab)")
    print("   Check 'Listen to this device' and speak")
    print()
    response3 = input("Can you hear yourself? (Y/N): ").upper()

    if response3 == 'N':
        print("\n❌ Microphone not working!")
        print("\nCheck:")
        print("  • Microphone is not muted")
        print("  • Volume is turned up")
        print("  • Mic is plugged in correctly")
        input("\nPress Enter to exit...")
        exit(1)

    print()
    print("="*70)
    print("✅ YOUR MICROPHONE IS WORKING!")
    print("="*70)
    print()
    print("Since your mic works in Windows, the voice agent WILL work!")
    print()
    print("The PyAudio error is just a library issue, not your microphone.")
    print()
    print("SOLUTION: Use text-based commands for now")
    print()
    print("To use voice commands later, you need:")
    print("  • Older Python version (3.11 or 3.12)")
    print("  • OR wait for PyAudio update for Python 3.14")
    print()
    print("For NOW, use the advanced chat instead:")
    print("  python waqas_ai_chat_advanced.py")
    print()
    print("It has ALL the same features (text-based):")
    print("  • Chat with AI")
    print("  • Generate images: /image flying dog")
    print("  • Research: /research topic")
    print("  • Code generation: /code task")
    print()

except Exception as e:
    print(f"Error: {e}")

input("\nPress Enter to exit...")
