# 🎤 Professional AI Voice Assistant - Version 2.0

**A powerful, intelligent voice-based AI agent system that can execute complex tasks through natural conversation.**

---

## ✨ What's New in v2.0

### Advanced Features

- ✅ **Intelligent Task Execution** - Understands and executes complex multi-step commands
- ✅ **Web Integration** - Browse, search, and navigate websites via voice
- ✅ **Conversation Memory** - Maintains context across your entire call session
- ✅ **Error Recovery** - Automatic retry logic with fallback mechanisms
- ✅ **Multi-Language Support** - English and Urdu with automatic detection
- ✅ **Call Analytics** - Track call history, duration, and accomplishments
- ✅ **Session Logging** - Every call is recorded for improvement and debugging
- ✅ **System Automation** - Full Windows automation (open apps, control files, screenshots)
- ✅ **Professional Quality** - Production-grade error handling and reliability

### Architecture Improvements

- **Database Storage** - Call history persistence with SQLite
- **Async Processing** - Non-blocking operations for better responsiveness
- **Advanced Logging** - Detailed logs for every action
- **User Preferences** - Saves your settings between calls
- **Timeout Protection** - API and process timeouts for reliability
- **Graceful Degradation** - Works in text mode if audio unavailable

---

## 🚀 Quick Start

### Method 1: Batch File (Easiest)

```batch
CALL.bat
```

### Method 2: Command Line

```bash
python voice_call.py
```

### Method 3: With API Key

```bash
set OPENAI_API_KEY=sk-...
python voice_call.py
```

---

## 📋 System Requirements

### Hardware

- 🎤 **Microphone** - Connected and working
- 🔊 **Speakers/Headphones** - For hearing AI responses
- 💻 **Windows PC** - (Also supports Linux/Mac with minor adjustments)
- 🌐 **Internet Connection** - Required for AI and voice services

### Software

- 🐍 **Python 3.8+**
- 📦 **Dependencies** (installed automatically):
  - `openai` - AI API client
  - `pyaudio` / `sounddevice` - Audio input/output
  - `speech_recognition` - Voice-to-text
  - `pyttsx3` - Text-to-speech
  - `pyautogui` - System automation
  - `requests` & `beautifulsoup4` - Web browsing

### API Key

- **OpenAI**: Set `OPENAI_API_KEY` environment variable
- **DeepSeek**: Set `DEEPSEEK_API_KEY` environment variable

---

## 🎯 Core Capabilities

### 1. **Application Control**

```
"Open Chrome"
"Open Word"
"Open Excel"
"Open PowerPoint"
"Open Notepad"
"Open Calculator"
"Close window"
"Minimize window"
"Maximize window"
```

### 2. **Web Operations**

```
"Search for Python tutorials"
"Open YouTube and show me songs"
"Visit github.com"
"Google information about AI"
```

### 3. **File Management**

```
"Save file"
"Take screenshot"
"Close window"
```

### 4. **System Control**

```
"What time is it?"
"What's today's date?"
"Volume up"
"Volume down"
"Lock screen"
```

### 5. **Conversation**

```
"I need help with..."
"Can you explain...?"
"How do I...?"
"What is...?"
```

---

## 💬 Usage Examples

### Example 1: Multi-Step Office Task

```
📞 CALL CONNECTED
🤖 AI: Hello! What would you like me to do?
👤 You: Open Word
🤖 Opening Microsoft Word. Done! What's next?
👤 You: Create a business letter
🤖 I'll help you create a business letter. Done! Anything else?
👤 You: Save it
🤖 Saving file. Done! Need anything else?
👤 You: End call
🤖 Thank you for calling! Goodbye!
```

### Example 2: Research Task

```
👤 You: Open Chrome
🤖 Opening Chrome. Done!
👤 You: Search for machine learning tutorials
🤖 I'll search for that on Google...
👤 You: Open Python official website
🤖 Opening python.org. Done! What next?
👤 You: Goodbye
🤖 Thank you for calling!
```

### Example 3: Quick Information

```
👤 You: What time is it?
🤖 It's 3:45 PM. What would you like me to do?
👤 You: Tell me today's date
🤖 Today is Friday, January 31, 2025. Anything else?
👤 You: End call
🤖 Session ended!
```

