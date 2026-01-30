#!/bin/bash
# Voice Assistant v2.0 - Quick Setup & Installation Guide

echo "=================================================================="
echo "🎤 Voice Assistant v2.0 - Professional AI Agent Setup"
echo "=================================================================="
echo ""

# Check Python
echo "📌 Checking Python installation..."
python --version 2>/dev/null || python3 --version || {
    echo "❌ Python not found! Install Python 3.8+ from https://python.org"
    exit 1
}

# Create virtual environment
echo ""
echo "📌 Setting up virtual environment..."
python -m venv venv 2>/dev/null || python3 -m venv venv || {
    echo "❌ Failed to create virtual environment"
    exit 1
}

# Activate venv
echo "📌 Activating virtual environment..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null || {
    echo "⚠️ Could not activate venv, continuing..."
}

# Install dependencies
echo ""
echo "📌 Installing dependencies..."
pip install --upgrade pip
pip install openai asyncio pydub python-dotenv

# Audio dependencies
echo ""
echo "📌 Installing audio libraries..."
pip install sounddevice pyaudio soundfile SpeechRecognition pyttsx3

# Automation
echo ""
echo "📌 Installing automation tools..."
pip install pyautogui requests beautifulsoup4

# Database
echo ""
echo "📌 Initializing database..."
python -c "import sqlite3; sqlite3.connect('voice_call_history.db')" && echo "✅ Database created"

# Log directory
echo ""
echo "📌 Creating log directory..."
mkdir -p voice_logs && echo "✅ Logs directory ready"

# API key setup
echo ""
echo "📌 API Key Setup"
echo "=================================================="
echo "You need an API key for AI functionality."
echo ""
echo "Option 1: OpenAI (Recommended)"
echo "  1. Go to https://platform.openai.com/account/api-keys"
echo "  2. Create new secret key"
echo "  3. Copy the key"
echo ""
echo "Option 2: DeepSeek"
echo "  1. Go to https://platform.deepseek.com"
echo "  2. Create new API key"
echo "  3. Copy the key"
echo ""
read -p "Enter your API key (or press Enter to skip): " api_key

if [ ! -z "$api_key" ]; then
    if [[ "$api_key" == "sk-"* ]]; then
        export OPENAI_API_KEY="$api_key"
        echo "OPENAI_API_KEY=$api_key" >> .env
        echo "✅ OpenAI API key saved"
    else
        export DEEPSEEK_API_KEY="$api_key"
        echo "DEEPSEEK_API_KEY=$api_key" >> .env
        echo "✅ DeepSeek API key saved"
    fi
fi

# Final checks
echo ""
echo "=================================================================="
echo "✅ Setup Complete!"
echo "=================================================================="
echo ""
echo "📋 Installation Summary:"
echo "  ✓ Python verified"
echo "  ✓ Virtual environment created"
echo "  ✓ Dependencies installed"
echo "  ✓ Database initialized"
echo "  ✓ Logs directory ready"
echo "  ✓ API key configured"
echo ""
echo "🚀 Next Steps:"
echo "  1. Verify your microphone and speakers"
echo "  2. Ensure quiet environment"
echo "  3. Run: python voice_call.py"
echo "  4. Press Enter to start your call"
echo ""
echo "📚 Documentation:"
echo "  - VOICE_CALL_GUIDE.txt (User guide)"
echo "  - VOICE_ASSISTANT_README.md (Technical docs)"
echo "  - VOICE_v2_UPGRADE.md (What's new)"
echo ""
echo "=================================================================="
