' Waqas Niazi AI Ultimate - Silent Launcher
' Launches without showing the command window
' Double-click this file to run the application

Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' Get the directory where this script is located
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)

' Change to script directory and run
WshShell.CurrentDirectory = scriptDir
WshShell.Run "cmd /c WaqasAI_Ultimate.bat", 1, False

Set WshShell = Nothing
Set fso = Nothing
