@echo off
REM Simple launcher for Advanced Chat - No PowerShell issues!

echo ========================================
echo Starting Waqas AI Advanced Chat...
echo ========================================
echo.

cd /d "%~dp0"

REM Use the virtual environment Python directly
"C:\Users\OTS\Downloads\autogen-main\.venv\Scripts\python.exe" waqas_ai_chat_advanced.py

pause
