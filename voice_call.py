"""
VOICE CALL SYSTEM - Professional AI Agent With Advanced Capabilities
Continuous voice connection with multi-tasking, context awareness, and reliability
Version: 2.0 (Professional Edition)

Features:
- Advanced task execution (automation, web, files, scheduling)
- Multi-language support with persistence
- Call history and analytics
- Error recovery and fallback mechanisms
- Context-aware AI responses
- Conversation logging
"""
import subprocess
import os
import asyncio
from openai import AsyncOpenAI
import time
import io
import json
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
import logging
import sys

# Fix for Unicode support in terminal
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# Setup logging with UTF-8 encoding for Unicode support
log_dir = Path("voice_logs")
log_dir.mkdir(exist_ok=True)

# Create handlers with UTF-8 encoding
file_handler = logging.FileHandler(
    log_dir / f"voice_call_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log",
    encoding='utf-8'
)
stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.encoding = 'utf-8'

# Setup logging with both handlers
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[file_handler, stream_handler]
)
logger = logging.getLogger(__name__)

print("="*70)
print("📞 VOICE CALL SYSTEM - AI Agent (Professional Edition)")
print("="*70)
print("\nInitializing advanced call system...")

# Import libraries
try:
    import pyautogui
    pyautogui.FAILSAFE = True
    automation_available = True
    print("✓ Automation ready")
except ImportError:
    automation_available = False
    print("⚠ Automation not available")

try:
    import sounddevice as sd
    import soundfile as sf
    import numpy as np
    audio_available = True
    print("✓ Audio system ready")
except ImportError:
    audio_available = False
    print("⚠ Audio not available")

try:
    import speech_recognition as sr
    speech_available = True
    print("✓ Speech recognition ready")
except ImportError:
    speech_available = False
    print("⚠ Speech recognition not available")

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
except:
    tts_available = False
    print("⚠ TTS not available")

try:
    import requests
    requests_available = True
    print("✓ Web requests ready")
except:
    requests_available = False
    print("⚠ Web requests not available")

try:
    from bs4 import BeautifulSoup
    bs4_available = True
    print("✓ Web scraping ready")
except:
    bs4_available = False
    print("⚠ Web scraping not available")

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
    input("Press Enter to exit...")
    exit(1)

# Database management


