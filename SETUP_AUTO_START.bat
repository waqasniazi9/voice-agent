@echo off
REM Auto-Startup Configuration for AI Assistant

echo ========================================
echo   AI ASSISTANT AUTO-STARTUP SETUP
echo ========================================
echo.

set SCRIPT_PATH=%~dp0voice_simple.py
set PYTHON_PATH=C:\Users\OTS\Downloads\autogen-main\.venv\Scripts\python.exe
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup

echo Creating startup shortcut...
echo.

REM Create VBS script to run Python without console window
echo Set oWS = WScript.CreateObject("WScript.Shell") > "%TEMP%\CreateShortcut.vbs"
echo sLinkFile = "%STARTUP_FOLDER%\Waqas_AI_Assistant.lnk" >> "%TEMP%\CreateShortcut.vbs"
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> "%TEMP%\CreateShortcut.vbs"
echo oLink.TargetPath = "%PYTHON_PATH%" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.Arguments = """%SCRIPT_PATH%""" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.WorkingDirectory = "%~dp0" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.Description = "Waqas AI Assistant - Voice Control" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.Save >> "%TEMP%\CreateShortcut.vbs"

cscript //nologo "%TEMP%\CreateShortcut.vbs"
del "%TEMP%\CreateShortcut.vbs"

echo.
echo ========================================
echo   SUCCESS!
echo ========================================
echo.
echo AI Assistant will now start automatically when you login!
echo.
echo Location: %STARTUP_FOLDER%
echo.
echo To disable: Delete "Waqas_AI_Assistant.lnk" from Startup folder
echo.
pause
