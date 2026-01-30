"""
Quick script to replace execute_task_step with working version
"""

NEW_FUNCTION = '''
async def execute_task_step(command):
    """Execute a task step with advanced capabilities - supports 50+ applications"""
    # Translate Urdu commands to English patterns
    processed_command = translate_urdu_command(command)
    cmd_lower = processed_command.lower()
    original_cmd = command.lower()

    print(f"\\n🔍 [DEBUG] Original: '{original_cmd}'")
    print(f"🔍 [DEBUG] Processed: '{cmd_lower}'")

    try:
        # QUICK MATCH - Check the most common commands first with very simple patterns
        
        # CHROME
        if 'chrome' in cmd_lower:
            print("✅ MATCH: Chrome")
            speak("Opening Google Chrome")
            try:
                subprocess.Popen('chrome', shell=True)
                await asyncio.sleep(2)
                print("✓ Chrome opened")
                return True, "Opened Chrome"
            except:
                subprocess.Popen('start chrome', shell=True)
                await asyncio.sleep(2)
                return True, "Opened Chrome"

        # WORD
        if 'word' in cmd_lower:
            print("✅ MATCH: Word")
            speak("Opening Microsoft Word")
            try:
                subprocess.Popen('winword', shell=True)
                await asyncio.sleep(3)
                print("✓ Word opened")
                return True, "Opened Word"
            except Exception as e:
                print(f"Error: {e}")
                return False, None

        # EXCEL
        if 'excel' in cmd_lower:
            print("✅ MATCH: Excel")
            speak("Opening Microsoft Excel")
            try:
                subprocess.Popen('excel', shell=True)
                await asyncio.sleep(3)
                print("✓ Excel opened")
                return True, "Opened Excel"
            except Exception as e:
                print(f"Error: {e}")
                return False, None

        # POWERPOINT
        if 'powerpoint' in cmd_lower or 'ppt' in cmd_lower:
            print("✅ MATCH: PowerPoint")
            speak("Opening Microsoft PowerPoint")
            try:
                subprocess.Popen('powerpnt', shell=True)
                await asyncio.sleep(3)
                print("✓ PowerPoint opened")
                return True, "Opened PowerPoint"
            except Exception as e:
                print(f"Error: {e}")
                return False, None

        # YOUTUBE
        if 'youtube' in cmd_lower:
            print("✅ MATCH: YouTube")
            speak("Opening YouTube")
            import webbrowser
            webbrowser.open("https://www.youtube.com")
            return True, "Opened YouTube"

        # GOOGLE SEARCH
        if 'search' in cmd_lower and 'google' in cmd_lower:
            print("✅ MATCH: Google Search")
            speak("Searching Google")
            import webbrowser
            search_term = cmd_lower.split('search')[-1].strip() if 'search' in cmd_lower else ""
            if search_term:
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
            else:
                webbrowser.open("https://www.google.com")
            return True, "Google search"

        # NOTEPAD
        if 'notepad' in cmd_lower:
            print("✅ MATCH: Notepad")
            speak("Opening Notepad")
            subprocess.Popen('notepad', shell=True)
            await asyncio.sleep(1)
            return True, "Opened Notepad"

        # CALCULATOR
        if 'calculator' in cmd_lower or 'calc' in cmd_lower:
            print("✅ MATCH: Calculator")
            speak("Opening Calculator")
            subprocess.Popen('calc', shell=True)
            await asyncio.sleep(1)
            return True, "Opened Calculator"

        # PAINT
        if 'paint' in cmd_lower:
            print("✅ MATCH: Paint")
            speak("Opening Paint")
            subprocess.Popen('mspaint', shell=True)
            await asyncio.sleep(1)
            return True, "Opened Paint"

        # FIREFOX
        if 'firefox' in cmd_lower:
            print("✅ MATCH: Firefox")
            speak("Opening Firefox")
            subprocess.Popen('firefox', shell=True)
            await asyncio.sleep(2)
            return True, "Opened Firefox"

        # EDGE
        if 'edge' in cmd_lower:
            print("✅ MATCH: Edge")
            speak("Opening Microsoft Edge")
            subprocess.Popen('msedge', shell=True)
            await asyncio.sleep(2)
            return True, "Opened Edge"

        # OUTLOOK
        if 'outlook' in cmd_lower or 'email' in cmd_lower:
            print("✅ MATCH: Outlook")
            speak("Opening Outlook")
            subprocess.Popen('outlook', shell=True)
            await asyncio.sleep(2)
            return True, "Opened Outlook"

        # FILE OPERATIONS - SAVE
        if 'save' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Save")
                speak("Saving file")
                pyautogui.hotkey('ctrl', 's')
                await asyncio.sleep(1)
                return True, "File saved"

        # CLOSE
        if 'close' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Close")
                speak("Closing window")
                pyautogui.hotkey('alt', 'f4')
                await asyncio.sleep(0.5)
                return True, "Window closed"

        # MINIMIZE
        if 'minimize' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Minimize")
                speak("Minimizing window")
                pyautogui.hotkey('win', 'down')
                await asyncio.sleep(0.5)
                return True, "Window minimized"

        # MAXIMIZE
        if 'maximize' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Maximize")
                speak("Maximizing window")
                pyautogui.hotkey('win', 'up')
                await asyncio.sleep(0.5)
                return True, "Window maximized"

        # VOLUME UP
        if 'volume up' in cmd_lower or 'louder' in cmd_lower:
            print("✅ MATCH: Volume Up")
            speak("Increasing volume")
            for _ in range(3):
                subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]175)'],
                               capture_output=True)
            return True, "Volume increased"

        # VOLUME DOWN
        if 'volume down' in cmd_lower or 'quieter' in cmd_lower:
            print("✅ MATCH: Volume Down")
            speak("Decreasing volume")
            for _ in range(3):
                subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]174)'],
                               capture_output=True)
            return True, "Volume decreased"

        # MUTE
        if 'mute' in cmd_lower:
            print("✅ MATCH: Mute")
            speak("Muting audio")
            subprocess.run(['powershell', '-Command', '(New-Object -ComObject WScript.Shell).SendKeys([char]173)'],
                           capture_output=True)
            return True, "Audio muted"

        # SCREENSHOT
        if 'screenshot' in cmd_lower or 'capture' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Screenshot")
                speak("Taking screenshot")
                pyautogui.hotkey('win', 'shift', 's')
                await asyncio.sleep(1)
                return True, "Screenshot taken"

        # LOCK
        if 'lock' in cmd_lower:
            print("✅ MATCH: Lock")
            speak("Locking computer")
            subprocess.run(['powershell', '-Command', 'rundll32.exe user32.dll,LockWorkStation'],
                           capture_output=True)
            return True, "Screen locked"

        # COPY
        if 'copy' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Copy")
                speak("Copying")
                pyautogui.hotkey('ctrl', 'c')
                await asyncio.sleep(0.5)
                return True, "Content copied"

        # PASTE
        if 'paste' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Paste")
                speak("Pasting")
                pyautogui.hotkey('ctrl', 'v')
                await asyncio.sleep(0.5)
                return True, "Content pasted"

        # CUT
        if 'cut' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Cut")
                speak("Cutting")
                pyautogui.hotkey('ctrl', 'x')
                await asyncio.sleep(0.5)
                return True, "Content cut"

        # UNDO
        if 'undo' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Undo")
                speak("Undoing")
                pyautogui.hotkey('ctrl', 'z')
                await asyncio.sleep(0.5)
                return True, "Action undone"

        # REDO
        if 'redo' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Redo")
                speak("Redoing")
                pyautogui.hotkey('ctrl', 'y')
                await asyncio.sleep(0.5)
                return True, "Action redone"

        # PRINT
        if 'print' in cmd_lower:
            if automation_available:
                print("✅ MATCH: Print")
                speak("Opening print dialog")
                pyautogui.hotkey('ctrl', 'p')
                await asyncio.sleep(1)
                return True, "Print dialog opened"

        print("❌ NO MATCH FOUND for: " + cmd_lower)
        logger.info(f"No direct action matched for: {cmd_lower}")

    except Exception as e:
        logger.error(f"Error executing task: {e}")
        print(f"❌ EXCEPTION: {e}")

    return False, None
'''

print(NEW_FUNCTION)
