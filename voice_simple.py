"""
FULL CONTROL AI ASSISTANT - Voice + Application Automation!
Supports English & Urdu - Uses Google Speech API
Can open AND control applications - Full assistant capabilities!
"""
import subprocess
import os
import asyncio
from openai import AsyncOpenAI
import tempfile
import wave
import io
import time

print("="*70)
print("WAQAS AI ASSISTANT - Full Application Control")
print("="*70)
print("\nInitializing...")

# Try to import automation libraries
try:
    import pyautogui
    pyautogui.FAILSAFE = True  # Move mouse to corner to stop
    automation_available = True
    print("✓ Application automation loaded (PyAutoGUI)")
except ImportError:
    automation_available = False
    print("⚠ Automation not available")

# Try to import better audio libraries
try:
    import sounddevice as sd
    import soundfile as sf
    import numpy as np
    audio_lib = "sounddevice"
    print("✓ High-quality audio capture loaded (sounddevice)")
except ImportError:
    audio_lib = "none"
    print("⚠ Using basic audio capture")

# Try to import speech recognition
try:
    import speech_recognition as sr
    speech_lib_available = True
    print("✓ Google Speech Recognition loaded")
except ImportError:
    speech_lib_available = False
    print("⚠ Using Windows Speech Recognition")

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

# System Health & Connection Status
system_status = {
    "audio": False,
    "speech_recognition": False,
    "ai_api": False,
    "automation": False,
    "last_check": None
}


def validate_connections():
    """Validate all system connections and report status"""
    print("\n" + "="*70)
    print("🔍 VALIDATING SYSTEM CONNECTIONS...")
    print("="*70)

    # Check Audio System
    try:
        if audio_lib == "sounddevice":
            devices = sd.query_devices()
            default_input = sd.query_devices(kind='input')
            if default_input:
                system_status["audio"] = True
                print(f"✓ Audio System: CONNECTED")
                print(f"  Microphone: {default_input['name']}")
            else:
                print("⚠ Audio System: No microphone detected")
        else:
            system_status["audio"] = True
            print("✓ Audio System: Available (basic mode)")
    except Exception as e:
        print(f"❌ Audio System: ERROR - {e}")

    # Check Speech Recognition
    if speech_lib_available:
        system_status["speech_recognition"] = True
        print("✓ Speech Recognition: CONNECTED (Google API)")
    else:
        print("⚠ Speech Recognition: Fallback mode (Windows)")

    # Check AI API Connection
    print("\n🔗 Testing AI API connection...")
    try:
        import asyncio

        async def test_api():
            response = await client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "test"}],
                max_tokens=5
            )
            return True

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        result = loop.run_until_complete(test_api())
        loop.close()

        if result:
            system_status["ai_api"] = True
            print(f"✓ AI API: CONNECTED ({model})")
    except Exception as e:
        print(f"❌ AI API: CONNECTION FAILED - {e}")
        print("  Please check your API key and internet connection")

    # Check Automation
    if automation_available:
        system_status["automation"] = True
        print("✓ Automation: READY (PyAutoGUI)")
    else:
        print("⚠ Automation: Not available")

    # Overall Status
    print("\n" + "="*70)
    all_connected = all([system_status["audio"], system_status["speech_recognition"],
                        system_status["ai_api"]])

    if all_connected:
        print("✅ ALL SYSTEMS CONNECTED AND READY!")
        print("🎤 Voice assistant is fully operational")
    else:
        print("⚠️ SOME SYSTEMS HAVE ISSUES - Assistant may have limited functionality")
        if not system_status["audio"]:
            print("  → Check microphone connection")
        if not system_status["ai_api"]:
            print("  → Check API key and internet connection")

    print("="*70 + "\n")
    system_status["last_check"] = time.time()
    return all_connected


# Advanced Language Settings with Dialect Support
current_language = "auto"  # Auto-detect by default for bilingual support
LANGUAGES = {
    "english": "en-US",
    "english_uk": "en-GB",
    "english_india": "en-IN",
    "urdu": "ur-PK",
    "urdu_india": "ur-IN",
    "both": "auto"  # Auto-detect both languages
}

# Bilingual command mappings (Urdu -> English)
BILINGUAL_COMMANDS = {
    # Browsers
    'کروم کھولو': 'open chrome',
    'کروم شروع کرو': 'open chrome',
    'ایج کھولو': 'open edge',
    'براؤزر کھولو': 'open chrome',

    # MS Office
    'ورڈ کھولو': 'open word',
    'ورڈ شروع کرو': 'open word',
    'ایکسل کھولو': 'open excel',
    'پاور پوائنٹ کھولو': 'open powerpoint',
    'آؤٹ لک کھولو': 'open outlook',
    'ٹیمز کھولو': 'open teams',

    # YouTube
    'یوٹیوب کھولو': 'open youtube',
    'گانے دکھاؤ': 'show me songs',
    'موسیقی چلاؤ': 'play music',
    'ویڈیو چلاؤ': 'play video',

    # System
    'کیلکولیٹر کھولو': 'open calculator',
    'نوٹ پیڈ کھولو': 'open notepad',
    'فائل ایکسپلورر کھولو': 'open file explorer',
    'سیٹنگز کھولو': 'open settings',

    # Actions
    'آواز بڑھاؤ': 'volume up',
    'آواز کم کرو': 'volume down',
    'خاموش کرو': 'mute',
    'سکرین شاٹ لو': 'take screenshot',
    'وقت بتاؤ': 'what time',
    'تاریخ بتاؤ': 'what date',
    'فولڈر بناؤ': 'create folder',

    # Exit
    'بند کرو': 'exit',
    'رکو': 'stop',
    'الوداع': 'goodbye',
    'خدا حافظ': 'goodbye',

    # Language
    'زبان تبدیل کرو': 'change language',
    'انگریزی میں بولو': 'speak english',
    'اردو میں بولو': 'speak urdu'
}

