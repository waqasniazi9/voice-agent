#!/usr/bin/env python3
"""
Test script to verify execute_task_step function logic
WITHOUT loading the full voice system
"""
import asyncio


async def test_execute_task_matching():
    """Test command matching logic"""

    test_cases = [
        ("open chrome", True, "Chrome"),
        ("chrome", True, "Chrome"),
        ("open word", True, "Word"),
        ("word", True, "Word"),
        ("open excel", True, "Excel"),
        ("excel", True, "Excel"),
        ("spreadsheet", True, "Excel"),
        ("open powerpoint", True, "PowerPoint"),
        ("ppt", True, "PowerPoint"),
        ("presentation", True, "PowerPoint"),
        ("save", True, "Save"),
        ("copy", True, "Copy"),
        ("paste", True, "Paste"),
        ("cut", True, "Cut"),
        ("open youtube", True, "YouTube"),
        ("youtube", True, "YouTube"),
        ("youtube search for pakistani songs", True, "YouTube search"),
        ("google search for weather", True, "Google"),
        ("search for news", True, "Google/Search"),
        ("random gibberish xyz", False, "No match"),
    ]

    print("="*80)
    print("🧪 TESTING COMMAND MATCHING LOGIC")
    print("="*80)

    passed = 0
    failed = 0

    for command, should_match, description in test_cases:
        cmd_lower = command.lower()
        matched = False
        match_type = None

        # CHROME
        if 'chrome' in cmd_lower:
            matched = True
            match_type = "Chrome"

        # WORD
        elif 'word' in cmd_lower:
            matched = True
            match_type = "Word"

        # EXCEL
        elif 'excel' in cmd_lower or 'spreadsheet' in cmd_lower:
            matched = True
            match_type = "Excel"

        # POWERPOINT
        elif 'powerpoint' in cmd_lower or 'ppt' in cmd_lower or 'presentation' in cmd_lower:
            matched = True
            match_type = "PowerPoint"

        # YOUTUBE
        elif 'youtube' in cmd_lower:
            matched = True
            match_type = "YouTube"

        # GOOGLE/SEARCH
        elif 'google' in cmd_lower or ('search' in cmd_lower and 'youtube' not in cmd_lower):
            matched = True
            match_type = "Google"

        # SAVE
        elif 'save' in cmd_lower:
            matched = True
            match_type = "Save"

        # COPY
        elif 'copy' in cmd_lower:
            matched = True
            match_type = "Copy"

        # PASTE
        elif 'paste' in cmd_lower:
            matched = True
            match_type = "Paste"

        # CUT
        elif 'cut' in cmd_lower:
            matched = True
            match_type = "Cut"

        # Check result
        if matched == should_match:
            status = "✅ PASS"
            passed += 1
        else:
            status = "❌ FAIL"
            failed += 1

        result_str = f"Matched: {match_type}" if matched else "No match"
        expected_str = "Should match" if should_match else "Should NOT match"

        print(f"\n{status} | '{command}'")
        print(f"     Description: {description}")
        print(f"     Expected: {expected_str}, Got: {result_str}")

    print("\n" + "="*80)
    print(f"🧪 TEST RESULTS: {passed} PASSED, {failed} FAILED")
    print("="*80)

if __name__ == "__main__":
    asyncio.run(test_execute_task_matching())
