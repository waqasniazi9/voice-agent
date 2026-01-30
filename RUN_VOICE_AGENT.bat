@echo off
REM Simple launcher for Voice Agent - No PowerShell issues!

echo ========================================
echo Starting Waqas Voice Agent...
echo ========================================
echo.

cd /d "%~dp0"

REM Use the virtual environment Python directly
"C:\Users\OTS\Downloads\autogen-main\.venv\Scripts\python.exe" waqas_voice_agent.py

pause
