@echo off
title Create Waqas AI Desktop Shortcut
color 0B

echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║                                                   ║
echo ║     Creating Desktop Shortcut...                 ║
echo ║                                                   ║
echo ╚═══════════════════════════════════════════════════╝
echo.

cd /d "%~dp0"

REM Create PowerShell script to make shortcut
powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut([Environment]::GetFolderPath('Desktop') + '\Waqas AI Advanced.lnk'); $Shortcut.TargetPath = '%~dp0WaqasAI_Advanced.bat'; $Shortcut.WorkingDirectory = '%~dp0'; $Shortcut.Description = 'Waqas Niazi AI - Advanced Chat with Streaming'; $Shortcut.Save()"

echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║                                                   ║
echo ║     ✅ SHORTCUT CREATED!                          ║
echo ║                                                   ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo 🎉 Desktop shortcut "Waqas AI Advanced" created!
echo.
echo 📍 Look on your desktop for:
echo    → Waqas AI Advanced.lnk
echo.
echo ✨ Features: Streaming responses, colors, token tracking!
echo 💡 Double-click it to start chatting!
echo.
echo.
pause
