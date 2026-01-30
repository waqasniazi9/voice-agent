"""
Waqas Niazi Voice-Activated AI Agent
Always-On Voice Assistant for Windows

Author: Waqas Niazi
Version: 1.0.0 - Voice Edition

Features:
- Always listening for voice commands
- Wake word activation ("Hey Waqas" or "Waqas")
- Voice responses
- System automation
- Auto-start with Windows
- Background service mode
"""
import asyncio
import os
import sys
import threading
import subprocess
from datetime import datetime
from pathlib import Path
import json
import time

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass


class VoiceAgent:
    """Voice-activated AI agent"""

    def __init__(self):
        self.name = "Waqas Voice Agent"
        self.version = "1.0.0"
        self.listening = False
        self.wake_words = ["hey waqas", "waqas", "ok waqas"]
        self.running = True

        # API settings (reuse from chat)
        if os.getenv("DEEPSEEK_API_KEY"):
            self.model = "deepseek-chat"
            self.base_url = "https://api.deepseek.com/v1"
            self.api_key = os.getenv("DEEPSEEK_API_KEY")
            self.provider = "DeepSeek"
        elif os.getenv("GITHUB_TOKEN"):
            self.model = "gpt-4o"
            self.base_url = "https://models.inference.ai.azure.com"
            self.api_key = os.getenv("GITHUB_TOKEN")
            self.provider = "GitHub"
        else:
            self.model = "gpt-4o"
            self.base_url = None
            self.api_key = os.getenv("OPENAI_API_KEY")
            self.provider = "OpenAI"

        # Config
        self.config_dir = Path.home() / ".waqas_niazi_voice"
        self.config_dir.mkdir(exist_ok=True)

        # Initialize speech components
        self.recognizer = None
        self.tts_engine = None
        self.microphone = None

        self.setup_speech()

    def setup_speech(self):
        """Initialize speech recognition and TTS"""
        try:
            import speech_recognition as sr
            self.recognizer = sr.Recognizer()

            # Try to list microphones (will fail if PyAudio not installed)
            try:
                print("\n[MICROPHONES] Available microphones:")
                for index, name in enumerate(sr.Microphone.list_microphone_names()):
                    print(f"  {index}: {name}")

                self.microphone = sr.Microphone()

                # Adjust for ambient noise
                print("\n[VOICE] Calibrating microphone for ambient noise...")
                print("[VOICE] Please be quiet for 2 seconds...")
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(
                        source, duration=2)
                    print(
                        f"[VOICE] Energy threshold set to: {self.recognizer.energy_threshold}")
                print("[VOICE] Microphone ready!")

            except OSError as e:
                if "PyAudio" in str(e) or "No Default Input Device" in str(e):
                    print("\n" + "="*70)
                    print("[ERROR] PyAudio not installed or microphone not found!")
                    print("="*70)
                    print("\nPyAudio is required for microphone access.")
                    print(
                        "\nPROBLEM: You have Python 3.14, but PyAudio doesn't support it yet.")
                    print("\nSOLUTIONS:")
                    print("  1. Use text chat instead: RUN_CHAT.bat")
                    print("  2. Downgrade to Python 3.12 for voice features")
                    print("\nFor now, voice commands won't work.")
                    print("Use the text-based chat - it has ALL the same features!")
                    print("="*70 + "\n")
                    self.recognizer = None
                    self.microphone = None
                else:
                    raise

        except ImportError as e:
            print("\n" + "="*70)
            print("[ERROR] speech_recognition not installed!")
            print("="*70)
            print("Install with: pip install SpeechRecognition")
            print("="*70 + "\n")
            self.recognizer = None
        except Exception as e:
            print(f"[ERROR] Microphone setup failed: {e}")
            print("\nFalling back to text-only mode.")
            print("Use RUN_CHAT.bat for text-based chat instead.\n")
            self.recognizer = None

        try:
            import pyttsx3
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 175)  # Speed
            self.tts_engine.setProperty('volume', 0.9)  # Volume
            print("[VOICE] Text-to-speech ready!")
        except ImportError:
            print("[ERROR] pyttsx3 not installed!")
            print("Install with: pip install pyttsx3")
            self.tts_engine = None
        except Exception as e:
            print(f"[ERROR] TTS setup failed: {e}")
            self.tts_engine = None

    def speak(self, text):
        """Speak text using TTS"""
        print(f"[WAQAS] {text}")
        if self.tts_engine:
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except:
                pass

    def test_microphone(self):
        """Test if microphone is working"""
        if not self.recognizer or not self.microphone:
            print("[ERROR] Microphone not available!")
            return False

        print("\n" + "="*70)
        print("MICROPHONE TEST")
        print("="*70)
        print("\nSay something (you have 5 seconds)...")
        print("Example: 'Testing one two three'\n")

        try:
            with self.microphone as source:
                audio = self.recognizer.listen(
                    source, timeout=5, phrase_time_limit=5)

            print("Processing what you said...")
            text = self.recognizer.recognize_google(audio)
            print(f"\n✅ SUCCESS! I heard: '{text}'")
            print("\nYour microphone is working!\n")
            return True

        except Exception as e:
            print(f"\n❌ FAILED! Error: {e}")
            print("\nMicrophone test failed. Check:")
            print("  1. Microphone is plugged in")
            print("  2. Microphone is not muted")
            print("  3. Windows has microphone access enabled")
            print("  4. Speak loudly and clearly\n")
            return False

    def listen_for_wake_word(self):
        """Listen for wake word continuously"""
        if not self.recognizer or not self.microphone:
            print("[ERROR] Speech recognition not available!")
            return None

        try:
            with self.microphone as source:
                # Reduce timeout and improve sensitivity
                self.recognizer.energy_threshold = 300  # Lower = more sensitive
                self.recognizer.dynamic_energy_threshold = True

                print("[LISTENING] Say 'Hey Waqas' or 'Waqas'... ",
                      end="", flush=True)

                try:
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,  # Wait max 5 seconds for speech
                        phrase_time_limit=4  # Max 4 seconds of speech
                    )
                    print("Processing...")
                except Exception as listen_error:
                    print(f"[TIMEOUT] No speech detected - {listen_error}")
                    return False

            try:
                text = self.recognizer.recognize_google(audio).lower()
                print(f"[HEARD] '{text}'")

                # Check for wake word
                for wake_word in self.wake_words:
                    if wake_word in text:
                        print(f"[ACTIVATED] Wake word detected!")
                        return True

                print("[INFO] Not a wake word, still listening...")

            except Exception as rec_error:
                print(f"[UNCLEAR] Could not understand - {rec_error}")
                pass

        except Exception as e:
            print(f"[ERROR] Listening failed: {e}")
            pass

        return False

    def listen_for_command(self):
        """Listen for user command after wake word"""
        if not self.recognizer or not self.microphone:
            return None

        try:
            self.speak("Yes? I'm listening.")

            with self.microphone as source:
                print("[LISTENING] Speak your command now... ",
                      end="", flush=True)

                try:
                    audio = self.recognizer.listen(
                        source,
                        timeout=8,  # Wait max 8 seconds
                        phrase_time_limit=10
                    )
                    print("Processing...")
                except Exception as listen_error:
                    print(f"[TIMEOUT] No command heard")
                    self.speak("I didn't hear anything.")
                    return None

            try:
                command = self.recognizer.recognize_google(audio)
                print(f"[COMMAND] '{command}'")
                return command
            except Exception as rec_error:
                print(f"[UNCLEAR] Recognition failed: {rec_error}")
                self.speak("Sorry, I didn't catch that.")
                return None

        except Exception as e:
            print(f"[ERROR] Command listening failed: {e}")
            return None

    async def process_command(self, command):
        """Process voice command"""
        command_lower = command.lower()

        # System commands
        if "open" in command_lower:
            await self.handle_open_command(command_lower)

        elif "search" in command_lower or "google" in command_lower:
            await self.handle_search_command(command)

        elif "time" in command_lower:
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"The time is {current_time}")

        elif "date" in command_lower:
            current_date = datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today is {current_date}")

        elif "shutdown" in command_lower or "sleep" in command_lower:
            self.speak("Going to sleep. Say the wake word to wake me up.")
            return

        elif "exit" in command_lower or "quit" in command_lower:
            self.speak("Goodbye! Shutting down voice agent.")
            self.running = False
            return

        elif "generate image" in command_lower or "create image" in command_lower:
            await self.handle_image_command(command)

        else:
            # Ask AI for response
            await self.ask_ai(command)

    async def handle_open_command(self, command):
        """Handle 'open' commands"""
        apps = {
            "chrome": "chrome.exe",
            "browser": "chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "file explorer": "explorer.exe",
            "explorer": "explorer.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "powerpoint": "powerpnt.exe",
        }

        for app_name, app_exe in apps.items():
            if app_name in command:
                try:
                    subprocess.Popen(app_exe, shell=True)
                    self.speak(f"Opening {app_name}")
                    return
                except:
                    self.speak(f"Sorry, I couldn't open {app_name}")
                    return

        self.speak("I'm not sure which application to open")

    async def handle_search_command(self, command):
        """Handle search commands"""
        # Extract search query
        if "search for" in command.lower():
            query = command.lower().split("search for")[1].strip()
        elif "google" in command.lower():
            query = command.lower().replace("google", "").strip()
        else:
            query = command

        # Open browser with search
        import webbrowser
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        self.speak(f"Searching for {query}")

    async def handle_image_command(self, command):
        """Handle image generation commands"""
        # Extract description
        description = command.lower()
        for phrase in ["generate image of", "create image of", "make image of"]:
            if phrase in description:
                description = description.split(phrase)[1].strip()
                break

        self.speak("Generating image, please wait")

        # Use the image generation from advanced chat
        try:
            from waqas_ai_chat_advanced import WaqasNiaziAdvancedChat
            chat = WaqasNiaziAdvancedChat()
            await chat.generate_image(description)
            self.speak("Image generated successfully")
        except Exception as e:
            self.speak("Sorry, image generation failed")
            print(f"[ERROR] {e}")

    async def ask_ai(self, question):
        """Ask AI for response"""
        try:
            from openai import AsyncOpenAI

            self.speak("Let me think about that")

            # Create client
            if self.base_url:
                client = AsyncOpenAI(api_key=self.api_key,
                                     base_url=self.base_url)
            else:
                client = AsyncOpenAI(api_key=self.api_key)

            # Get response
            response = await client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": question}],
                max_tokens=150,
                temperature=0.7,
            )

            answer = response.choices[0].message.content
            self.speak(answer)

        except Exception as e:
            self.speak("Sorry, I couldn't process that")
            print(f"[ERROR] {e}")

    def run(self):
        """Main loop for voice agent"""
        print(f"\n{'='*70}")
        print(f"  {self.name} v{self.version}")
        print(f"{'='*70}\n")

        if not self.recognizer:
            print("[ERROR] Speech recognition not available!")
            print("Install required packages:")
            print("  pip install SpeechRecognition pyaudio pyttsx3")
            return

        print(f"[PROVIDER] Using {self.provider}")
        print(f"[WAKE WORDS] {', '.join(self.wake_words)}")
        print()

        # Ask if user wants to test microphone
        test_response = input("Test microphone first? (Y/N): ").strip().upper()
        if test_response == 'Y':
            if not self.test_microphone():
                print("\nFix microphone issues before continuing.")
                return
            print("\nStarting voice agent...\n")

        print(f"[READY] Voice agent is now listening!")
        print(f"\nSay '{self.wake_words[0]}' to activate me!\n")

        self.speak(
            f"Voice agent activated. Say {self.wake_words[0]} to wake me up.")

        while self.running:
            try:
                # Listen for wake word
                if self.listen_for_wake_word():
                    # Get command
                    command = self.listen_for_command()

                    if command:
                        # Process command
                        asyncio.run(self.process_command(command))

                time.sleep(0.1)  # Small delay

            except KeyboardInterrupt:
                print("\n[SHUTDOWN] Voice agent stopping...")
                self.speak("Goodbye!")
                break
            except Exception as e:
                print(f"[ERROR] {e}")
                time.sleep(1)


def main():
    """Entry point"""
    agent = VoiceAgent()
    agent.run()


if __name__ == "__main__":
    main()
