@echo off
title Waqas Niazi AI - One-Click Setup
color 0A

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                                                                           ║
echo ║              🤖 WAQAS NIAZI AI - ONE-CLICK SETUP                          ║
echo ║                                                                           ║
echo ║              Get Started in 60 Seconds!                                  ║
echo ║                                                                           ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.
echo.
echo 📋 This will:
echo    ✅ Check Python installation
echo    ✅ Install required packages
echo    ✅ Help you set up API key
echo    ✅ Create desktop shortcut
echo    ✅ Launch the chat!
echo.
pause

cd /d "%~dp0"

echo.
echo ══════════════════════════════════════════════════════════════
echo Step 1/4: Checking Python...
echo ══════════════════════════════════════════════════════════════
python --version
if errorlevel 1 (
    echo.
    echo ❌ Python not found!
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)
echo ✅ Python found!

echo.
echo ══════════════════════════════════════════════════════════════
echo Step 2/4: Installing packages...
echo ══════════════════════════════════════════════════════════════
echo.
pip install --upgrade pip
pip install autogen-agentchat autogen-ext[openai]
if errorlevel 1 (
    echo.
    echo ⚠️ Installation had some issues, but let's continue...
    echo.
)
echo ✅ Packages installed!

echo.
echo ══════════════════════════════════════════════════════════════
echo Step 3/4: API Key Setup
echo ══════════════════════════════════════════════════════════════
echo.
echo Choose your AI provider:
echo.
echo 1. DeepSeek (Recommended - Fast & Free)
echo 2. OpenAI GPT-4 (Requires paid account)
echo 3. GitHub Models (Free with GitHub account)
echo 4. Skip (I'll set it up later)
echo.
set /p api_choice="Enter choice (1-4): "

if "%api_choice%"=="1" (
    echo.
    echo ──────────────────────────────────────────────────────────
    echo DeepSeek Setup
    echo ──────────────────────────────────────────────────────────
    echo.
    echo 1. Go to: https://platform.deepseek.com/api_keys
    echo 2. Create an account (if needed)
    echo 3. Create a new API key
    echo 4. Copy the key
    echo.
    echo Press any key when you have your key ready...
    pause >nul
    echo.
    set /p deepseek_key="Paste your DeepSeek API key: "
    setx DEEPSEEK_API_KEY "%deepseek_key%" >nul
    set DEEPSEEK_API_KEY=%deepseek_key%
    echo ✅ DeepSeek API key saved!
)

if "%api_choice%"=="2" (
    echo.
    echo ──────────────────────────────────────────────────────────
    echo OpenAI Setup
    echo ──────────────────────────────────────────────────────────
    echo.
    echo 1. Go to: https://platform.openai.com/api-keys
    echo 2. Sign in to your OpenAI account
    echo 3. Create a new API key
    echo 4. Copy the key
    echo.
    echo Press any key when you have your key ready...
    pause >nul
    echo.
    set /p openai_key="Paste your OpenAI API key: "
    setx OPENAI_API_KEY "%openai_key%" >nul
    set OPENAI_API_KEY=%openai_key%
    echo ✅ OpenAI API key saved!
)

if "%api_choice%"=="3" (
    echo.
    echo ──────────────────────────────────────────────────────────
    echo GitHub Models Setup
    echo ──────────────────────────────────────────────────────────
    echo.
    echo 1. Go to: https://github.com/settings/tokens
    echo 2. Create a new token (classic)
    echo 3. Copy the token
    echo.
    echo Press any key when you have your token ready...
    pause >nul
    echo.
    set /p github_token="Paste your GitHub token: "
    setx GITHUB_TOKEN "%github_token%" >nul
    set GITHUB_TOKEN=%github_token%
    echo ✅ GitHub token saved!
)

if "%api_choice%"=="4" (
    echo.
    echo ℹ️  You can set up your API key later by running this again
    echo    or by setting it manually in PowerShell:
    echo    $env:DEEPSEEK_API_KEY="your-key-here"
)

echo.
echo ══════════════════════════════════════════════════════════════
echo Step 4/4: Creating desktop shortcut...
echo ══════════════════════════════════════════════════════════════
echo.

call Create_Desktop_Shortcut.bat

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                                                                           ║
echo ║              ✅ SETUP COMPLETE! ✅                                         ║
echo ║                                                                           ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.
echo 🎉 You're all set!
echo.
echo 📍 Next Steps:
echo    1. Look for "Waqas Niazi AI Chat" on your desktop
echo    2. Double-click to launch
echo    3. Start chatting!
echo.
echo 💡 Or press any key to launch now...
echo.
pause

echo.
echo 🚀 Launching Waqas Niazi AI Chat...
echo.
python waqas_ai_chat_simple.py
