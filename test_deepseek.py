"""Quick test for DeepSeek connection"""
import asyncio
from waqas_ai_chat_simple import WaqasNiaziSimpleChat


async def test():
    chat = WaqasNiaziSimpleChat()
    print(f"🔧 Testing DeepSeek connection...")
    print(f"   Model: {chat.model}")
    print(f"   Base URL: {chat.base_url}")
    print(f"   API Key: {'*' * 10}{chat.api_key[-4:]}")
    print()
    print("📝 Sending test message...")
    response = await chat.get_ai_response("Say hello in one sentence")
    print(f"\n✅ Response received:")
    print(f"   {response}")
    print("\n🎉 DeepSeek is working!")

if __name__ == "__main__":
    asyncio.run(test())