---

## 📊 Call Features

### Session Management

- **Call Start** - Press Enter to initialize session
- **Active Listening** - 5-second voice capture per turn
- **Auto-Retry** - Attempts up to 3 times if no clear input
- **Context Memory** - AI remembers all steps in current call
- **Session Logging** - All interactions recorded to `voice_logs/`

### Error Recovery

| Issue | Behavior |
|-------|----------|
| Poor audio input | Auto-retries up to 3 times |
| API timeout | Retries with exponential backoff |
| Misunderstood command | Asks for clarification |
| Network error | Falls back to text input |
| Language switch | Detects and remembers language |

### Call Analytics

At end of call, you see:

```
📊 Call Duration: 12 minutes
📋 Total Steps: 7
✅ Tasks Accomplished:
   1. Opened Word
   2. Created document
   3. Saved file
   4. Opened Chrome
   5. Searched for information
   6. Took screenshot
   7. Closed windows
```

---

## ⚙️ Configuration

### Audio Settings

Edit voice_call.py:

```python
duration = 5              # Listening time per turn (seconds)
samplerate = 16000       # Audio quality (Hz)
energy_threshold = 400   # Microphone sensitivity
```

### AI Settings

```python
max_tokens = 200         # Response length limit
temperature = 0.7        # Creativity level (0.0-1.0)
model = "gpt-4o-mini"    # Can change to other models
```

### Database

- Location: `voice_call_history.db`
- Stores: Call history, user preferences, statistics
- Access: Via SessionDB class in code

---

## 📁 File Structure

```
python/
├── voice_call.py              # Main application
├── VOICE_CALL_GUIDE.txt       # User guide
├── VOICE_ASSISTANT_README.md  # This file
├── CALL.bat                   # Quick start batch
│
├── voice_logs/                # Auto-created
│   ├── voice_call_20250131_143022.log
│   ├── voice_call_20250131_144515.log
│   └── ...
│
└── voice_call_history.db      # Auto-created
    └── Contains: call_history, preferences, call_logs tables
```

---

## 🔧 Troubleshooting

### "No audio device found"

```bash
# Make sure sounddevice is installed
pip install sounddevice pyaudio

# Test microphone
python -c "import sounddevice as sd; print(sd.query_devices())"
```

### "API key not found"

```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "sk-..."

# Windows CMD
set OPENAI_API_KEY=sk-...

# Linux/Mac
export OPENAI_API_KEY="sk-..."
```

### "Speech recognition failed"

- Check internet connection (Google Speech API required)
- Speak clearly and at normal pace
- Reduce background noise
- Increase microphone volume

### "AI not responding"

- Verify API key is valid
- Check API usage and quota
- Test connection: `ping api.openai.com`
- Check logs in `voice_logs/`

---

## 📚 Advanced Usage

### Viewing Call History

```python
import sqlite3

conn = sqlite3.connect("voice_call_history.db")
cursor = conn.cursor()

# View all calls
cursor.execute("SELECT * FROM call_history")
for row in cursor.fetchall():
    print(row)

conn.close()
```

### Accessing Logs

```bash
# View latest log
type voice_logs\voice_call_20250131_143022.log

# Follow logs in real-time (Windows)
Get-Content voice_logs\*.log -Tail 10 -Wait
```

### Performance Optimization

```python
# Faster startup (skip documentation check)
python voice_call.py --skip-checks

# Use faster model
model = "gpt-3.5-turbo"  # Instead of gpt-4o-mini

# Disable logging
logging.disable(logging.CRITICAL)
```

---

## 🔐 Security & Privacy

### Data Storage

- ✅ All data stored locally in `voice_call_history.db`
- ✅ No cloud storage of conversation transcripts
- ✅ Logs stored in local `voice_logs/` directory
- ✅ Delete anytime: `rm voice_call_history.db`

### API Security

- ✅ API keys never logged to files
- ✅ HTTPS-only communication with OpenAI/DeepSeek
- ✅ No personal data sent with requests
- ✅ Request/response logging sanitized

### Recommendations

1. **Protect API Keys** - Never commit `.env` files
2. **Monitor Usage** - Check API dashboard regularly
3. **Review Logs** - Periodically check `voice_logs/`
4. **Cleanup** - Delete old database entries if needed

