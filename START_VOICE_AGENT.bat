@echo off
REM Waqas Voice Agent - Auto Startup Script
REM This will run the voice agent in the background

echo ========================================
echo Waqas Voice Agent - Starting...
echo ========================================

REM Change to the script directory
cd /d "%~dp0"

REM Run the voice agent in a new window (minimized)
start "Waqas Voice Agent" /MIN python waqas_voice_agent.py

echo Voice agent started in background!
echo.
echo To stop: Close the "Waqas Voice Agent" window from Task Manager
echo.

timeout /t 3
exit
