"""
Quick Launcher for Custom Agents
Run this to easily select and launch any custom agent
"""
import subprocess
import sys
import os


def check_openai_key():
    """Check if OpenAI API key is set"""
    return os.getenv("OPENAI_API_KEY") is not None


def main():
    print("\n" + "="*70)
    print("🚀 CUSTOM AGENT LAUNCHER")
    print("="*70)

    has_key = check_openai_key()

    agents = [
        {
            "name": "Task Manager (Local)",
            "file": "custom_agent_local.py",
            "needs_key": False,
            "description": "Offline task management agent - NO API KEY NEEDED",
            "icon": "📋"
        },
        {
            "name": "Research Assistant",
            "file": "custom_agent_basic.py",
            "needs_key": True,
            "description": "AI-powered research and analysis expert",
            "icon": "🔍"
        },
        {
            "name": "Code Review Team",
            "file": "custom_agent_multi.py",
            "needs_key": True,
            "description": "Multi-agent collaboration for code review",
            "icon": "👥"
        },
        {
            "name": "Environment Check",
            "file": "check_install.py",
            "needs_key": False,
            "description": "Check AutoGen installation status",
            "icon": "✅"
        },
    ]

    print("\nAvailable Agents:\n")

    for i, agent in enumerate(agents, 1):
        status = ""
        if agent["needs_key"]:
            status = "✓" if has_key else "✗ (needs OpenAI key)"
        else:
            status = "✓ (no key needed)"

        print(f"{i}. {agent['icon']} {agent['name']}")
        print(f"   {agent['description']}")
        print(f"   Status: {status}\n")

    print("0. Exit")

    if not has_key:
        print("\n⚠️  Note: OpenAI API key not detected.")
        print("   Set it with: $env:OPENAI_API_KEY=\"sk-your-key-here\"")
        print("   Or try agent #1 (no key required!)\n")

    choice = input("\nSelect agent to launch (0-4): ").strip()

    if choice == "0":
        print("\n👋 Goodbye!")
        return

    if not choice.isdigit() or not (1 <= int(choice) <= len(agents)):
        print("❌ Invalid choice.")
        return

    agent = agents[int(choice) - 1]

    if agent["needs_key"] and not has_key:
        print(f"\n❌ Error: {agent['name']} requires OpenAI API key")
        print("\nSet it with:")
        print('  $env:OPENAI_API_KEY="sk-your-key-here"')
        print("\nOr run agent #1 (Task Manager) - no key needed!")
        return

    print(f"\n🚀 Launching {agent['name']}...")
    print("="*70 + "\n")

    try:
        subprocess.run([sys.executable, agent["file"]], check=True)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running agent: {e}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Agent stopped by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
