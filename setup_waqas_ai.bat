@echo off
REM Waqas Niazi AI Ultimate v4.0.0 - Setup Script
REM Run this to set up your environment

echo ====================================================================
echo       Waqas Niazi AI Ultimate v4.0.0 - Setup
echo ====================================================================
echo.

echo [1/3] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python 3.10 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo Python OK!
echo.

echo [2/3] Installing required packages...
echo This may take a few minutes...
pip install autogen-agentchat autogen-ext
if errorlevel 1 (
    echo ERROR: Failed to install packages!
    echo Try running: pip install --upgrade pip
    pause
    exit /b 1
)
echo Packages installed successfully!
echo.

echo [3/3] Setting up API key...
echo.
echo You need an OpenAI API key to use this application.
echo Get one at: https://platform.openai.com/api-keys
echo.
set /p APIKEY="Enter your OpenAI API key (or press Enter to skip): "

if not "%APIKEY%"=="" (
    setx OPENAI_API_KEY "%APIKEY%"
    echo API key saved to environment variables!
) else (
    echo Skipped API key setup.
    echo You can set it later with:
    echo   set OPENAI_API_KEY=sk-your-key-here
)
echo.

echo ====================================================================
echo                    Setup Complete!
echo ====================================================================
echo.
echo Next steps:
echo   1. Set OPENAI_API_KEY if you haven't: set OPENAI_API_KEY=sk-your-key
echo   2. Run the application: python waqas_ai_ultimate.py
echo   3. Read the quick start: QUICKSTART_WAQAS_AI.md
echo.
echo For help, see: WAQAS_AI_ULTIMATE_README.md
echo ====================================================================
echo.
pause
