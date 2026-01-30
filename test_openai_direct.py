"""Test DeepSeek with direct OpenAI client"""
import os
from openai import AsyncOpenAI


async def test():
    client = AsyncOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1"
    )

    print("🔧 Testing DeepSeek with OpenAI client...")

    response = await client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello in one sentence"}
        ]
    )

    print(f"✅ Response: {response.choices[0].message.content}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(test())