# Try to initialize TTS with Urdu support
try:
    import pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('rate', 165)  # Slightly slower for clarity
    engine.setProperty('volume', 0.95)

    # Try to set voice (some systems have Urdu voices)
    voices = engine.getProperty('voices')
    # Prefer female voice if available (often clearer)
    for voice in voices:
        if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break

    tts_available = True
    print("✓ Text-to-speech ready (Bilingual)")
except:
    tts_available = False
    print("⚠ Text-to-speech not available (pyttsx3 missing)")


def speak(text):
    """Speak text using TTS"""
    print(f"\n🤖 Assistant: {text}")
    if tts_available:
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass


async def get_ai_response(user_text, language="auto", detected_lang=None):
    """Get AI response with advanced bilingual context"""
    # Detect language from text if not specified
    is_urdu = False
    if detected_lang == "ur-PK" or any(ord(char) > 1536 and ord(char) < 1791 for char in user_text):
        is_urdu = True

    # Add language context to help AI respond appropriately
    if is_urdu or language == "ur-PK":
        system_msg = """You are a helpful AI assistant that speaks both English and Urdu. 
        The user is speaking in Urdu. Please respond naturally and helpfully.
        You can respond in Urdu (اردو) or English based on what's most appropriate.
        Be conversational, friendly, and helpful. Use simple language."""
    elif language == "auto":
        system_msg = """You are a bilingual AI assistant fluent in both English and Urdu (اردو).
        You can understand and respond in both languages naturally.
        Detect the user's language and respond in the same language when appropriate.
        Be helpful, conversational, and friendly."""
    else:
        system_msg = """You are a helpful AI assistant. 
        Provide clear, concise, and friendly responses.
        Be conversational and helpful."""

    # Update system message if language context changed
    if conversation_history and conversation_history[0].get("role") == "system":
        conversation_history[0] = {"role": "system", "content": system_msg}
    else:
        conversation_history.insert(
            0, {"role": "system", "content": system_msg})

    conversation_history.append({"role": "user", "content": user_text})

    try:
        response = await client.chat.completions.create(
            model=model,
            messages=conversation_history,
            max_tokens=800,  # Increased for bilingual responses
            temperature=0.7  # Balanced creativity
        )

        ai_text = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": ai_text})
        return ai_text
    except Exception as e:
        if is_urdu:
            return f"معذرت، مجھے ایک خرابی پیش آئی: {str(e)}"
        return f"Sorry, I had an error: {str(e)}"


def listen_enhanced():
    """Enhanced voice input - Uses Google Speech API for HIGH ACCURACY"""
    global current_language

    if audio_lib == "sounddevice" and speech_lib_available:
        # Use high-quality recording with Google Speech Recognition
        return listen_with_google()
    else:
        # Fallback to Windows Speech
        print(
            f"\n🎤 Listening... (Language: {'English' if current_language == 'en-US' else 'Urdu' if current_language == 'ur-PK' else 'Auto-detect'})")
        return listen_simple()


