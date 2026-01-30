"""
AutoGen Environment Check
Tests that AutoGen is properly installed
"""
import sys

print("=" * 60)
print("AutoGen Environment Check")
print("=" * 60)

print(f"\nPython Version: {sys.version}")

try:
    import autogen_core
    print(f"✓ autogen-core installed: {autogen_core.__version__}")
except ImportError as e:
    print(f"✗ autogen-core NOT installed: {e}")

try:
    import autogen_agentchat
    print(f"✓ autogen-agentchat installed")
except ImportError as e:
    print(f"✗ autogen-agentchat NOT installed: {e}")

try:
    import autogen_ext
    print(f"✓ autogen-ext installed")
except ImportError as e:
    print(f"✗ autogen-ext NOT installed: {e}")

try:
    from autogen_agentchat.agents import AssistantAgent
    from autogen_core import AgentRuntime
    print(f"✓ Core imports successful")
except ImportError as e:
    print(f"✗ Core imports failed: {e}")

print("\n" + "=" * 60)
print("Environment check complete!")
print("=" * 60)

print("\n📚 Available sample programs:")
print("   - hello_world.py (requires OpenAI API key)")
print("   - python/samples/* (various examples)")
print("\n💡 To run AutoGen Studio (web UI):")
print("   autogenstudio ui --port 8080")
