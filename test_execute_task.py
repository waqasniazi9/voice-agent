#!/usr/bin/env python3
"""
Test script to verify execute_task_step function works correctly
"""
from voice_call import execute_task_step
import asyncio
import sys
import os

# Add the python directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the function and dependencies


async def test_commands():
    """Test various commands"""
    test_cases = [
        "open chrome",
        "chrome",
        "open word",
        "word",
        "open excel",
        "excel",
        "open powerpoint",
        "ppt",
        "presentation",
        "save",
        "copy",
        "paste",
        "cut",
        "open youtube",
        "youtube search for pakistani songs",
        "google search for weather",
        "search for news",
    ]

    print("="*70)
    print("🧪 TESTING execute_task_step FUNCTION")
    print("="*70)

    for command in test_cases:
        print(f"\n📝 Testing: '{command}'")
        try:
            success, result = await execute_task_step(command)
            if success:
                print(f"   ✅ SUCCESS: {result}")
            else:
                print(f"   ❌ NO MATCH")
        except Exception as e:
            print(f"   ⚠️  ERROR: {e}")

    print("\n" + "="*70)
    print("🧪 TEST COMPLETE")
    print("="*70)

if __name__ == "__main__":
    asyncio.run(test_commands())