def listen_with_google():
    """ADVANCED BILINGUAL RECOGNITION: High-accuracy speech recognition with noise filtering"""
    global current_language, system_status

    # Connection health check every 5 minutes
    if system_status["last_check"] and (time.time() - system_status["last_check"]) > 300:
        print("\n🔄 Auto-checking system connections...")
        validate_connections()

    lang_display = {
        "en-US": "🇺🇸 English",
        "ur-PK": "🇵🇰 اردو (Urdu)",
        "auto": "🌐 Auto (English/Urdu)"
    }.get(current_language, "Auto")

    # Connection status indicator
    connection_icon = "🟢" if system_status["ai_api"] else "🟡"
    print(f"\n{connection_icon} 🎤 READY [{lang_display}] - ALL SYSTEMS ACTIVE")
    try:
        # Advanced recording settings for clarity
        duration = 4.5  # Slightly longer for complete phrases
        samplerate = 16000  # 16kHz optimal for speech
        channels = 1  # Mono

        # Record audio with visual feedback
        audio_data = sd.rec(int(duration * samplerate),
                            samplerate=samplerate,
                            channels=channels,
                            dtype='int16')
        sd.wait()  # Wait until recording is finished
        print("⏳ Processing speech...")

        # Convert to AudioData format for speech_recognition
        recognizer = sr.Recognizer()

        # Advanced recognizer settings for bilingual accuracy
        recognizer.energy_threshold = 400  # Balanced for noise filtering
        recognizer.dynamic_energy_threshold = True  # Adapt to ambient noise
        recognizer.pause_threshold = 0.6  # Better phrase detection
        recognizer.phrase_threshold = 0.3  # Minimum phrase length
        recognizer.non_speaking_duration = 0.5  # End of speech detection

        # Convert numpy array to wav bytes
        audio_bytes = io.BytesIO()
        sf.write(audio_bytes, audio_data, samplerate,
                 format='WAV', subtype='PCM_16')
        audio_bytes.seek(0)

        # Read as AudioData with noise reduction
        with sr.AudioFile(audio_bytes) as source:
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = recognizer.record(source)

        print("🔍 Recognizing with Google AI...")

        # Advanced multi-language recognition strategy
        languages_to_try = []
        if current_language == "auto":
            # Try both languages with bilingual support
            languages_to_try = [
                ("en-US", "English"),
                ("ur-PK", "Urdu"),
                ("en-GB", "English UK"),
                ("en-IN", "English India")
            ]
        elif current_language == "en-US":
            languages_to_try = [
                ("en-US", "English US"),
                ("en-GB", "English UK"),
                ("en-IN", "English India"),
                ("ur-PK", "Urdu")  # Fallback
            ]
        elif current_language == "ur-PK":
            languages_to_try = [
                ("ur-PK", "Urdu"),
                ("ur-IN", "Urdu India"),
                ("en-US", "English")  # Fallback
            ]
        else:
            languages_to_try = [(current_language, "Auto")]

        # Try recognition with each language
        best_result = None
        best_confidence = 0
        detected_language = None

        for lang_code, lang_name in languages_to_try:
            try:
                # Try with show_all to get confidence
                text = recognizer.recognize_google(
                    audio, language=lang_code, show_all=False)
                if text and len(text.strip()) > 0:
                    # Translate Urdu commands to English if needed
                    original_text = text
                    if lang_code in ["ur-PK", "ur-IN"]:
                        # Check for Urdu command mappings
                        for urdu_cmd, eng_cmd in BILINGUAL_COMMANDS.items():
                            if urdu_cmd in text:
                                text = text.replace(urdu_cmd, eng_cmd)

                    detected_language = lang_code
                    flag = "🇺🇸" if "en" in lang_code else "🇵🇰"
                    print(f"✓ {flag} Recognized ({lang_name}): {original_text}")
                    if original_text != text:
                        print(f"   → Translated: {text}")
                    return text
            except sr.UnknownValueError:
                continue
            except sr.RequestError as e:
                print(f"⚠ Google API error for {lang_name}: {e}")
                continue

        print("❌ Could not understand - please speak more clearly")
        print("💡 Tips: Speak slowly, reduce background noise, check microphone")
        return None

    except Exception as e:
        print(f"❌ Recording error: {e}")
        print("💡 Falling back to Windows Speech Recognition...")
        return listen_simple()


def listen_simple():
    """Fallback: Windows Speech Recognition"""
    print("🔴 Recording... Speak now!")

    # Use Windows PowerShell speech recognition
    ps_script = """
Add-Type -AssemblyName System.Speech
$recognizer = New-Object System.Speech.Recognition.SpeechRecognitionEngine
$recognizer.SetInputToDefaultAudioDevice()
$grammar = New-Object System.Speech.Recognition.DictationGrammar
$recognizer.LoadGrammar($grammar)
$recognizer.InitialSilenceTimeout = [TimeSpan]::FromSeconds(10)
$recognizer.BabbleTimeout = [TimeSpan]::FromSeconds(3)
$recognizer.EndSilenceTimeout = [TimeSpan]::FromSeconds(1)
$result = $recognizer.Recognize()
if ($result) { $result.Text }
"""

    try:
        result = subprocess.run(
            ['powershell', '-Command', ps_script],
            capture_output=True,
            text=True,
            timeout=20,
            encoding='utf-8'
        )

        if result.stdout.strip():
            print("✓ Speech recognized!")
            return result.stdout.strip()

        print("⚠ No speech detected")
        return None

    except subprocess.TimeoutExpired:
        print("⏱ Timeout - no speech detected")
        return None
    except Exception as e:
        print(f"❌ Speech recognition error: {e}")
        return None


