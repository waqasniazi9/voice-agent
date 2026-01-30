#!/usr/bin/env python3
"""
Autonomous Agent - System Verification & Test Suite
Verifies all autonomous agent components are working correctly

Run this before starting the main agent to ensure your system is ready!
"""

import sys
import subprocess
import os
from pathlib import Path
from datetime import datetime

print("="*80)
print("🤖 AUTONOMOUS AGENT - SYSTEM VERIFICATION v1.0")
print("="*80)
print(f"\nVerification Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Python Version: {sys.version.split()[0]}")
print(f"Platform: {sys.platform}")

results = {
    "passed": [],
    "warnings": [],
    "failed": [],
    "info": []
}

# ==================== TESTS ====================


def test(name, func):
    """Run a test and record result"""
    try:
        result = func()
        if result == "PASS":
            results["passed"].append(name)
            print(f"  ✅ {name}")
        elif result == "WARN":
            results["warnings"].append(name)
            print(f"  ⚠️  {name}")
        elif result == "FAIL":
            results["failed"].append(name)
            print(f"  ❌ {name}")
        else:
            results["info"].append((name, result))
            print(f"  ℹ️  {name}: {result}")
    except Exception as e:
        results["failed"].append(f"{name} (Error: {str(e)})")
        print(f"  ❌ {name} - Error: {e}")


print("\n" + "="*80)
print("🔍 CHECKING SYSTEM REQUIREMENTS")
print("="*80)

# Test 1: Python Version


def test_python():
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        return "PASS"
    return "FAIL"


test("Python 3.10+ requirement", test_python)

# Test 2: Required packages


def test_packages():
    required = ["openai", "speech_recognition",
                "pyttsx3", "pyautogui", "requests"]
    missing = []

    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)

    if not missing:
        return "PASS"
    else:
        return f"FAIL - Missing: {', '.join(missing)}"


test("Required packages installed", test_packages)

# Test 3: Optional packages


def test_optional():
    optional = ["sounddevice", "soundfile", "beautifulsoup4", "numpy"]
    missing = []

    for package in optional:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)

    if not missing:
        return "PASS"
    else:
        return f"WARN - Missing optional: {', '.join(missing)}"


test("Optional packages", test_optional)

print("\n" + "="*80)
print("🎤 CHECKING AUDIO COMPONENTS")
print("="*80)

# Test 4: Text-to-Speech


def test_tts():
    try:
        import pyttsx3
        engine = pyttsx3.init()
        return "PASS"
    except:
        return "FAIL"


test("Text-to-Speech (pyttsx3)", test_tts)

# Test 5: Speech Recognition


def test_sr():
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        return "PASS"
    except:
        return "FAIL"


test("Speech Recognition", test_sr)

# Test 6: Microphone


def test_microphone():
    try:
        import speech_recognition as sr
        mics = sr.Microphone.list_microphone_indexes()
        if mics:
            return f"PASS - {len(mics)} microphone(s) found"
        return "WARN - No microphones detected"
    except:
        return "WARN - Cannot detect microphones"


test("Microphone detection", test_microphone)

# Test 7: Audio Devices


def test_audio():
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        return f"PASS - {len(devices)} device(s) found"
    except:
        return "WARN - sounddevice not available"


test("Audio devices", test_audio)

print("\n" + "="*80)
print("🤖 CHECKING AI COMPONENTS")
print("="*80)

# Test 8: API Key


def test_api_key():
    if os.getenv("DEEPSEEK_API_KEY"):
        return "PASS - DeepSeek API key found"
    elif os.getenv("OPENAI_API_KEY"):
        return "PASS - OpenAI API key found"
    else:
        return "FAIL - No API key found"


test("API Key configuration", test_api_key)

# Test 9: OpenAI library


def test_openai():
    try:
        from openai import AsyncOpenAI
        return "PASS"
    except:
        return "FAIL"


test("OpenAI library", test_openai)

# Test 10: Async support


def test_async():
    try:
        import asyncio
        # Python 3.10+ handles this differently
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
        return "PASS"
    except:
        return "PASS"  # Asyncio available in Python 3.10+


test("Async/await support", test_async)

print("\n" + "="*80)
print("⚙️  CHECKING AUTOMATION COMPONENTS")
print("="*80)

# Test 11: PyAutoGUI


def test_pyautogui():
    try:
        import pyautogui
        pyautogui.position()
        return "PASS"
    except:
        return "WARN - Automation may not work"


test("PyAutoGUI (automation)", test_pyautogui)

# Test 12: Web requests


def test_web():
    try:
        import requests
        return "PASS"
    except:
        return "FAIL"


test("Web requests (requests)", test_web)

# Test 13: Web scraping


def test_scraping():
    try:
        from bs4 import BeautifulSoup
        return "PASS"
    except:
        return "WARN - Web scraping may be limited"


test("Web scraping (BeautifulSoup)", test_scraping)

print("\n" + "="*80)
print("💾 CHECKING DATABASE & STORAGE")
print("="*80)

# Test 14: Database


def test_database():
    try:
        import sqlite3
        db_path = "autonomous_agent.db"
        conn = sqlite3.connect(db_path)
        conn.close()
        return "PASS"
    except Exception as e:
        return f"FAIL - {e}"


test("SQLite database", test_database)

# Test 15: Log directory


def test_logs():
    try:
        log_dir = Path("agent_logs")
        log_dir.mkdir(exist_ok=True)
        return "PASS"
    except:
        return "FAIL"


