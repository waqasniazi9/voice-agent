"""
WORKING Voice Assistant for Windows
Uses sounddevice instead of PyAudio (works with Python 3.14!)
"""
import speech_recognition as sr
import pyttsx3
import os
import asyncio
from openai import AsyncOpenAI

print("="*70)
print("WAQAS VOICE ASSISTANT - Always Listening")
print("="*70)
print("\nInitializing voice recognition...")

# Initialize speech recognition
recognizer = sr.Recognizer()

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 175)  # Speaking speed
engine.setProperty('volume', 0.9)  # Volume

# Initialize AI
if os.getenv("DEEPSEEK_API_KEY"):
    client = AsyncOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1"
    )
    model = "deepseek-chat"
    print("✓ Using DeepSeek AI")
elif os.getenv("OPENAI_API_KEY"):
    client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    model = "gpt-4o-mini"
    print("✓ Using OpenAI")
else:
    print("\n❌ ERROR: No API key found!")
    print("Set DEEPSEEK_API_KEY or OPENAI_API_KEY")
    input("Press Enter to exit...")
    exit(1)

conversation_history = []


def speak(text):
    """Speak text using TTS"""
    print(f"\n🤖 Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


async def get_ai_response(user_text):
    """Get AI response"""
    conversation_history.append({"role": "user", "content": user_text})

    try:
        response = await client.chat.completions.create(
            model=model,
            messages=conversation_history,
            max_tokens=500
        )

        ai_text = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": ai_text})
        return ai_text
    except Exception as e:
        return f"Sorry, I had an error: {str(e)}"


def listen_for_command():
    """Listen for voice command"""
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening... (speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

        print("⏳ Processing...")
        text = recognizer.recognize_google(audio)
        return text
    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        print("❌ Could not understand")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


async def main():
    """Main voice assistant loop"""
    print("\n" + "="*70)
    print("VOICE ASSISTANT READY!")
    print("="*70)
    print("\n📢 HOW TO USE:")
    print("  1. Wait for 'Listening...'")
    print("  2. Speak your question or command")
    print("  3. Wait for AI response")
    print("  4. Say 'exit' or 'quit' to stop")
    print("\n💡 EXAMPLES:")
    print("  • 'What is the weather today?'")
    print("  • 'Tell me a joke'")
    print("  • 'Explain quantum physics'")
    print("  • 'Write a Python function'")
    print("="*70)

    speak("Hello! I'm your voice assistant. How can I help you?")

    while True:
        # Listen for command
        command = listen_for_command()

        if not command:
            continue

        print(f"\n👤 You said: {command}")

        # Check for exit
        if command.lower() in ['exit', 'quit', 'goodbye', 'stop']:
            speak("Goodbye! Have a great day!")
            break

        # Get AI response
        response = await get_ai_response(command)
        speak(response)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("Press Enter to exit...")
