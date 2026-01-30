@echo off
REM Install Dependencies for Waqas Niazi AI Ultimate
title Installing Dependencies - Waqas Niazi AI Ultimate

echo ========================================
echo Waqas Niazi AI Ultimate v5.0.0
echo Dependency Installation
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.10 or higher from:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Found Python:
python --version
echo.

echo ========================================
echo Installing Required Packages...
echo ========================================
echo.

echo [1/4] Installing AutoGen AgentChat...
pip install autogen-agentchat --quiet
if errorlevel 1 (
    echo ERROR: Failed to install autogen-agentchat
    pause
    exit /b 1
)
echo       ✓ autogen-agentchat installed

echo [2/4] Installing AutoGen Extensions...
pip install autogen-ext --quiet
if errorlevel 1 (
    echo ERROR: Failed to install autogen-ext
    pause
    exit /b 1
)
echo       ✓ autogen-ext installed

echo [3/4] Installing Tiktoken...
pip install tiktoken --quiet
if errorlevel 1 (
    echo ERROR: Failed to install tiktoken
    pause
    exit /b 1
)
echo       ✓ tiktoken installed

echo [4/4] Installing OpenAI Client...
pip install openai --quiet
if errorlevel 1 (
    echo ERROR: Failed to install openai
    pause
    exit /b 1
)
echo       ✓ openai installed

echo.
echo ========================================
echo ALL DEPENDENCIES INSTALLED!
echo ========================================
echo.
echo Next Steps:
echo 1. Get your DeepSeek API key from:
echo    https://platform.deepseek.com/api_keys
echo.
echo 2. Set your API key:
echo    setx DEEPSEEK_API_KEY "sk-your-key-here"
echo.
echo 3. Run the application:
echo    WaqasAI_Ultimate.bat
echo.
pause