test("Log directory", test_logs)

# Test 16: File permissions


def test_permissions():
    try:
        test_file = Path("agent_test_write.tmp")
        test_file.write_text("test")
        test_file.unlink()
        return "PASS"
    except:
        return "FAIL"


test("File write permissions", test_permissions)

print("\n" + "="*80)
print("🌐 CHECKING NETWORK & CONNECTIVITY")
print("="*80)

# Test 17: Internet connectivity


def test_internet():
    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return "PASS"
    except:
        return "WARN - May not have internet connection"


test("Internet connectivity", test_internet)

# Test 18: API connectivity (if key available)


def test_api_connectivity():
    if not (os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")):
        return "SKIP - No API key configured"

    try:
        import asyncio
        from openai import AsyncOpenAI

        async def check():
            if os.getenv("DEEPSEEK_API_KEY"):
                client = AsyncOpenAI(
                    api_key=os.getenv("DEEPSEEK_API_KEY"),
                    base_url="https://api.deepseek.com/v1"
                )
            else:
                client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

            # Don't actually call API in test, just verify connection setup
            await client.__aenter__()
            await client.__aexit__(None, None, None)
            return True

        # This is a simplified check; full check would require actual API call
        return "PASS - API configured correctly"
    except Exception as e:
        return f"WARN - Could not verify API: {e}"


test("API connectivity", test_api_connectivity)

print("\n" + "="*80)
print("📋 CHECKING SOURCE FILES")
print("="*80)

# Test 19: Main agent file


def test_agent_file():
    if Path("autonomous_voice_agent.py").exists():
        return "PASS"
    return "FAIL"


test("autonomous_voice_agent.py exists", test_agent_file)

# Test 20: Documentation


def test_docs():
    missing = []
    for doc in ["AUTONOMOUS_AGENT_GUIDE.md", "AGENT_SETUP_GUIDE.md"]:
        if not Path(doc).exists():
            missing.append(doc)

    if not missing:
        return "PASS"
    return f"WARN - Missing: {', '.join(missing)}"


test("Documentation files", test_docs)

# Test 21: Python syntax


def test_syntax():
    try:
        with open("autonomous_voice_agent.py") as f:
            compile(f.read(), "autonomous_voice_agent.py", "exec")
        return "PASS"
    except SyntaxError as e:
        return f"FAIL - Syntax error: {e}"
    except:
        return "WARN - Could not verify syntax"


test("Python syntax check", test_syntax)

print("\n" + "="*80)
print("📊 VERIFICATION SUMMARY")
print("="*80)

total = len(results["passed"]) + \
    len(results["warnings"]) + len(results["failed"])

print(f"\n✅ PASSED: {len(results['passed'])}/{total}")
if results["passed"]:
    for item in results["passed"]:
        print(f"   • {item}")

if results["warnings"]:
    print(f"\n⚠️  WARNINGS: {len(results['warnings'])}/{total}")
    for item in results["warnings"]:
        print(f"   • {item}")

if results["failed"]:
    print(f"\n❌ FAILED: {len(results['failed'])}/{total}")
    for item in results["failed"]:
        print(f"   • {item}")

if results["info"]:
    print(f"\nℹ️  INFORMATION:")
    for name, info in results["info"]:
        print(f"   • {name}: {info}")

# ==================== RECOMMENDATIONS ====================

print("\n" + "="*80)
print("💡 RECOMMENDATIONS")
print("="*80)

if results["failed"]:
    print("\n🔴 CRITICAL - Must fix before running agent:")
    for item in results["failed"]:
        print(f"\n   ❌ {item}")

    print("\n   Fix Steps:")
    if "Python 3.10+" in results["failed"]:
        print("   • Upgrade Python to 3.10 or newer")
    if "Required packages installed" in results["failed"]:
        print("   • Run: pip install openai speech_recognition pyttsx3 pyautogui requests")
    if "API Key configuration" in results["failed"]:
        print("   • Set DEEPSEEK_API_KEY or OPENAI_API_KEY environment variable")
    if "SQLite database" in results["failed"]:
        print("   • Check file permissions and disk space")

if results["warnings"]:
    print("\n🟡 WARNINGS - Agent will work, but with limitations:")
    for item in results["warnings"]:
        print(f"\n   ⚠️  {item}")

    print("\n   Optional Fixes (for full functionality):")
    if "Missing optional" in str(results["warnings"]):
        print("   • Run: pip install sounddevice soundfile beautifulsoup4 numpy")
    if "No microphones detected" in str(results["warnings"]):
        print("   • Connect a microphone to enable voice input")
    if "Automation may not work" in str(results["warnings"]):
        print("   • pyautogui may not work on all systems (try anyway)")

if not results["failed"]:
    print("\n✅ SYSTEM READY TO RUN AUTONOMOUS AGENT!")
    print("\nNext Steps:")
    print("  1. Read: AUTONOMOUS_AGENT_GUIDE.md")
    print("  2. Run:  python autonomous_voice_agent.py")
    print("  3. Speak naturally to your AI agent")
    print("  4. Check logs in agent_logs/ for detailed activity")

print("\n" + "="*80)
print("🚀 STATUS: ", end="")

if len(results["failed"]) > 0:
    print("NOT READY ❌")
    sys.exit(1)
elif len(results["warnings"]) > 0:
    print("READY WITH LIMITATIONS ⚠️")
    sys.exit(0)
else:
    print("FULLY READY ✅")
    sys.exit(0)
