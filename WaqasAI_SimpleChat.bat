@echo off
title Waqas Niazi AI - Advanced Chat
color 0B

echo.
echo ╔═══════════════════════════════════════════════════════════════════════╗
echo ║                                                                       ║
echo ║              🤖 WAQAS NIAZI AI - ADVANCED CHAT                        ║
echo ║                                                                       ║
echo ║              ✨ Streaming Responses • Rich Colors • Stats             ║
echo ║              Just Start Chatting - Enhanced Experience!              ║
echo ║                                                                       ║
echo ╚═══════════════════════════════════════════════════════════════════════╝
echo.

cd /d "%~dp0"

REM Activate virtual environment if it exists
if exist ".venv\Scripts\activate.bat" (
    echo 🔄 Activating environment...
    call .venv\Scripts\activate.bat
)

REM Run the advanced chat
echo ✅ Launching Advanced Chat...
echo.
python waqas_ai_chat_advanced.py

pause
