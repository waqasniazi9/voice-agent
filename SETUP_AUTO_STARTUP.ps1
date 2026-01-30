# PowerShell Script to Setup Auto-Startup for Waqas Voice Agent
# This adds the voice agent to Windows Startup folder

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Waqas Voice Agent - Auto-Startup Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Get current directory
$currentDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$batchFile = Join-Path $currentDir "START_VOICE_AGENT.bat"

# Get Startup folder path
$startupFolder = [Environment]::GetFolderPath("Startup")

# Create shortcut in Startup folder
$WshShell = New-Object -ComObject WScript.Shell
$shortcutPath = Join-Path $startupFolder "Waqas Voice Agent.lnk"
$shortcut = $WshShell.CreateShortcut($shortcutPath)
$shortcut.TargetPath = $batchFile
$shortcut.WorkingDirectory = $currentDir
$shortcut.Description = "Waqas Voice-Activated AI Agent"
$shortcut.WindowStyle = 7  # Minimized
$shortcut.Save()

Write-Host "[OK] Auto-startup configured!" -ForegroundColor Green
Write-Host ""
Write-Host "Shortcut created at:" -ForegroundColor Yellow
Write-Host "  $shortcutPath" -ForegroundColor White
Write-Host ""
Write-Host "The voice agent will now start automatically when you log in!" -ForegroundColor Green
Write-Host ""
Write-Host "To disable auto-startup:" -ForegroundColor Yellow
Write-Host "  1. Press Win+R" -ForegroundColor White
Write-Host "  2. Type: shell:startup" -ForegroundColor White
Write-Host "  3. Delete 'Waqas Voice Agent.lnk'" -ForegroundColor White
Write-Host ""

# Ask if user wants to start now
$response = Read-Host "Start voice agent now? (Y/N)"
if ($response -eq "Y" -or $response -eq "y") {
    Write-Host ""
    Write-Host "Starting voice agent..." -ForegroundColor Green
    Start-Process -FilePath $batchFile
    Write-Host ""
    Write-Host "Voice agent is now running in the background!" -ForegroundColor Green
    Write-Host "Say 'Hey Waqas' or 'Waqas' to activate it." -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
pause
