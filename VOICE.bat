@echo off
REM BILINGUAL VOICE ASSISTANT - Easy Launcher

echo ========================================
echo   WAQAS VOICE ASSISTANT
echo   Bilingual: English + Urdu
echo ========================================
echo.
echo Starting... Please wait...
echo.

cd /d "%~dp0"

"C:\Users\OTS\Downloads\autogen-main\.venv\Scripts\python.exe" voice_simple.py

pause
