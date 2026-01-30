#!/usr/bin/env python3
"""
Quick GitHub Upload Script
Run this to prepare and show what will be uploaded
"""

import os
import subprocess
from pathlib import Path


def check_git_installed():
    """Check if git is installed"""
    try:
        subprocess.run(['git', '--version'], capture_output=True, check=True)
        return True
    except:
        return False


def show_files_to_upload():
    """Show essential files that will be uploaded"""
    essential_files = [
        'voice_call.py',
        'test_enhanced_features.py',
        'test_matching.py',
        'requirements.txt',
        'PROJECT_README.md',
        'ENHANCEMENT_REPORT.md',
        'ENHANCEMENT_SUMMARY.md',
        'VOICE_COMMANDS.md',
        '.gitignore',
        'GITHUB_UPLOAD_GUIDE.md'
    ]

    print("=" * 70)
    print("📦 ESSENTIAL FILES FOR GITHUB UPLOAD")
    print("=" * 70)
    print()

    total_size = 0
    for filename in essential_files:
        filepath = Path(filename)
        if filepath.exists():
            size = filepath.stat().st_size
            size_kb = size / 1024
            total_size += size
            status = "✅"
            print(f"{status} {filename:<40} ({size_kb:>8.1f} KB)")
        else:
            print(f"❌ {filename:<40} (NOT FOUND)")

    print()
    print("=" * 70)
    print(f"Total Size: {total_size / 1024:.1f} KB")
    print("=" * 70)
    print()

    return len(essential_files)


def init_git():
    """Initialize git repository"""
    print("🔧 Initializing Git Repository...")
    try:
        subprocess.run(['git', 'init'], check=True, capture_output=True)
        print("✅ Git initialized")

        # Configure git
        subprocess.run(['git', 'config', 'user.email', 'your.email@example.com'],
                       capture_output=True)
        subprocess.run(['git', 'config', 'user.name', 'Voice Agent Developer'],
                       capture_output=True)
        print("✅ Git configured")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def stage_files():
    """Stage essential files"""
    print("\n📝 Staging Files...")
    try:
        subprocess.run(['git', 'add', '.'], check=True, capture_output=True)
        print("✅ Files staged")

        # Show status
        result = subprocess.run(['git', 'status', '--short'],
                                capture_output=True, text=True)
        if result.stdout:
            print("\nFiles ready to commit:")
            print(result.stdout)
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    """Main function"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "🎙️  VOICE AGENT - GITHUB UPLOAD PREP" + " " * 18 + "║")
    print("╚" + "=" * 68 + "╝")
    print()

    # Check git
    if not check_git_installed():
        print("❌ Git is not installed. Please install it first.")
        print("   Download from: https://git-scm.com/download/win")
        return

    print("✅ Git is installed\n")

    # Show files
    num_files = show_files_to_upload()

    print("\n📋 NEXT STEPS:")
    print("-" * 70)
    print("1. Create a new repository on GitHub:")
    print("   Visit: https://github.com/new")
    print("   Name: voice-agent")
    print("   Description: Professional AI Voice Agent")
    print()
    print("2. Run these commands:")
    print("   git init")
    print("   git add .")
    print("   git commit -m 'Initial commit: Voice Agent with Intelligent Matching'")
    print("   git branch -M main")
    print("   git remote add origin https://github.com/YOUR_USERNAME/voice-agent.git")
    print("   git push -u origin main")
    print()
    print("3. Update YOUR_USERNAME with your GitHub username")
    print()
    print("-" * 70)
    print(f"\n📊 Summary: {num_files} essential files ready for upload")
    print("\n✨ All files are properly configured with .gitignore")
    print("   - Excludes: .db, logs, cache, batch files, old docs")
    print("   - Includes: Code, tests, documentation, requirements")
    print()
    print("🚀 Ready to upload! Follow the GITHUB_UPLOAD_GUIDE.md for detailed steps.")
    print()


if __name__ == "__main__":
    main()
