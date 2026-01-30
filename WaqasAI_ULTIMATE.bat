@echo off
title Waqas Niazi AI ULTIMATE - Grok-Level Assistant
color 0B

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                                                                           ║
echo ║              🤖 WAQAS NIAZI AI ULTIMATE v3.0.0                            ║
echo ║                                                                           ║
echo ║              GROK-LEVEL PROFESSIONAL RESEARCH ASSISTANT                  ║
echo ║              10,000+ Word Research Papers • 100% Free                    ║
echo ║                                                                           ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.
echo 🚀 Starting ULTIMATE AI...
echo.

cd /d "%~dp0"

REM Activate virtual environment if it exists
if exist ".venv\Scripts\activate.bat" (
    echo 🔄 Activating environment...
    call .venv\Scripts\activate.bat
)

REM Run the ultimate AI
echo ✅ Launching Waqas Niazi AI ULTIMATE...
echo.
python waqas_ai_ultimate.py

pause
