@echo off
echo ============================================================
echo   CREATING DESKTOP SHORTCUT - VOICE ASSISTANT
echo ============================================================
echo.

REM Get the desktop path
set DESKTOP=%USERPROFILE%\Desktop

REM Create VBScript to make shortcut
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "%DESKTOP%\AI Voice Assistant.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%~dp0VOICE.bat" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%~dp0" >> CreateShortcut.vbs
echo oLink.Description = "AI Voice Assistant - Quick Commands" >> CreateShortcut.vbs
echo oLink.IconLocation = "C:\Windows\System32\shell32.dll,13" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs

REM Run the VBScript
cscript CreateShortcut.vbs

REM Clean up
del CreateShortcut.vbs

echo.
echo ============================================================
echo   SUCCESS! Desktop shortcut created!
echo ============================================================
echo.
echo Check your Desktop for:
echo   "AI Voice Assistant" icon
echo.
echo Double-click it to start!
echo ============================================================
echo.

REM Create Call Mode shortcut too
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut2.vbs
echo sLinkFile = "%DESKTOP%\AI Voice Call.lnk" >> CreateShortcut2.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut2.vbs
echo oLink.TargetPath = "%~dp0CALL.bat" >> CreateShortcut2.vbs
echo oLink.WorkingDirectory = "%~dp0" >> CreateShortcut2.vbs
echo oLink.Description = "AI Voice Call - Continuous Conversation" >> CreateShortcut2.vbs
echo oLink.IconLocation = "C:\Windows\System32\shell32.dll,25" >> CreateShortcut2.vbs
echo oLink.Save >> CreateShortcut2.vbs

cscript CreateShortcut2.vbs
del CreateShortcut2.vbs

echo   "AI Voice Call" icon also created!
echo.
echo ============================================================
echo   TWO SHORTCUTS CREATED ON DESKTOP:
echo ============================================================
echo   1. AI Voice Assistant  - Quick voice commands
echo   2. AI Voice Call       - Continuous conversation
echo ============================================================
echo.
pause
