#!/usr/bin/env python3
"""
Autonomous AI Voice Agent - Text-Based Demo
For testing when voice/audio is unavailable
"""

import asyncio
import json
from openai import AsyncOpenAI
import os

print("="*80)
print("🤖 AUTONOMOUS AI VOICE AGENT - Text Mode Demo")
print("="*80)

# Initialize AI
if os.getenv("DEEPSEEK_API_KEY"):
    client = AsyncOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1"
    )
    model = "deepseek-chat"
    print("\n✓ Using DeepSeek AI")
elif os.getenv("OPENAI_API_KEY"):
    client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    model = "gpt-4o-mini"
    print("\n✓ Using OpenAI")
else:
    print("\n❌ ERROR: No API key found!")
    print("Set DEEPSEEK_API_KEY or OPENAI_API_KEY environment variable")
    exit(1)


async def chat_with_agent():
    """Simple chat with autonomous agent"""
    print("\n" + "="*80)
    print("🤖 Autonomous Agent Chat")
    print("="*80)
    print("\nI'm your autonomous AI agent!")
    print("Type your requests below. Say 'exit' to quit.\n")

    conversation_history = []
    interaction_count = 0

    while True:
        user_input = input("👤 You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
            print("\n🤖 Agent: Thank you! Goodbye!")
            break

        interaction_count += 1

        # Build message for agent
        system_prompt = """You are an autonomous AI agent with these characteristics:
- Goal-oriented: You work toward clear objectives
- Intelligent: You provide thoughtful, strategic responses
- Proactive: You anticipate needs and suggest improvements
- Learning: You remember context and adapt your approach

Respond naturally and helpfully to the user's requests."""

        conversation_history.append({"role": "user", "content": user_input})

        try:
            response = await client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    *conversation_history
                ],
                temperature=0.7,
                max_tokens=300
            )

            agent_response = response.choices[0].message.content
            conversation_history.append(
                {"role": "assistant", "content": agent_response})

            print(f"\n🤖 Agent: {agent_response}\n")

            # Show proactive suggestions every 3 interactions
            if interaction_count % 3 == 0:
                try:
                    suggestion_prompt = f"Based on the conversation so far, suggest one helpful thing the user might want next. Be brief (1 sentence)."

                    suggestion_response = await client.chat.completions.create(
                        model=model,
                        messages=[
                            {"role": "system", "content": "You are a helpful AI assistant. Suggest one next action."},
                            {"role": "user", "content": f"User asked: {user_input}\nAgent response: {agent_response}\n\n{suggestion_prompt}"}
                        ],
                        temperature=0.6,
                        max_tokens=100
                    )

                    suggestion = suggestion_response.choices[0].message.content
                    print(f"💡 Agent suggests: {suggestion}\n")
                except:
                    pass

        except Exception as e:
            print(f"❌ Error: {e}")
            print("Please check your API key and internet connection.\n")


async def main():
    try:
        await chat_with_agent()
    except KeyboardInterrupt:
        print("\n\n📞 Chat ended")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n✅ Autonomous Agent Demo closed")

if __name__ == "__main__":
    asyncio.run(main())