class SessionDB:
    """Persistent storage for call history and user preferences"""

    def __init__(self, db_path="voice_call_history.db"):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize database with tables"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            # Call history table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS call_history (
                    id INTEGER PRIMARY KEY,
                    start_time TIMESTAMP,
                    end_time TIMESTAMP,
                    duration INTEGER,
                    task_count INTEGER,
                    language TEXT,
                    quality_rating INTEGER
                )
            ''')

            # User preferences table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS preferences (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            ''')

            # Call logs table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS call_logs (
                    id INTEGER PRIMARY KEY,
                    call_id INTEGER,
                    timestamp TIMESTAMP,
                    type TEXT,
                    content TEXT,
                    FOREIGN KEY(call_id) REFERENCES call_history(id)
                )
            ''')

            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Database initialization error: {e}")

    def save_preference(self, key, value):
        """Save user preference"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                'INSERT OR REPLACE INTO preferences (key, value) VALUES (?, ?)', (key, value))
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Error saving preference: {e}")

    def get_preference(self, key, default=None):
        """Get user preference"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                'SELECT value FROM preferences WHERE key = ?', (key,))
            result = cursor.fetchone()
            conn.close()
            return result[0] if result else default
        except Exception as e:
            logger.error(f"Error getting preference: {e}")
            return default

    def start_call(self):
        """Record call start"""
        try:
            conn = sqlite3.connect(self.db_path)
            # Use ISO format for datetime to avoid deprecation warning
            cursor = conn.cursor()
            cursor.execute('INSERT INTO call_history (start_time, task_count) VALUES (?, ?)',
                           (datetime.now().isoformat(), 0))
            conn.commit()
            call_id = cursor.lastrowid
            conn.close()
            return call_id
        except Exception as e:
            logger.error(f"Error starting call: {e}")
            return None

    def end_call(self, call_id, task_count, language="English"):
        """Record call end"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            start_result = cursor.execute('SELECT start_time FROM call_history WHERE id = ?',
                                          (call_id,)).fetchone()
            if start_result:
                start_time = datetime.fromisoformat(start_result[0])
                duration = int(
                    (datetime.now() - start_time).total_seconds() / 60)
                cursor.execute('''UPDATE call_history
                               SET end_time = ?, duration = ?, task_count = ?, language = ?
                               WHERE id = ?''',
                               (datetime.now().isoformat(), duration, task_count, language, call_id))
                conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Error ending call: {e}")


db = SessionDB()

# Call session state
call_active = False
conversation_history = []
current_task_steps = []
waiting_for_next_step = False
detected_language = "en-US"  # Default to English
current_call_id = None
call_start_time = None
retry_count = 0
MAX_RETRIES = 3


def speak(text, priority="normal"):
    """Speak with visual feedback and error recovery"""
    if priority == "high":
        print(f"\n🤖 AI Agent: {text}")
    else:
        print(f"🤖 {text}")

    logger.info(f"AI Response: {text}")

    if tts_available:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            logger.warning(f"TTS error: {e}")
            print("⚠ Audio playback failed (text displayed only)")
    else:
        print("🔊 [Audio output disabled]")


def listen_on_call(retry=0):
    """Enhanced listening with superior audio quality and recognition"""
    global detected_language, retry_count

    if not audio_available or not speech_available:
        print("\n💬 You: ", end="")
        text = input().strip()
        logger.info(f"User input (text mode): {text}")
        return text

    print("\n🎙️  Listening... (speak now)")

    try:
        # ENHANCED AUDIO CAPTURE
        duration = 8  # Longer capture time for better quality
        samplerate = 16000  # Standard recognition rate
        channels = 1

        print("⏱️  Recording...", end="", flush=True)

        # Better audio recording
        audio_data = sd.rec(int(duration * samplerate),
                            samplerate=samplerate,
                            channels=channels,
                            dtype='int16',
                            blocksize=2048)
        sd.wait()

        # ENHANCED SPEECH RECOGNITION
        recognizer = sr.Recognizer()

        # Optimized energy thresholds for better detection
        recognizer.energy_threshold = 300  # Lower to catch quieter speech
        recognizer.dynamic_energy_threshold = True
        recognizer.dynamic_energy_adjustment_damping = 0.15
        recognizer.dynamic_energy_ratio = 1.5

        # Phrase time limit for natural speech
        recognizer.phrase_threshold = 0.1
        recognizer.non_speaking_duration = 0.5

        # Convert audio to BytesIO for processing
        audio_bytes = io.BytesIO()
        sf.write(audio_bytes, audio_data, samplerate,
                 format='WAV', subtype='PCM_16')
        audio_bytes.seek(0)

        # NOISE REDUCTION - Process audio
        with sr.AudioFile(audio_bytes) as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print(" Processing...", end="", flush=True)
            audio = recognizer.record(source)

        print(" Recognizing...", end="", flush=True)

        # MULTI-LANGUAGE RECOGNITION with retries
        languages = [detected_language]
        if detected_language != "en-US":
            languages.append("en-US")
        if detected_language != "ur-PK":
            languages.append("ur-PK")

        for lang in languages:
            try:
                text = recognizer.recognize_google(audio, language=lang)
                if text and len(text.strip()) > 0:
                    lang_name = "English" if lang == "en-US" else "Urdu" if lang == "ur-PK" else lang
                    detected_language = lang
                    db.save_preference("last_language", lang)
                    print(
                        f"\r✓ Heard ({lang_name}): {text}                    ")
                    logger.info(f"User input ({lang_name}): {text}")
                    retry_count = 0
                    return text
            except sr.UnknownValueError:
                print(f" [{lang}] unclear", end="", flush=True)
                continue
            except sr.RequestError as e:
                logger.warning(f"Speech API error: {e}")
                continue

        # RETRY LOGIC
        if retry < MAX_RETRIES:
            print(
                f"\r❌ Could not hear clearly. Try again... ({retry + 1}/{MAX_RETRIES})         ")
            retry_count += 1
            time.sleep(0.5)
            return listen_on_call(retry + 1)
        else:
            print(
                "\r❌ Could not hear after multiple attempts. Using text input...           ")
            retry_count = 0
            print("\n💬 Type your command: ", end="")
            return input().strip()

    except KeyboardInterrupt:
        logger.warning("Audio recording cancelled")
        print("\n📞 Recording cancelled")
        return None

    except Exception as e:
        logger.error(f"Audio error: {e}")
        print(
            f"\r⚠ Audio error: {str(e)[:40]}. Retrying with text input...           ")
        if retry < MAX_RETRIES:
            time.sleep(0.5)
            return listen_on_call(retry + 1)
        else:
            print("\n💬 Type your command: ", end="")
            return input().strip()


async def get_ai_response_on_call(user_message, task_context=""):
    """Get AI response with error handling and retry logic"""
    global retry_count

    try:
        conversation_history.append({"role": "user", "content": user_message})

        system_prompt = f"""You are a professional AI assistant in a voice call.
        You help with tasks, answer questions, and provide guidance.
        Current context: {task_context if task_context else 'Starting new conversation'}
        Keep responses concise (2-3 sentences) and natural for voice interaction."""

        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                *conversation_history
            ],
            temperature=0.7,
            max_tokens=150
        )

        ai_response = response.choices[0].message.content
        conversation_history.append(
            {"role": "assistant", "content": ai_response})
        retry_count = 0
        return ai_response

    except Exception as e:
        logger.error(f"AI request error: {e}")
        return f"I encountered an error. Could you please rephrase that?"


def translate_urdu_command(text):
    """Convert Urdu commands to English for processing"""
    # Urdu to English translation map for common commands
    urdu_translations = {
        # Open commands
        'کھولیں': 'open',
        'شروع کریں': 'open',
        'کھول': 'open',
        'شروع': 'open',

        # App names
        'ورڈ': 'word',
        'ایکسیل': 'excel',
        'پاورپوائنٹ': 'powerpoint',
        'کروم': 'chrome',
        'یوٹیوب': 'youtube',
        'گوگل': 'google',
        'نوٹ پیڈ': 'notepad',
        'کیلکولیٹر': 'calculator',
        'ای میل': 'outlook',

        # Actions
        'تلاش کریں': 'search',
        'تلاش': 'search',
        'دیکھیں': 'show',
        'بند کریں': 'close',
        'منیمائز': 'minimize',
        'میکسمائز': 'maximize',
        'بند': 'close',
    }

    result = text.lower()
    for urdu, english in urdu_translations.items():
        if urdu in result:
            result = result.replace(urdu, english)

    return result


# ==================================================================================
# INTELLIGENT COMMAND MATCHING SYSTEM - UNDERSTANDS ANY COMMAND VARIATION
# ==================================================================================

def calculate_similarity(str1, str2):
    """Calculate string similarity (0-1 scale) using Levenshtein-like approach"""
    str1, str2 = str1.lower(), str2.lower()
    if str1 == str2:
        return 1.0

    # Create a simple similarity metric
    matches = sum(1 for a, b in zip(str1, str2) if a == b)
    max_len = max(len(str1), len(str2))
    return matches / max_len if max_len > 0 else 0.0


def extract_keywords(command):
    """Extract meaningful keywords from command"""
    # Common filler words to ignore
    stopwords = {'the', 'a', 'an', 'and', 'or', 'is', 'it', 'to', 'for', 'with', 'of', 'in', 'on', 'at', 'by',
                 'from', 'up', 'about', 'out', 'into', 'through', 'during', 'please', 'can', 'could', 'would', 'should'}

    cmd_lower = command.lower()
    words = cmd_lower.split()

    # Filter out stopwords
    keywords = [w.strip('.,!?;:') for w in words if w.lower()
                not in stopwords and len(w.strip('.,!?;:')) > 2]

    return keywords


def find_best_match(command, keywords_list):
    """Find best matching command from a list using keyword matching"""
    cmd_keywords = extract_keywords(command)

    best_match = None
    best_score = 0.0

    for keyword_group, action_name in keywords_list:
        # Count matching keywords
        matched = sum(1 for kw in cmd_keywords if any(
            kw in kg or calculate_similarity(kw, kg) > 0.75
            for kg in keyword_group
        ))

        # Calculate score based on keyword matches
        if matched > 0:
            score = matched / max(len(cmd_keywords), len(keyword_group))

            # Boost score if exact keyword match found
            for kg in keyword_group:
                if kg in command.lower():
                    score += 0.2

            if score > best_score:
                best_score = score
                best_match = action_name

    return best_match if best_score > 0.3 else None


# Define command patterns for fuzzy matching
COMMAND_PATTERNS = {
    'chrome': {
        'keywords': ['chrome', 'google', 'browser', 'web'],
        'variations': ['open chrome', 'start chrome', 'launch chrome', 'open google chrome', 'open browser']
    },
    'firefox': {
        'keywords': ['firefox', 'mozilla'],
        'variations': ['open firefox', 'start firefox', 'launch firefox', 'open mozilla']
    },
    'word': {
        'keywords': ['word', 'document', 'doc', 'microsoft word'],
        'variations': ['open word', 'start word', 'launch word', 'open microsoft word', 'open doc']
    },
    'excel': {
        'keywords': ['excel', 'spreadsheet', 'sheet', 'microsoft excel'],
        'variations': ['open excel', 'start excel', 'launch excel', 'open spreadsheet']
    },
    'youtube': {
        'keywords': ['youtube', 'video', 'tube', 'yt'],
        'variations': ['open youtube', 'go to youtube', 'search youtube', 'youtube search']
    },
    'google': {
        'keywords': ['google', 'search', 'look up', 'find'],
        'variations': ['open google', 'google search', 'search for', 'find']
    },
    'notepad': {
        'keywords': ['notepad', 'note', 'text', 'editor'],
        'variations': ['open notepad', 'start notepad', 'open note', 'open text editor']
    },
    'calculator': {
        'keywords': ['calculator', 'calc', 'math', 'calculate'],
        'variations': ['open calculator', 'start calculator', 'open calc', 'do math']
    },
    'powerpoint': {
        'keywords': ['powerpoint', 'presentation', 'ppt', 'slides'],
        'variations': ['open powerpoint', 'start presentation', 'open slides']
    },
    'outlook': {
        'keywords': ['outlook', 'mail', 'email', 'inbox'],
        'variations': ['open outlook', 'check email', 'open mail']
    },
    'play': {
        'keywords': ['play', 'resume', 'start'],
        'variations': ['play video', 'start playing', 'resume', 'hit play']
    },
    'pause': {
        'keywords': ['pause', 'stop', 'hold'],
        'variations': ['pause video', 'pause playback', 'hold', 'stop playing']
    },
    'next': {
        'keywords': ['next', 'skip', 'forward', 'advance'],
        'variations': ['next video', 'skip', 'go next', 'advance']
    },
    'previous': {
        'keywords': ['previous', 'back', 'rewind'],
        'variations': ['previous video', 'go back', 'rewind', 'back']
    },
    'fullscreen': {
        'keywords': ['fullscreen', 'full screen', 'expand', 'maximize'],
        'variations': ['fullscreen', 'full screen', 'expand video']
    },
    'save': {
        'keywords': ['save', 'save file', 'save document'],
        'variations': ['save', 'save file', 'save document', 'save it']
    },
    'close': {
        'keywords': ['close', 'exit', 'quit', 'shut down'],
        'variations': ['close', 'exit', 'quit', 'shut down', 'close window']
    },
    'minimize': {
        'keywords': ['minimize', 'minimize window'],
        'variations': ['minimize', 'minimize window', 'hide window']
    },
    'maximize': {
        'keywords': ['maximize', 'maximize window', 'fullscreen window'],
        'variations': ['maximize', 'maximize window', 'fullscreen']
    },
    'refresh': {
        'keywords': ['refresh', 'reload', 'rebase'],
        'variations': ['refresh', 'reload', 'rebase page']
    },
    'screenshot': {
        'keywords': ['screenshot', 'screen shot', 'screenshot image'],
        'variations': ['take screenshot', 'screenshot', 'take screenshot', 'capture screen']
    }
}


def intelligent_command_match(command):
    """
    Intelligently match command using MULTIPLE strategies:
    1. Exact keyword matching
    2. Partial keyword matching  
    3. Fuzzy matching for typos and variations
    4. Semantic similarity scoring
    5. Keyword extraction and analysis
    """
    import difflib

    cmd_lower = command.lower()

    # Strategy 1: Exact keyword match with highest priority
    for cmd_name, patterns in COMMAND_PATTERNS.items():
        for keyword in patterns['keywords']:
            if keyword in cmd_lower:
                return cmd_name
        for variation in patterns['variations']:
            if variation in cmd_lower:
                return cmd_name

    # Strategy 2: Partial keyword match (word-by-word)
    for cmd_name, patterns in COMMAND_PATTERNS.items():
        for keyword in patterns['keywords']:
            # Split keyword into words and check if any appear in command
            keyword_words = keyword.split()
            for kw in keyword_words:
                if kw in cmd_lower and len(kw) > 2:
                    return cmd_name

    # Strategy 3: Fuzzy matching with difflib SequenceMatcher
    best_match = None
    best_score = 0.0

    for cmd_name, patterns in COMMAND_PATTERNS.items():
        # Check keywords with fuzzy matching
        for keyword in patterns['keywords']:
            # Full string matching
            similarity = difflib.SequenceMatcher(
                None, cmd_lower, keyword).ratio()
            if similarity > best_score and similarity > 0.6:
                best_score = similarity
                best_match = cmd_name

            # Check if keywords appear as substrings or similar
            for word in cmd_lower.split():
                word_clean = word.strip('.,!?;:')
                if len(word_clean) > 2:
                    word_similarity = difflib.SequenceMatcher(
                        None, word_clean, keyword).ratio()
                    if word_similarity > best_score and word_similarity > 0.75:
                        best_score = word_similarity
                        best_match = cmd_name

        # Check variations with fuzzy matching
        for variation in patterns['variations']:
            similarity = difflib.SequenceMatcher(
                None, cmd_lower, variation).ratio()
            if similarity > best_score and similarity > 0.6:
                best_score = similarity
                best_match = cmd_name

            # Check word-by-word fuzzy matching
            variation_words = variation.split()
            for cmd_word in cmd_lower.split():
                cmd_word_clean = cmd_word.strip('.,!?;:')
                for var_word in variation_words:
                    if len(cmd_word_clean) > 2 and len(var_word) > 2:
                        word_sim = difflib.SequenceMatcher(
                            None, cmd_word_clean, var_word).ratio()
                        if word_sim > best_score and word_sim > 0.75:
                            best_score = word_sim
                            best_match = cmd_name

    # Strategy 4: Keyword-based semantic matching
    cmd_keywords = extract_keywords(cmd_lower)
    if cmd_keywords:
        best_keyword_match = None
        best_keyword_score = 0.0

        for cmd_name, patterns in COMMAND_PATTERNS.items():
            # Count how many keywords match
            keyword_matches = 0
            for cmd_kw in cmd_keywords:
                for pattern_kw in patterns['keywords']:
                    sim = difflib.SequenceMatcher(
                        None, cmd_kw, pattern_kw).ratio()
                    if sim > 0.7:
                        keyword_matches += 1
                        break

            if keyword_matches > 0:
                score = keyword_matches / \
                    max(len(cmd_keywords), len(patterns['keywords']))
                if score > best_keyword_score:
                    best_keyword_score = score
                    best_keyword_match = cmd_name

        if best_keyword_match and best_keyword_score > 0.4:
            if best_keyword_score > best_score:
                best_match = best_keyword_match
                best_score = best_keyword_score

    return best_match if best_score > 0.4 else None


async def execute_task_step(command):
    """Execute a task step with INTELLIGENT command understanding - supports ANY command variation"""
    # Translate Urdu commands to English patterns
    processed_command = translate_urdu_command(command)
    cmd_lower = processed_command.lower()

    # Debug output
    print(f"🔍 [DEBUG] Raw input: '{command}'")
    print(f"🔍 [DEBUG] Processed: '{cmd_lower}'")
    logger.info(f"Processing command: {cmd_lower}")

    # ==================================================================================
    # INTELLIGENT COMMAND MATCHING - Fuzzy, semantic, and keyword-based
    # ==================================================================================
    # First, try intelligent fuzzy matching
    matched_command = intelligent_command_match(cmd_lower)
    if matched_command:
        print(
            f"🧠 [INTELLIGENT MATCH] Detected: '{matched_command}' from '{cmd_lower}'")
        logger.info(f"Intelligent match found: {matched_command}")
        # Use the matched command name as the basis for execution
        cmd_lower = matched_command

    try:
        # ====================================================================================
        # CHROME / FIREFOX / EDGE / INTERNET EXPLORER
        # ====================================================================================
        if 'chrome' in cmd_lower:
            print("✅ MATCH: Opening Chrome")
            speak("Opening Google Chrome")
            try:
                # Try multiple Chrome paths
                chrome_paths = [
                    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
                    'chrome'  # Fallback
                ]
                for path in chrome_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('chrome', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Chrome")
            return True, "Opened Chrome"

        if 'firefox' in cmd_lower:
            print("✅ MATCH: Opening Firefox")
            speak("Opening Firefox")
            try:
                # Try multiple Firefox paths
                firefox_paths = [
                    r'C:\Program Files\Mozilla Firefox\firefox.exe',
                    r'C:\Program Files (x86)\Mozilla Firefox\firefox.exe',
                    'firefox'  # Fallback
                ]
                for path in firefox_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('firefox', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Firefox")
            return True, "Opened Firefox"

        if 'edge' in cmd_lower or 'microsoft edge' in cmd_lower:
            print("✅ MATCH: Opening Edge")
            speak("Opening Microsoft Edge")
            try:
                # Try multiple Edge paths
                edge_paths = [
                    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
                    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
                    'msedge'  # Fallback
                ]
                for path in edge_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('msedge', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Edge")
            return True, "Opened Edge"

        if 'explorer' in cmd_lower and 'file' in cmd_lower:
            print("✅ MATCH: Opening File Explorer")
            speak("Opening File Explorer")
            subprocess.Popen('explorer', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened File Explorer")
            return True, "Opened File Explorer"

        # ====================================================================================
        # MICROSOFT OFFICE - WORD
        # ====================================================================================
        if 'word' in cmd_lower:
            print("✅ MATCH: Opening Word")
            speak("Opening Microsoft Word")
            try:
                # Try multiple Word paths
                word_paths = [
                    r'C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE',
                    r'C:\Program Files\Microsoft Office\Office16\WINWORD.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\Office16\WINWORD.EXE',
                    'winword'  # Fallback
                ]
                for path in word_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('winword', shell=True)
            await asyncio.sleep(3)
            logger.info("Opened Word")
            return True, "Opened Word"

        # ====================================================================================
        # MICROSOFT OFFICE - EXCEL
        # ====================================================================================
        if 'excel' in cmd_lower or 'spreadsheet' in cmd_lower:
            print("✅ MATCH: Opening Excel")
            speak("Opening Microsoft Excel")
            try:
                # Try multiple Excel paths
                excel_paths = [
                    r'C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\root\Office16\EXCEL.EXE',
                    r'C:\Program Files\Microsoft Office\Office16\EXCEL.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\Office16\EXCEL.EXE',
                    'excel'  # Fallback
                ]
                for path in excel_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('excel', shell=True)
            await asyncio.sleep(3)
            logger.info("Opened Excel")
            return True, "Opened Excel"

        # ====================================================================================
        # MICROSOFT OFFICE - POWERPOINT
        # ====================================================================================
        if 'powerpoint' in cmd_lower or 'ppt' in cmd_lower or 'presentation' in cmd_lower:
            print("✅ MATCH: Opening PowerPoint")
            speak("Opening Microsoft PowerPoint")
            try:
                # Try multiple PowerPoint paths
                ppt_paths = [
                    r'C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\root\Office16\POWERPNT.EXE',
                    r'C:\Program Files\Microsoft Office\Office16\POWERPNT.EXE',
                    r'C:\Program Files (x86)\Microsoft Office\Office16\POWERPNT.EXE',
                    'powerpnt'  # Fallback
                ]
                for path in ppt_paths:
                    try:
                        subprocess.Popen(path, shell=True)
                        break
                    except:
                        pass
            except:
                subprocess.Popen('powerpnt', shell=True)
            await asyncio.sleep(3)
            logger.info("Opened PowerPoint")
            return True, "Opened PowerPoint"

        # ====================================================================================
        # MICROSOFT OFFICE - OTHER
        # ====================================================================================
        if 'outlook' in cmd_lower:
            print("✅ MATCH: Opening Outlook")
            speak("Opening Microsoft Outlook")
            subprocess.Popen('outlook', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Outlook")
            return True, "Opened Outlook"

        if 'access' in cmd_lower:
            print("✅ MATCH: Opening Access")
            speak("Opening Microsoft Access")
            subprocess.Popen('msaccess', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Access")
            return True, "Opened Access"

        if 'publisher' in cmd_lower:
            print("✅ MATCH: Opening Publisher")
            speak("Opening Microsoft Publisher")
            subprocess.Popen('mspub', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Publisher")
            return True, "Opened Publisher"

        if 'onenote' in cmd_lower:
            print("✅ MATCH: Opening OneNote")
            speak("Opening Microsoft OneNote")
            subprocess.Popen('onenote', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened OneNote")
            return True, "Opened OneNote"

        if 'teams' in cmd_lower:
            print("✅ MATCH: Opening Teams")
            speak("Opening Microsoft Teams")
            subprocess.Popen('teams', shell=True)
            await asyncio.sleep(3)
            logger.info("Opened Teams")
            return True, "Opened Teams"

        # ====================================================================================
        # COMMUNICATION APPS
        # ====================================================================================
        if 'skype' in cmd_lower:
            print("✅ MATCH: Opening Skype")
            speak("Opening Skype")
            subprocess.Popen('skype', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Skype")
            return True, "Opened Skype"

        if 'discord' in cmd_lower:
            print("✅ MATCH: Opening Discord")
            speak("Opening Discord")
            subprocess.Popen('discord', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Discord")
            return True, "Opened Discord"

        if 'telegram' in cmd_lower:
            print("✅ MATCH: Opening Telegram")
            speak("Opening Telegram")
            subprocess.Popen('telegram', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Telegram")
            return True, "Opened Telegram"

        if 'whatsapp' in cmd_lower:
            print("✅ MATCH: Opening WhatsApp")
            speak("Opening WhatsApp")
            subprocess.Popen('whatsapp', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened WhatsApp")
            return True, "Opened WhatsApp"

        # ====================================================================================
        # ADDITIONAL APPS - Productivity, Media, Browsers
        # ====================================================================================
        if 'notepad++' in cmd_lower or 'notepad plus' in cmd_lower:
            print("✅ MATCH: Opening Notepad++")
            speak("Opening Notepad Plus Plus")
            subprocess.Popen('notepad++', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Notepad++")
            return True, "Opened Notepad++"

        if '7-zip' in cmd_lower or '7zip' in cmd_lower:
            print("✅ MATCH: Opening 7-Zip")
            speak("Opening 7-Zip")
            subprocess.Popen('7zfm', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened 7-Zip")
            return True, "Opened 7-Zip"

        if 'winrar' in cmd_lower:
            print("✅ MATCH: Opening WinRAR")
            speak("Opening WinRAR")
            subprocess.Popen('winrar', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened WinRAR")
            return True, "Opened WinRAR"

        if 'powershell' in cmd_lower:
            print("✅ MATCH: Opening PowerShell")
            speak("Opening PowerShell")
            subprocess.Popen('powershell', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened PowerShell")
            return True, "Opened PowerShell"

        if 'command prompt' in cmd_lower or 'cmd' in cmd_lower:
            print("✅ MATCH: Opening Command Prompt")
            speak("Opening Command Prompt")
            subprocess.Popen('cmd', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Command Prompt")
            return True, "Opened Command Prompt"

        if 'control panel' in cmd_lower:
            print("✅ MATCH: Opening Control Panel")
            speak("Opening Control Panel")
            subprocess.Popen('control', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Control Panel")
            return True, "Opened Control Panel"

        if 'file manager' in cmd_lower or 'file explorer' in cmd_lower:
            print("✅ MATCH: Opening File Manager")
            speak("Opening File Manager")
            subprocess.Popen('explorer', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened File Manager")
            return True, "Opened File Manager"

        # ====================================================================================
        # SYSTEM UTILITIES
        # ====================================================================================
        if 'notepad' in cmd_lower:
            print("✅ MATCH: Opening Notepad")
            speak("Opening Notepad")
            subprocess.Popen('notepad', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Notepad")
            return True, "Opened Notepad"

        if 'calculator' in cmd_lower or 'calc' in cmd_lower:
            print("✅ MATCH: Opening Calculator")
            speak("Opening Calculator")
            subprocess.Popen('calc', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Calculator")
            return True, "Opened Calculator"

        if 'paint' in cmd_lower:
            print("✅ MATCH: Opening Paint")
            speak("Opening Paint")
            subprocess.Popen('mspaint', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Paint")
            return True, "Opened Paint"

        if 'wordpad' in cmd_lower:
            print("✅ MATCH: Opening WordPad")
            speak("Opening WordPad")
            subprocess.Popen('wordpad', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened WordPad")
            return True, "Opened WordPad"

        if 'task manager' in cmd_lower:
            print("✅ MATCH: Opening Task Manager")
            speak("Opening Task Manager")
            subprocess.Popen('taskmgr', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Task Manager")
            return True, "Opened Task Manager"

        if 'settings' in cmd_lower:
            print("✅ MATCH: Opening Settings")
            speak("Opening Windows Settings")
            subprocess.Popen('ms-settings:', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Settings")
            return True, "Opened Settings"

        if 'regedit' in cmd_lower or 'registry' in cmd_lower:
            print("✅ MATCH: Opening Registry Editor")
            speak("Opening Registry Editor")
            subprocess.Popen('regedit', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Registry Editor")
            return True, "Opened Registry Editor"

        # ====================================================================================
        # MEDIA & ENTERTAINMENT
        # ====================================================================================
        if 'vlc' in cmd_lower:
            print("✅ MATCH: Opening VLC")
            speak("Opening VLC Media Player")
            subprocess.Popen('vlc', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened VLC")
            return True, "Opened VLC"

        if 'spotify' in cmd_lower:
            print("✅ MATCH: Opening Spotify")
            speak("Opening Spotify")
            subprocess.Popen('spotify', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Spotify")
            return True, "Opened Spotify"

        if 'photos' in cmd_lower:
            print("✅ MATCH: Opening Photos")
            speak("Opening Photos")
            subprocess.Popen('photos', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Photos")
            return True, "Opened Photos"

        if 'groove music' in cmd_lower:
            print("✅ MATCH: Opening Groove Music")
            speak("Opening Groove Music")
            subprocess.Popen('groovemusic', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened Groove Music")
            return True, "Opened Groove Music"

        # ====================================================================================
        # DEVELOPMENT TOOLS
        # ====================================================================================
        if 'vscode' in cmd_lower or 'visual studio code' in cmd_lower:
            print("✅ MATCH: Opening VS Code")
            speak("Opening Visual Studio Code")
            subprocess.Popen('code', shell=True)
            await asyncio.sleep(2)
            logger.info("Opened VS Code")
            return True, "Opened VS Code"

        if 'visual studio' in cmd_lower and 'code' not in cmd_lower:
            print("✅ MATCH: Opening Visual Studio")
            speak("Opening Visual Studio")
            subprocess.Popen('devenv', shell=True)
            await asyncio.sleep(3)
            logger.info("Opened Visual Studio")
            return True, "Opened Visual Studio"

        if 'sublime' in cmd_lower:
            print("✅ MATCH: Opening Sublime Text")
            speak("Opening Sublime Text")
            subprocess.Popen('subl', shell=True)
            await asyncio.sleep(1)
            logger.info("Opened Sublime Text")
            return True, "Opened Sublime Text"

        # ====================================================================================
        # WEB OPERATIONS - YouTube, Google, Websites
        # ====================================================================================
        if 'youtube' in cmd_lower:
            print("✅ MATCH: Opening YouTube")

            # Extract search query if present
            search_query = None
            if 'search' in cmd_lower:
                # Extract text after 'search' or 'for'
                if 'search for' in cmd_lower:
                    search_query = cmd_lower.split('search for', 1)[-1].strip()
                elif 'search' in cmd_lower:
                    search_query = cmd_lower.split('search', 1)[-1].strip()

            # Look for intent keywords
            if 'song' in cmd_lower or 'music' in cmd_lower:
                search_query = cmd_lower.replace('youtube', '').replace(
                    'open', '').replace('song', '').replace('music', '').strip()

            try:
                import webbrowser
                if search_query and len(search_query) > 2:
                    speak(f"Opening YouTube and searching for {search_query}")
                    url = f"https://www.youtube.com/results?search_query={search_query.replace(' ', '+')}"
                    webbrowser.open(url)
                    logger.info(
                        f"Opened YouTube - searched for {search_query}")

                    # Auto-play the first result after a delay
                    await asyncio.sleep(3)
                    if automation_available:
                        print("🎵 Auto-playing first result...")
                        # Click on first video result and press play
                        pyautogui.press('enter')
                        await asyncio.sleep(1)
                        pyautogui.press('space')  # Play/Pause toggle
                        speak(f"Now playing {search_query}")
                        logger.info(f"Auto-playing: {search_query}")

                    return True, f"Opened YouTube - playing {search_query}"
                else:
                    speak("Opening YouTube")
                    url = "https://www.youtube.com"
                    webbrowser.open(url)
                    logger.info("Opened YouTube")
                    return True, "Opened YouTube"
            except Exception as e:
                logger.error(f"Error opening YouTube: {e}")
                speak("I couldn't open YouTube. Please check your internet connection.")
                return False, None

        if 'google' in cmd_lower or ('search' in cmd_lower and 'youtube' not in cmd_lower):
            print("✅ MATCH: Google Search")

            # Extract search term
            search_term = None
            if 'search for' in cmd_lower:
                search_term = cmd_lower.split('search for', 1)[-1].strip()
            elif 'search' in cmd_lower:
                search_term = cmd_lower.replace(
                    'google', '').replace('search', '').strip()

            try:
                import webbrowser
                if search_term and len(search_term) > 2:
                    speak(f"Searching Google for {search_term}")
                    webbrowser.open(
                        f"https://www.google.com/search?q={search_term.replace(' ', '+')}")
                    logger.info(f"Searched Google for {search_term}")
                    return True, f"Searched for {search_term}"
                else:
                    speak("Opening Google")
                    webbrowser.open("https://www.google.com")
                    logger.info("Opened Google")
                    return True, "Opened Google"
            except Exception as e:
                logger.error(f"Error with Google search: {e}")
                speak("I couldn't open Google. Please check your internet connection.")
                return False, None

        # ====================================================================================
        # MEDIA PLAYBACK CONTROLS - Play, Pause, Next, Previous, Volume
        # ====================================================================================
        if 'play' in cmd_lower and 'youtube' not in cmd_lower:
            print("✅ MATCH: Play command")
            if automation_available:
                speak("Playing")
                pyautogui.press('space')  # Space bar to play/pause
                await asyncio.sleep(0.5)
                logger.info("Executed Play (Space)")
                return True, "Playing"

        if 'pause' in cmd_lower or 'stop' in cmd_lower:
            print("✅ MATCH: Pause/Stop command")
            if automation_available:
                speak("Pausing")
                pyautogui.press('space')  # Space bar to play/pause
                await asyncio.sleep(0.5)
                logger.info("Executed Pause (Space)")
                return True, "Paused"

        if 'next' in cmd_lower or 'skip' in cmd_lower:
            print("✅ MATCH: Next/Skip command")
            if automation_available:
                speak("Skipping to next")
                pyautogui.press('n')  # YouTube shortcut for next
                await asyncio.sleep(0.5)
                logger.info("Executed Next (N)")
                return True, "Skipped to next"

        if 'previous' in cmd_lower or 'back' in cmd_lower or 'last song' in cmd_lower:
            print("✅ MATCH: Previous command")
            if automation_available:
                speak("Going to previous")
                pyautogui.press('p')  # YouTube shortcut for previous
                await asyncio.sleep(0.5)
                logger.info("Executed Previous (P)")
                return True, "Playing previous"

        if 'fullscreen' in cmd_lower:
            print("✅ MATCH: Fullscreen command")
            if automation_available:
                speak("Entering fullscreen")
                pyautogui.press('f')  # YouTube fullscreen shortcut
                await asyncio.sleep(0.5)
                logger.info("Executed Fullscreen (F)")
                return True, "Entered fullscreen"

        if 'exit fullscreen' in cmd_lower or 'normal screen' in cmd_lower:
            print("✅ MATCH: Exit fullscreen command")
            if automation_available:
                speak("Exiting fullscreen")
                pyautogui.press('f')  # Toggle fullscreen off
                await asyncio.sleep(0.5)
                logger.info("Executed Exit Fullscreen")
                return True, "Exited fullscreen"

        # ====================================================================================
        # KEYBOARD SHORTCUTS & FILE OPERATIONS
        # ====================================================================================
        if 'save' in cmd_lower:
            print("✅ MATCH: Save shortcut")
            if automation_available:
                speak("Saving file")
                pyautogui.hotkey('ctrl', 's')
                await asyncio.sleep(1)
                logger.info("Executed Save (Ctrl+S)")
                return True, "File saved"

        if 'close' in cmd_lower:
            print("✅ MATCH: Close shortcut")
            if automation_available:
                speak("Closing window")
                pyautogui.hotkey('alt', 'f4')
                await asyncio.sleep(0.5)
                logger.info("Executed Close (Alt+F4)")
                return True, "Window closed"

        if 'copy' in cmd_lower:
            print("✅ MATCH: Copy shortcut")
            if automation_available:
                speak("Copying")
                pyautogui.hotkey('ctrl', 'c')
                await asyncio.sleep(0.5)
                logger.info("Executed Copy (Ctrl+C)")
                return True, "Content copied"

        if 'paste' in cmd_lower:
            print("✅ MATCH: Paste shortcut")
            if automation_available:
                speak("Pasting")
                pyautogui.hotkey('ctrl', 'v')
                await asyncio.sleep(0.5)
                logger.info("Executed Paste (Ctrl+V)")
                return True, "Content pasted"

        if 'cut' in cmd_lower:
            print("✅ MATCH: Cut shortcut")
            if automation_available:
                speak("Cutting")
                pyautogui.hotkey('ctrl', 'x')
                await asyncio.sleep(0.5)
                logger.info("Executed Cut (Ctrl+X)")
                return True, "Content cut"

        if 'select all' in cmd_lower or 'select everything' in cmd_lower:
            print("✅ MATCH: Select All shortcut")
            if automation_available:
                speak("Selecting all")
                pyautogui.hotkey('ctrl', 'a')
                await asyncio.sleep(0.5)
                logger.info("Executed Select All (Ctrl+A)")
                return True, "All selected"

        if 'undo' in cmd_lower:
            print("✅ MATCH: Undo shortcut")
            if automation_available:
                speak("Undoing last action")
                pyautogui.hotkey('ctrl', 'z')
                await asyncio.sleep(0.5)
                logger.info("Executed Undo (Ctrl+Z)")
                return True, "Action undone"

        if 'redo' in cmd_lower:
            print("✅ MATCH: Redo shortcut")
            if automation_available:
                speak("Redoing action")
                pyautogui.hotkey('ctrl', 'y')
                await asyncio.sleep(0.5)
                logger.info("Executed Redo (Ctrl+Y)")
                return True, "Action redone"

        if 'print' in cmd_lower:
            print("✅ MATCH: Print shortcut")
            if automation_available:
                speak("Opening print dialog")
                pyautogui.hotkey('ctrl', 'p')
                await asyncio.sleep(1)
                logger.info("Executed Print (Ctrl+P)")
                return True, "Print dialog opened"

        if 'find' in cmd_lower or 'search' in cmd_lower and 'youtube' not in cmd_lower and 'google' not in cmd_lower:
            print("✅ MATCH: Find shortcut")
            if automation_available:
                speak("Opening find")
                pyautogui.hotkey('ctrl', 'f')
                await asyncio.sleep(0.5)
                logger.info("Executed Find (Ctrl+F)")
                return True, "Find dialog opened"

        if 'new window' in cmd_lower or 'new tab' in cmd_lower:
            print("✅ MATCH: New tab/window")
            if automation_available:
                speak("Opening new tab")
                pyautogui.hotkey('ctrl', 't')
                await asyncio.sleep(1)
                logger.info("Executed New Tab (Ctrl+T)")
                return True, "New tab opened"

        if 'refresh' in cmd_lower or 'reload' in cmd_lower:
            print("✅ MATCH: Refresh page")
            if automation_available:
                speak("Refreshing page")
                pyautogui.press('f5')
                await asyncio.sleep(1)
                logger.info("Executed Refresh (F5)")
                return True, "Page refreshed"

        if 'minimize' in cmd_lower:
            print("✅ MATCH: Minimize shortcut")
            if automation_available:
                speak("Minimizing window")
                pyautogui.hotkey('win', 'down')
                await asyncio.sleep(0.5)
                logger.info("Executed Minimize (Win+Down)")
                return True, "Window minimized"

        if 'maximize' in cmd_lower:
            print("✅ MATCH: Maximize shortcut")
            if automation_available:
                speak("Maximizing window")
                pyautogui.hotkey('win', 'up')
                await asyncio.sleep(0.5)
                logger.info("Executed Maximize (Win+Up)")
                return True, "Window maximized"

        if 'screenshot' in cmd_lower or 'screen capture' in cmd_lower or 'capture screen' in cmd_lower:
            print("✅ MATCH: Screenshot")
            if automation_available:
                speak("Taking screenshot")
                pyautogui.hotkey('win', 'shift', 's')
                await asyncio.sleep(1)
                logger.info("Took screenshot")
                return True, "Screenshot taken"

        if 'lock' in cmd_lower:
            print("✅ MATCH: Lock computer")
            speak("Locking computer")
            subprocess.run(['powershell', '-Command', 'rundll32.exe user32.dll,LockWorkStation'],
                           capture_output=True)
            logger.info("Locked computer")
            return True, "Computer locked"

        # ====================================================================================
        # TIME & DATE
        # ====================================================================================
        if 'time' in cmd_lower or 'what time' in cmd_lower or 'current time' in cmd_lower:
            print("✅ MATCH: Tell time")
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"It's {current_time}")
            logger.info(f"Told time: {current_time}")
            return True, f"Current time: {current_time}"

        if 'date' in cmd_lower or 'today' in cmd_lower or 'what date' in cmd_lower:
            print("✅ MATCH: Tell date")
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {current_date}")
            logger.info(f"Told date: {current_date}")
            return True, f"Current date: {current_date}"

        # ====================================================================================
        # AUDIO CONTROL
        # ====================================================================================
        if 'volume up' in cmd_lower or 'increase volume' in cmd_lower or 'louder' in cmd_lower:
            print("✅ MATCH: Volume up")
            speak("Increasing volume")
            for _ in range(5):
                try:
                    subprocess.run(['powershell', '-Command',
                                    '(New-Object -ComObject WScript.Shell).SendKeys([char]175)'],
                                   capture_output=True, timeout=2)
                except:
                    pass
            logger.info("Increased volume")
            return True, "Volume increased"

        if 'volume down' in cmd_lower or 'decrease volume' in cmd_lower or 'quieter' in cmd_lower:
            print("✅ MATCH: Volume down")
            speak("Decreasing volume")
            for _ in range(5):
                try:
                    subprocess.run(['powershell', '-Command',
                                    '(New-Object -ComObject WScript.Shell).SendKeys([char]174)'],
                                   capture_output=True, timeout=2)
                except:
                    pass
            logger.info("Decreased volume")
            return True, "Volume decreased"

        if 'mute' in cmd_lower or 'silence' in cmd_lower or 'quiet' in cmd_lower:
            print("✅ MATCH: Mute")
            speak("Muting audio")
            try:
                subprocess.run(['powershell', '-Command',
                                '(New-Object -ComObject WScript.Shell).SendKeys([char]173)'],
                               capture_output=True, timeout=2)
            except:
                pass
            logger.info("Muted audio")
            return True, "Audio muted"

    except Exception as e:
        print(f"❌ ERROR in execute_task_step: {e}")
        logger.error(f"Error executing task: {e}")

    # No match found
    print(f"❌ NO MATCH FOUND for: '{cmd_lower}'")
    logger.info(f"No direct action matched for: {cmd_lower}")
    return False, None


async def call_session():
    """Main call session - continuous conversation with professional features"""
    global call_active, waiting_for_next_step, current_task_steps, current_call_id, call_start_time, detected_language

    # Load user preferences
    detected_language = db.get_preference("last_language", "en-US")

    # Start recording session
    current_call_id = db.start_call()
    call_start_time = datetime.now()

    print("\n" + "="*70)
    print("📞 CALL CONNECTED - Professional AI Agent Session")
    print("="*70)
    print("\n💡 SESSION INFORMATION:")
    print("  • This is a professional, recorded call session")
    print("  • Speak naturally - AI will understand multi-step instructions")
    print("  • All interactions are logged for quality and improvement")
    print("  • Say 'end call' or 'goodbye' to disconnect")
    print("  • Your preferences are saved between calls")
    print("="*70)

    call_active = True
    logger.info("Call session started")

    # Greeting with language awareness
    greeting = "Hello! I'm your professional AI assistant. I'm ready to help you with any task. What would you like me to do?"
    speak(greeting, "high")

    task_context = ""
    consecutive_misunderstandings = 0

    while call_active:
        try:
            # Listen for user
            user_input = await asyncio.to_thread(listen_on_call)

            if not user_input:
                if consecutive_misunderstandings < 2:
                    speak(
                        "I didn't catch that. Could you please repeat or speak more clearly?")
                    consecutive_misunderstandings += 1
                else:
                    speak(
                        "I'm having trouble understanding. Would you like to continue or would you prefer to end the call?")
                    response = await asyncio.to_thread(listen_on_call)
                    if response and any(word in response.lower() for word in ['end', 'quit', 'no']):
                        call_active = False
                    consecutive_misunderstandings = 0
                continue

            consecutive_misunderstandings = 0
            print(f"\n👤 You: {user_input}")
            logger.info(f"User input: {user_input}")

            # Check for end call commands
            if any(word in user_input.lower() for word in ['end call', 'hang up', 'goodbye', 'bye', 'disconnect', 'quit']):
                speak("Thank you for calling! Session ended. Have a great day!", "high")
                call_active = False
                logger.info("Call ended by user")
                break

            # Handle continuation requests
            if any(phrase in user_input.lower() for phrase in ['next step', 'what next', 'continue', 'then what']):
                if current_task_steps:
                    speak("Let me guide you to the next step")
                    task_context = f"Continuing from: {current_task_steps[-1]}"
                else:
                    speak("What would you like me to do next?")
                    user_input = await asyncio.to_thread(listen_on_call)
                    if not user_input:
                        continue
                    print(f"\n👤 You: {user_input}")

            # Try to execute as direct action
            action_executed, action_result = await execute_task_step(user_input)

            if action_executed:
                # Action completed - update context
                current_task_steps.append(action_result)
                task_context = action_result
                logger.info(f"Task executed: {action_result}")
                print(f"✅ Task executed: {action_result}")

                # Ask for next step
                speak("Done! What would you like me to do next?", "high")
                waiting_for_next_step = True

            else:
                # Not a direct action - have conversation with AI
                print(f"📡 No direct action matched, asking AI...")
                ai_response = await get_ai_response_on_call(user_input, task_context)
                speak(ai_response, "high")

                # Check if AI suggested an action
                if any(word in ai_response.lower() for word in ['will', 'let me', 'can', 'shall', 'opening', 'searching']):
                    waiting_for_next_step = True
                    # Try to execute what AI suggested
                    if any(app in ai_response.lower() for app in ['open', 'search', 'opening', 'searching']):
                        await asyncio.sleep(1)  # Small delay before executing

        except KeyboardInterrupt:
            logger.warning("Call interrupted by user")
            speak("Call interrupted. Do you want to continue? Say yes or no.")
            response = await asyncio.to_thread(listen_on_call)
            if response and any(word in response.lower() for word in ['no', 'end', 'quit']):
                call_active = False
                speak("Ending call. Thank you!")
                logger.info("Call terminated by user")
                break
            else:
                speak("Continuing our call")
                continue

        except Exception as e:
            logger.error(f"Call session error: {e}")
            print(f"⚠ Call error: {e}")
            speak("I encountered a technical issue. Could you please repeat that?")
            continue

    # End call - save session data
    if current_call_id:
        db.end_call(current_call_id, len(
            current_task_steps), detected_language)

    # Print session summary
    print("\n" + "="*70)
    print("📞 CALL ENDED - Session Summary")
    print("="*70)
    duration = int((datetime.now() - call_start_time).total_seconds() /
                   60) if call_start_time else 0
    print(f"📊 Call Duration: {duration} minutes")
    print(f"📋 Total Steps Completed: {len(current_task_steps)}")

    if current_task_steps:
        print("\n✅ Tasks Accomplished:")
        for i, step in enumerate(current_task_steps, 1):
            print(f"   {i}. {step}")

    print("\n🙏 Thank you for using AI Assistant!")
    print("="*70)

    logger.info(
        f"Call session ended. Duration: {duration} min. Tasks: {len(current_task_steps)}")


async def main():
    """Main function - Start call with professional initialization"""
    print("\n" + "="*70)
    print("📞 VOICE CALL SYSTEM - Professional AI Agent (v2.0)")
    print("="*70)
    print("\n✨ ADVANCED FEATURES:")
    print("   🤖 Intelligent task execution")
    print("   🌐 Web browsing and search")
    print("   💾 Conversation memory and logging")
    print("   🔄 Error recovery and retry logic")
    print("   📱 Multi-language support (English, Urdu)")
    print("   📊 Call analytics and history")
    print("   🎤 Enhanced voice recognition")
    print("   ⚙️  System automation and control")
    print("\n" + "="*70)
    print("\n🔊 Please ensure:")
    print("   ✓ Microphone is connected and working")
    print("   ✓ Speakers/Headphones are connected")
    print("   ✓ Internet connection is active")
    print("   ✓ Quiet environment for better recognition")
    print("   ✓ API key (DEEPSEEK_API_KEY or OPENAI_API_KEY) is configured")
    print("="*70)

    # Show user stats if available
    try:
        import sqlite3
        conn = sqlite3.connect("voice_call_history.db")
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM call_history")
        call_count = cursor.fetchone()[0]
        cursor.execute("SELECT SUM(duration) FROM call_history")
        total_duration = cursor.fetchone()[0] or 0
        conn.close()

        if call_count > 0:
            print(f"\n📈 Your Statistics:")
            print(f"   • Total Calls: {call_count}")
            print(f"   • Total Duration: {total_duration} minutes")
            print(
                f"   • Average Call Length: {int(total_duration/call_count) if call_count else 0} minutes")
            print("="*70)
    except:
        pass

    input("\n📞 Press Enter to start the call...")

    # Start call session
    try:
        await call_session()
    except Exception as e:
        logger.error(f"Call session failed: {e}")
        print(f"\n❌ Call session error: {e}")
        import traceback
        traceback.print_exc()

    print("\n✅ Call system closed successfully!")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n📞 Call terminated by user")
        logger.info("Application terminated by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\nThank you for using Voice Call System!")
        print("Logs saved to: voice_logs/")