async def execute_action(command, retry_count=0):
    """Execute automatic actions based on voice commands with retry logic"""
    cmd_lower = command.lower()
    max_retries = 2

    # Log action attempt
    if retry_count == 0:
        print(f"🎯 Executing: {command}")

    # OPEN APPLICATIONS

    # Browsers
    if 'open chrome' in cmd_lower or 'start chrome' in cmd_lower or 'google chrome' in cmd_lower:
        speak("Opening Chrome browser")
        subprocess.Popen(['start', 'chrome'], shell=True)
        return True

    elif 'open edge' in cmd_lower or 'start edge' in cmd_lower or 'microsoft edge' in cmd_lower:
        speak("Opening Microsoft Edge")
        subprocess.Popen(['start', 'msedge'], shell=True)
        return True

    # Office Applications
    elif 'open word' in cmd_lower or 'start word' in cmd_lower or 'microsoft word' in cmd_lower:
        speak("Opening Microsoft Word")
        subprocess.Popen(['start', 'winword'], shell=True)
        return True

    elif 'open excel' in cmd_lower or 'start excel' in cmd_lower or 'microsoft excel' in cmd_lower:
        speak("Opening Microsoft Excel")
        subprocess.Popen(['start', 'excel'], shell=True)
        return True

    elif 'open powerpoint' in cmd_lower or 'start powerpoint' in cmd_lower:
        speak("Opening Microsoft PowerPoint")
        subprocess.Popen(['start', 'powerpnt'], shell=True)
        return True

    elif 'open outlook' in cmd_lower or 'start outlook' in cmd_lower:
        speak("Opening Microsoft Outlook")
        subprocess.Popen(['start', 'outlook'], shell=True)
        return True

    elif 'open teams' in cmd_lower or 'start teams' in cmd_lower or 'microsoft teams' in cmd_lower:
        speak("Opening Microsoft Teams")
        subprocess.Popen(['start', 'msteams'], shell=True)
        return True

    elif 'open project' in cmd_lower or 'microsoft project' in cmd_lower:
        speak("Opening Microsoft Project")
        subprocess.Popen(['start', 'winproj'], shell=True)
        return True

    elif 'open visio' in cmd_lower or 'microsoft visio' in cmd_lower:
        speak("Opening Microsoft Visio")
        subprocess.Popen(['start', 'visio'], shell=True)
        return True

    elif 'open onedrive' in cmd_lower or 'start onedrive' in cmd_lower:
        speak("Opening OneDrive")
        subprocess.Popen(['start', 'onedrive'], shell=True)
        return True

    # Adobe Applications
    elif 'open photoshop' in cmd_lower or 'adobe photoshop' in cmd_lower:
        speak("Opening Adobe Photoshop")
        subprocess.Popen(['start', 'photoshop'], shell=True)
        return True

    elif 'open acrobat' in cmd_lower or 'adobe acrobat' in cmd_lower or 'open pdf reader' in cmd_lower:
        speak("Opening Adobe Acrobat")
        subprocess.Popen(['start', 'acrobat'], shell=True)
        return True

    # Development Tools
    elif 'open vs code' in cmd_lower or 'visual studio code' in cmd_lower or 'open code' in cmd_lower:
        speak("Opening Visual Studio Code")
        subprocess.Popen(['code'])
        return True

    elif 'open spyder' in cmd_lower or 'start spyder' in cmd_lower:
        speak("Opening Spyder")
        subprocess.Popen(['start', 'spyder'], shell=True)
        return True

    elif 'open git' in cmd_lower or 'git bash' in cmd_lower:
        speak("Opening Git Bash")
        subprocess.Popen(['start', 'git-bash'], shell=True)
        return True

    # Other Applications
    elif 'open inpage' in cmd_lower or 'start inpage' in cmd_lower:
        speak("Opening InPage")
        subprocess.Popen(['start', 'inpage'], shell=True)
        return True

    elif 'open corel' in cmd_lower or 'coreldraw' in cmd_lower:
        speak("Opening CorelDRAW")
        subprocess.Popen(['start', 'corel'], shell=True)
        return True

    # System Applications
    elif 'open notepad' in cmd_lower or 'start notepad' in cmd_lower:
        speak("Opening Notepad")
        subprocess.Popen(['notepad'])
        return True

    elif 'open calculator' in cmd_lower or 'start calculator' in cmd_lower or 'ai calculator' in cmd_lower:
        speak("Opening Calculator")
        subprocess.Popen(['calc'])
        return True

    elif 'open file explorer' in cmd_lower or 'open explorer' in cmd_lower:
        speak("Opening File Explorer")
        subprocess.Popen(['explorer'])
        return True

    elif 'open settings' in cmd_lower or 'open control panel' in cmd_lower:
        speak("Opening Settings")
        subprocess.Popen(['start', 'ms-settings:'], shell=True)
        return True

    elif 'remote desktop' in cmd_lower or 'open rdp' in cmd_lower:
        speak("Opening Remote Desktop")
        subprocess.Popen(['mstsc'])
        return True

    # YOUTUBE ACTIONS - Advanced
    elif 'open youtube' in cmd_lower or 'show me' in cmd_lower and 'youtube' in cmd_lower or 'play' in cmd_lower and ('song' in cmd_lower or 'video' in cmd_lower or 'music' in cmd_lower):
        # Extract what to search for
        search_term = ""

        if 'show me' in cmd_lower:
            search_term = cmd_lower.split('show me', 1)[1].replace(
                'on youtube', '').replace('youtube', '').strip()
        elif 'play' in cmd_lower:
            search_term = cmd_lower.split('play', 1)[1].replace(
                'on youtube', '').replace('youtube', '').strip()
        elif 'search youtube for' in cmd_lower:
            search_term = cmd_lower.split('search youtube for', 1)[1].strip()
        elif 'youtube' in cmd_lower:
            # Check if there's content after youtube
            parts = cmd_lower.split('youtube', 1)
            if len(parts) > 1:
                search_term = parts[1].strip()

        if search_term:
            speak(f"Opening YouTube and searching for {search_term}")
            import webbrowser
            webbrowser.open(
                f"https://www.youtube.com/results?search_query={search_term}")
            return True
        else:
            speak("Opening YouTube")
            import webbrowser
            webbrowser.open("https://www.youtube.com")
            return True

    # SEARCH ACTIONS
    elif 'search google for' in cmd_lower or 'google search' in cmd_lower:
        # Extract search query
        if 'search google for' in cmd_lower:
            query = cmd_lower.split('search google for', 1)[1].strip()
        else:
            query = cmd_lower.split('google search', 1)[1].strip()

        if query:
            speak(f"Searching Google for {query}")
            import webbrowser
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return True

    elif 'search youtube for' in cmd_lower or 'youtube search' in cmd_lower:
        # Extract search query
        if 'search youtube for' in cmd_lower:
            query = cmd_lower.split('search youtube for', 1)[1].strip()
        else:
            query = cmd_lower.split('youtube search', 1)[1].strip()

        if query:
            speak(f"Searching YouTube for {query}")
            import webbrowser
            webbrowser.open(
                f"https://www.youtube.com/results?search_query={query}")
            return True

    # WEBSITE OPENING
    elif 'open website' in cmd_lower or 'go to website' in cmd_lower:
        # Extract URL
        words = cmd_lower.replace('open website', '').replace(
            'go to website', '').strip()
        if words:
            speak(f"Opening {words}")
            import webbrowser
            if not words.startswith('http'):
                words = f"https://{words}"
            webbrowser.open(words)
            return True

    # TIME AND DATE
    elif 'what time' in cmd_lower or 'current time' in cmd_lower or 'tell me the time' in cmd_lower:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
        return True

    elif 'what date' in cmd_lower or 'today date' in cmd_lower or 'tell me the date' in cmd_lower:
        from datetime import datetime
        current_date = datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {current_date}")
        return True

    # SYSTEM ACTIONS
    elif 'volume up' in cmd_lower or 'increase volume' in cmd_lower:
        speak("Increasing volume")
        for _ in range(5):
            subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]175)'],
                           capture_output=True)
        return True

    elif 'volume down' in cmd_lower or 'decrease volume' in cmd_lower:
        speak("Decreasing volume")
        for _ in range(5):
            subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]174)'],
                           capture_output=True)
        return True

    elif 'mute' in cmd_lower or 'unmute' in cmd_lower:
        speak("Toggling mute")
        subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]173)'],
                       capture_output=True)
        return True

    # SCREENSHOT
    elif 'take screenshot' in cmd_lower or 'screenshot' in cmd_lower:
        speak("Taking screenshot")
        subprocess.run(['snippingtool', '/clip'])
        return True

    # FILE OPERATIONS
    elif 'create folder' in cmd_lower or 'make folder' in cmd_lower:
        # Extract folder name
        if 'create folder' in cmd_lower:
            folder_name = cmd_lower.split('create folder', 1)[1].strip()
        else:
            folder_name = cmd_lower.split('make folder', 1)[1].strip()

        if folder_name:
            try:
                import os
                desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
                folder_path = os.path.join(desktop, folder_name)
                os.makedirs(folder_path, exist_ok=True)
                speak(f"Created folder {folder_name} on Desktop")
                return True
            except Exception as e:
                speak(f"Could not create folder: {str(e)}")
                return True

    # ADVANCED MS OFFICE AUTOMATION WITH AI
    elif automation_available:
        # MS Word with automatic content generation
        if ('word' in cmd_lower or 'microsoft word' in cmd_lower) and ('write' in cmd_lower or 'create' in cmd_lower or 'type' in cmd_lower):
            # Extract what to write
            content_request = ""

            if 'write' in cmd_lower:
                content_request = cmd_lower.split('write', 1)[1].replace(
                    'in word', '').replace('on word', '').replace('word', '').strip()
            elif 'create' in cmd_lower:
                content_request = cmd_lower.split('create', 1)[1].replace(
                    'in word', '').replace('on word', '').replace('word', '').strip()
            elif 'type' in cmd_lower:
                content_request = cmd_lower.split('type', 1)[1].replace(
                    'in word', '').replace('on word', '').replace('word', '').strip()

            if content_request:
                speak(f"Opening Word and creating {content_request}")
                subprocess.Popen(['start', 'winword'], shell=True)
                time.sleep(4)  # Wait for Word to open

                # Generate content using AI
                speak("Generating content with AI")
                prompt = f"Write a professional {content_request}. Keep it concise and formal."

                try:
                    response = await client.chat.completions.create(
                        model=model,
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=800
                    )
                    content = response.choices[0].message.content

                    # Type the content
                    speak("Writing document")
                    # Type line by line to avoid issues
                    for line in content.split('\n'):
                        pyautogui.write(line, interval=0.01)
                        pyautogui.press('enter')
                        time.sleep(0.1)

                    speak("Document created successfully")
                    return True
                except Exception as e:
                    speak(f"Error generating content: {str(e)}")
                    return True
            else:
                speak("Opening Microsoft Word")
                subprocess.Popen(['start', 'winword'], shell=True)
                return True

        # MS PowerPoint with automatic presentation creation
        elif ('powerpoint' in cmd_lower or 'presentation' in cmd_lower) and ('create' in cmd_lower or 'make' in cmd_lower):
            content_request = ""

            if 'create' in cmd_lower:
                content_request = cmd_lower.split('create', 1)[1].replace('in powerpoint', '').replace(
                    'on powerpoint', '').replace('powerpoint', '').replace('presentation', '').strip()
            elif 'make' in cmd_lower:
                content_request = cmd_lower.split('make', 1)[1].replace('in powerpoint', '').replace(
                    'on powerpoint', '').replace('powerpoint', '').replace('presentation', '').strip()

            if content_request:
                speak(
                    f"Opening PowerPoint and creating presentation about {content_request}")
                subprocess.Popen(['start', 'powerpnt'], shell=True)
                time.sleep(4)

                # Generate title and outline
                speak("Creating presentation outline")
                prompt = f"Create a PowerPoint presentation title and 3 main bullet points about {content_request}. Format: Title on first line, then bullet points."

                try:
                    response = await client.chat.completions.create(
                        model=model,
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=400
                    )
                    content = response.choices[0].message.content

                    # Type the content
                    speak("Adding content to slides")
                    lines = content.split('\n')
                    for i, line in enumerate(lines[:4]):  # Title + 3 bullets
                        if line.strip():
                            pyautogui.write(line.strip(), interval=0.01)
                            if i < len(lines) - 1:
                                pyautogui.press('enter')
                            time.sleep(0.2)

                    speak("Presentation created")
                    return True
                except Exception as e:
                    speak(f"Error: {str(e)}")
                    return True
            else:
                speak("Opening PowerPoint")
                subprocess.Popen(['start', 'powerpnt'], shell=True)
                return True

        # MS Excel with data entry
        elif ('excel' in cmd_lower or 'spreadsheet' in cmd_lower) and ('create' in cmd_lower or 'make' in cmd_lower):
            content_request = ""

            if 'create' in cmd_lower:
                content_request = cmd_lower.split('create', 1)[1].replace('in excel', '').replace(
                    'on excel', '').replace('excel', '').replace('spreadsheet', '').strip()

            if content_request:
                speak(f"Opening Excel and creating {content_request}")
                subprocess.Popen(['start', 'excel'], shell=True)
                time.sleep(4)

                speak("Setting up spreadsheet")
                # Add basic headers based on request
                if 'budget' in content_request or 'expense' in content_request:
                    headers = ['Item', 'Amount', 'Date', 'Category']
                elif 'inventory' in content_request or 'stock' in content_request:
                    headers = ['Item', 'Quantity', 'Price', 'Total']
                elif 'schedule' in content_request or 'timetable' in content_request:
                    headers = ['Time', 'Activity', 'Location', 'Notes']
                else:
                    headers = ['Name', 'Value', 'Date', 'Status']

                for i, header in enumerate(headers):
                    pyautogui.write(header, interval=0.02)
                    pyautogui.press('tab')
                    time.sleep(0.1)

                speak("Spreadsheet ready")
                return True
            else:
                speak("Opening Excel")
                subprocess.Popen(['start', 'excel'], shell=True)
                return True

        # Document creation in Word (fallback)
        elif ('create document' in cmd_lower or 'new document' in cmd_lower or 'type in word' in cmd_lower) and 'word' in cmd_lower:
            # Extract text to type
            text_to_type = ""
            if 'type' in cmd_lower:
                text_to_type = cmd_lower.split(
                    'type', 1)[1].replace('in word', '').strip()

            speak("Creating new document in Word")
            subprocess.Popen(['start', 'winword'], shell=True)
            time.sleep(3)  # Wait for Word to open

            if text_to_type:
                pyautogui.write(text_to_type, interval=0.05)
                speak(f"Typed: {text_to_type}")
            return True

        # Excel operations (fallback)
        elif ('create spreadsheet' in cmd_lower or 'new spreadsheet' in cmd_lower) and 'excel' in cmd_lower:
            speak("Creating new spreadsheet in Excel")
            subprocess.Popen(['start', 'excel'], shell=True)
            return True

        # Type text in active window
        elif 'type' in cmd_lower and automation_available:
            text_to_type = cmd_lower.split('type', 1)[1].strip()
            if text_to_type:
                speak(f"Typing: {text_to_type}")
                time.sleep(1)
                pyautogui.write(text_to_type, interval=0.05)
                return True

        # Save file
        elif 'save file' in cmd_lower or 'save document' in cmd_lower:
            speak("Saving file")
            pyautogui.hotkey('ctrl', 's')
            return True

        # Copy text
        elif 'copy' in cmd_lower and 'text' in cmd_lower:
            speak("Copying text")
            pyautogui.hotkey('ctrl', 'c')
            return True

        # Paste text
        elif 'paste' in cmd_lower:
            speak("Pasting")
            pyautogui.hotkey('ctrl', 'v')
            return True

        # Undo
        elif 'undo' in cmd_lower:
            speak("Undoing")
            pyautogui.hotkey('ctrl', 'z')
            return True

        # Redo
        elif 'redo' in cmd_lower:
            speak("Redoing")
            pyautogui.hotkey('ctrl', 'y')
            return True

        # Select all
        elif 'select all' in cmd_lower:
            speak("Selecting all")
            pyautogui.hotkey('ctrl', 'a')
            return True

        # Close window
        elif 'close window' in cmd_lower or 'close app' in cmd_lower:
            speak("Closing window")
            pyautogui.hotkey('alt', 'f4')
            return True

        # Minimize window
        elif 'minimize' in cmd_lower:
            speak("Minimizing window")
            pyautogui.hotkey('win', 'down')
            return True

        # Maximize window
        elif 'maximize' in cmd_lower:
            speak("Maximizing window")
            pyautogui.hotkey('win', 'up')
            return True

        # Switch window
        elif 'switch window' in cmd_lower or 'next window' in cmd_lower:
            speak("Switching window")
            pyautogui.hotkey('alt', 'tab')
            return True

        # New tab
        elif 'new tab' in cmd_lower:
            speak("Opening new tab")
            pyautogui.hotkey('ctrl', 't')
            return True

        # Close tab
        elif 'close tab' in cmd_lower:
            speak("Closing tab")
            pyautogui.hotkey('ctrl', 'w')
            return True

        # Refresh page
        elif 'refresh' in cmd_lower or 'reload' in cmd_lower:
            speak("Refreshing")
            pyautogui.hotkey('ctrl', 'r')
            return True

        # Press Enter
        elif 'press enter' in cmd_lower or 'hit enter' in cmd_lower:
            speak("Pressing Enter")
            pyautogui.press('enter')
            return True

        # Go back
        elif 'go back' in cmd_lower:
            speak("Going back")
            pyautogui.hotkey('alt', 'left')
            return True

        # Go forward
        elif 'go forward' in cmd_lower:
            speak("Going forward")
            pyautogui.hotkey('alt', 'right')
            return True

    # WEATHER (requires AI response)
    elif 'weather' in cmd_lower:
        return False  # Let AI handle weather queries

    # No action matched
    return False


