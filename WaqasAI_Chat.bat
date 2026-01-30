@echo off
title Waqas Niazi AI - Chat First
color 0B

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                                                                           ║
echo ║              🤖 WAQAS NIAZI AI - CHAT MODE                                ║
echo ║                                                                           ║
echo ║              ChatGPT/DeepSeek/Grok Style - Just Chat!                    ║
echo ║                                                                           ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.
echo 🚀 Starting AI Chat...
echo.
echo 💡 TIP: Type '/menu' anytime to access advanced features!
echo.

cd /d "%~dp0"

REM Activate virtual environment if it exists
if exist ".venv\Scripts\activate.bat" (
    echo 🔄 Activating environment...
    call .venv\Scripts\activate.bat
)

REM Run the chat-first version
echo ✅ Launching Waqas Niazi AI...
echo.
python waqas_ai_chat_simple.py

pause
