@echo off
REM Create Desktop Shortcut for Waqas Niazi AI Chat

echo ========================================
echo Creating Desktop Shortcut...
echo ========================================

REM Get the current directory
set SCRIPT_DIR=%~dp0

REM Create VBScript to make shortcut
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = oWS.SpecialFolders("Desktop") ^& "\Waqas Niazi AI Chat.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%SCRIPT_DIR%WaqasAI_SimpleChat.bat" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%SCRIPT_DIR%" >> CreateShortcut.vbs
echo oLink.Description = "Waqas Niazi AI - Simple Chat Interface (ChatGPT Style)" >> CreateShortcut.vbs
echo oLink.IconLocation = "%SCRIPT_DIR%waqas_ai_icon.ico" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs

REM Execute the VBScript
cscript //nologo CreateShortcut.vbs

REM Clean up
del CreateShortcut.vbs

echo.
echo ========================================
echo SUCCESS!
echo ========================================
echo Desktop shortcut created successfully!
echo.
echo You can now launch Waqas Niazi AI Chat
echo from your Desktop!
echo.
echo Simple ChatGPT/DeepSeek/Grok style interface
echo - Just start chatting, no menus!
echo.
pause