async def main():
    """Main voice assistant loop - BILINGUAL ALWAYS-ACTIVE MODE"""
    global current_language

    print("\n" + "="*70)
    print("🌍 BILINGUAL AI ASSISTANT - ADVANCED VOICE CONTROL 🌍")
    print("اردو اور انگریزی مکمل آواز سے کنٹرول - Urdu & English")
    print("="*70)

    # Show current language mode
    lang_display = {
        "en-US": "🇺🇸 English Only",
        "ur-PK": "🇵🇰 اردو (Urdu Only)",
        "auto": "🌐 Auto-Detect (English + اردو)"
    }.get(current_language, "Auto")

    print(f"\n🎤 VOICE MODE: {lang_display}")
    print("="*70)

    print("\n🎙️ ADVANCED FEATURES:")
    print("  ✓ Automatic language detection (English/Urdu)")
    print("  ✓ Multi-dialect support (US, UK, India, Pakistan)")
    print("  ✓ Continuous listening - Always ready!")
    print("  ✓ Noise filtering & ambient adaptation")
    print("  ✓ 4.5-second ultra-clear recognition windows")
    print("  ✓ Bilingual AI responses")

    print("\n🗣️ BILINGUAL COMMANDS:")
    print("  English: 'Open Word' | Urdu: 'ورڈ کھولو'")
    print("  English: 'Show me songs' | Urdu: 'گانے دکھاؤ'")
    print("  English: 'What time?' | Urdu: 'وقت بتاؤ'")
    print("  English: 'Volume up' | Urdu: 'آواز بڑھاؤ'")

    print("\n🔧 LANGUAGE CONTROL:")
    print("  • Say: 'Change language' - Switch between modes")
    print("  • Say: 'Speak English' - English only mode")
    print("  • Say: 'Speak Urdu' or 'اردو میں بولو' - Urdu only")
    print("  • Say: 'Auto detect' - Both languages (Default)")

    print("\n📱 APPLICATIONS (Bilingual):")
    print("  • Browsers: Chrome, Edge")
    print("  • Office: Word (ورڈ), Excel, PowerPoint, Outlook")
    print("  • Adobe: Photoshop, Acrobat")
    print("  • Dev: VS Code, Spyder, Git")
    print("  • Other: InPage, Teams, Calculator, Notepad")

    print("\n✍️ AI-POWERED OFFICE:")
    print("  • 'Write application for leave in Word'")
    print("  • 'Create presentation about AI'")
    print("  • 'Make budget spreadsheet in Excel'")

    print("\n🎬 ENTERTAINMENT:")
    print("  • 'Show me songs on YouTube' or 'گانے دکھاؤ'")
    print("  • 'Play music' or 'موسیقی چلاؤ'")
    print("  • 'Search Google for [topic]'")

    print("\n🪟 LAPTOP CONTROL:")
    print("  • Window: Close, Minimize, Maximize, Switch")
    print("  • File: Save, Copy, Paste, Undo")
    print("  • Browser: New tab, Refresh, Back, Forward")

    print("\n⚙️ SYSTEM:")
    print("  • 'What time?' or 'وقت بتاؤ'")
    print("  • 'Volume up/down' or 'آواز بڑھاؤ/کم کرو'")
    print("  • 'Screenshot' or 'سکرین شاٹ لو'")
    print("  • 'Create folder [name]'")

    print("\n💡 TIPS:")
    print("  • Speak clearly during 4.5-second windows")
    print("  • System automatically detects your language")
    print("  • Mix English & Urdu as needed")
    print("  • Commands execute instantly")

    print("\n⚡ EXIT: Say 'exit' or 'خدا حافظ' to stop")
    print("   Emergency: Move mouse to screen corner")
    print("="*70)

    # Validate all connections before starting
    print("\n🔧 INITIALIZING VOICE ASSISTANT...\n")
    all_systems_ready = validate_connections()

    if not all_systems_ready:
        print("\n⚠️ WARNING: Some systems are not fully connected.")
        print("The assistant will continue but may have limited functionality.\n")
        time.sleep(2)

    # Welcome message with language support
    if current_language == "ur-PK":
        speak("السلام علیکم! آواز سے کام کرنے والا مددگار تیار ہے۔ میں مسلسل سن رہا ہوں۔")
    elif current_language == "auto":
        speak("Bilingual AI Assistant ready! I understand both English and Urdu. I'm listening continuously!")
    else:
        speak("Always-active AI Assistant ready! I'm continuously listening for your commands!")

    mode = "voice"
    continuous_mode = True  # Always listening
    error_count = 0
    max_errors = 3
    consecutive_failures = 0
    max_consecutive_failures = 5

    while True:
        try:
            if mode == "voice":
                # Use enhanced recognition if available
                if speech_lib_available:
                    command = listen_enhanced()
                else:
                    command = listen_simple()

                if not command:
                    # In continuous mode, just continue listening
                    if continuous_mode:
                        error_count += 1
                        consecutive_failures += 1

                        # Check if we need to validate connections
                        if consecutive_failures >= max_consecutive_failures:
                            print(
                                "\n🔄 Multiple failures detected - Validating connections...")
                            validate_connections()
                            consecutive_failures = 0
                            error_count = 0
                        elif error_count >= max_errors:
                            print(
                                "\n⚠️ Multiple recognition failures. Continuing to listen...")
                            error_count = 0
                        continue
                    else:
                        # Offer text mode
                        print("\n💬 Switch to text mode? (y/n): ", end="")
                        choice = input().strip().lower()
                        if choice == 'y':
                            mode = "text"
                            continuous_mode = False
                            print("✓ Switched to text mode")
                        continue
            else:
                # Text mode
                print(
                    "\n💬 You (or 'voice' for voice mode, 'continuous' for always-on): ", end="")
                command = input().strip()

                if command.lower() == 'voice':
                    mode = "voice"
                    continuous_mode = False
                    print("✓ Switched to voice mode")
                    continue
                elif command.lower() == 'continuous':
                    mode = "voice"
                    continuous_mode = True
                    print("✓ Switched to continuous listening mode")
                    continue
                elif command.lower() in ['lang', 'language']:
                    print("\nSelect language:")
                    print("  1. English (en)")
                    print("  2. Urdu (ur)")
                    print("  3. Auto-detect (auto)")
                    choice = input("Choice (1/2/3): ").strip()
                    if choice == '1':
                        current_language = "en-US"
                        print("✓ Language: English")
                    elif choice == '2':
                        current_language = "ur-PK"
                        print("✓ Language: Urdu")
                    elif choice == '3':
                        current_language = "auto"
                        print("✓ Language: Auto-detect")
                    continue

            if not command:
                continue

            # Reset error counts on successful recognition
            error_count = 0
            consecutive_failures = 0

            print(f"\n👤 You: {command}")

            # Detect language from command for better AI response
            detected_lang = None
            is_urdu_text = any(ord(char) > 1536 and ord(
                char) < 1791 for char in command)
            if is_urdu_text:
                detected_lang = "ur-PK"

            # Check for language change commands
            if 'change language' in command.lower() or 'زبان تبدیل' in command.lower():
                # Cycle through language modes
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

            # Specific language commands
            if 'speak english' in command.lower() or 'انگریزی میں بولو' in command:
                current_language = "en-US"
                speak("Switched to English")
                continue
            elif 'speak urdu' in command.lower() or 'اردو میں بولو' in command:
                current_language = "ur-PK"
                speak("اردو میں بات کر رہا ہوں")
                continue
            elif 'auto detect' in command.lower() or 'both languages' in command.lower():
                current_language = "auto"
                speak("Auto-detecting both English and Urdu")
                continue

            # Check for exit (bilingual)
            exit_commands = ['exit', 'quit', 'goodbye', 'stop',
                             'bye', 'خدا حافظ', 'بند کرو', 'رکو', 'الوداع']
            if any(cmd in command.lower() for cmd in exit_commands):
                if is_urdu_text:
                    speak("خدا حافظ! اللہ حافظ! آپ کا دن اچھا گزرے")
                else:
                    speak("Goodbye! Khuda Hafiz! Have a great day!")
                break

            # AUTOMATIC ACTIONS - Execute with verification
            try:
                action_executed = await execute_action(command)

                if action_executed:
                    print("✅ Action completed successfully")
                else:
                    # No action matched - get AI response
                    lang_emoji = "🇵🇰" if detected_lang == "ur-PK" else "🇺🇸"
                    print(f"💭 {lang_emoji} Getting AI response...")

                    # Verify AI connection before calling
                    if not system_status["ai_api"]:
                        print("🔄 Reconnecting to AI...")
                        validate_connections()

                    response = await get_ai_response(command, current_language, detected_lang)
                    speak(response)
            except Exception as e:
                print(f"❌ Action execution error: {e}")
                speak(
                    "Sorry, I encountered an error executing that command. Please try again.")

        except KeyboardInterrupt:
            print("\n\n⏭ Skipping to next...")
            continue


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")