---

## 🎓 Examples & Patterns

### Pattern 1: Sequential Steps

```
"Open Word, then create a new document, then type a letter"
# AI will break this into steps and guide you through each
```

### Pattern 2: Conditional Actions

```
"Search for Python tutorials, then open the first link"
# AI understands the dependency
```

### Pattern 3: Context Continuation

```
👤: "Open Chrome"
🤖: Done! What next?
👤: "Search for something"  # AI remembers Chrome is open
🤖: Searching...
```

### Pattern 4: Clarification

```
👤: "Open document"         # Ambiguous
🤖: Do you want Word, PowerPoint, or Notepad?
👤: "Word"
🤖: Opening Word...
```

---

## 🚨 Limitations & Considerations

### Current Limitations

- ❌ Cannot modify document content directly (yet)
- ❌ Limited to voice input/output (no text chat mode integrated)
- ❌ Requires continuous internet
- ❌ Speech recognition accuracy varies by accent/language
- ❌ Windows-specific for automation features

### Planned Improvements

- [ ] Text chat mode
- [ ] Direct document editing
- [ ] Advanced scheduling
- [ ] Email integration
- [ ] Calendar integration
- [ ] Cross-platform support

---

## 📞 Support & Feedback

### Getting Help

1. Check logs in `voice_logs/`
2. Review `VOICE_CALL_GUIDE.txt` for examples
3. Test with text input (audio fallback)
4. Verify API key and network

### Reporting Issues

- Enable debug logging: `logging.basicConfig(level=logging.DEBUG)`
- Capture logs from session
- Note exact commands and errors
- Share anonymized logs (remove API keys)

---

## 📈 Performance Stats

### Typical Performance

- **Initialization**: 2-3 seconds
- **Voice capture**: 5 seconds per turn
- **Speech recognition**: 1-2 seconds
- **AI response**: 1-3 seconds
- **Total per turn**: ~10-15 seconds

### Call Duration Recommendations

- **Short calls**: 5-10 minutes (quick tasks)
- **Medium calls**: 10-30 minutes (multi-step work)
- **Long calls**: 30+ minutes (project work)

---

## 🎁 Bonus Features

### Call Quality Metrics

```python
# View conversation quality
from voice_call import db
preferences = db.get_preference("quality_metrics")
```

### Language Statistics

```
Current session: English (en-US)
Last session: English (en-US)
Preferred language: English (en-US)
Multi-language calls: 0
```

### Productivity Dashboard

- Total calls this month
- Average call duration
- Total tasks completed
- Most common commands

---

## 🌟 Best Practices

### For Best Results

1. **Speak naturally** - Don't use robotic speech
2. **Use context** - Reference previous steps
3. **Be specific** - Provide clear instructions
4. **Confirm actions** - Ask AI to repeat if unclear
5. **Break complex tasks** - One instruction at a time

### For Better Recognition

1. **Reduce noise** - Work in quiet environment
2. **Proper pace** - Speak at normal conversational speed
3. **Clear pronunciation** - Pronounce words clearly
4. **Test first** - Start with simple commands
5. **Microphone position** - Keep microphone at proper distance

---

## 📝 Version History

### v2.0 (Current)

- ✨ Professional-grade voice assistant
- 🗄️ Database persistence
- 📊 Call analytics
- 🔄 Error recovery
- 📱 Multi-language support
- 🧠 Enhanced memory
- ⚙️ Advanced automation

### v1.0 (Previous)

- Basic voice call functionality
- Simple task execution
- Conversation support
- Text-to-speech

---

## 📄 License & Attribution

**AutoGen Voice Assistant** - Part of the [Microsoft AutoGen](https://microsoft.github.io/autogen/) project

Built with:

- OpenAI API / DeepSeek API
- Python 3.8+
- Open-source libraries (see requirements)

---

## 🎉 Getting Started Now

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key
set OPENAI_API_KEY=your_key_here

# 3. Start the assistant
python voice_call.py

# 4. Press Enter when ready
# 5. Enjoy your AI assistant!
```

---

**Thank you for using Voice Assistant v2.0!**

For more information, see `VOICE_CALL_GUIDE.txt`
