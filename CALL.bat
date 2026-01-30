@echo off
echo ========================================
echo    VOICE CALL SYSTEM - AI Agent
echo ========================================
echo.
echo Starting voice call connection...
echo.

cd /d "%~dp0"
"%~dp0..\.venv\Scripts\python.exe" voice_call.py

pause
