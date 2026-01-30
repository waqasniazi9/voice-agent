"""
Simple Hello World example for AutoGen
Run with: python hello_world.py
"""
import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main() -> None:
    # Initialize the model client
    # NOTE: Set your OPENAI_API_KEY environment variable first
    # On Windows: $env:OPENAI_API_KEY="sk-your-key-here"
    model_client = OpenAIChatCompletionClient(model="gpt-4o")

    # Create an assistant agent
    agent = AssistantAgent("assistant", model_client=model_client)

    # Run a simple task
    print("Running Hello World task...")
    result = await agent.run(task="Say 'Hello World!' and explain what AutoGen is in one sentence.")
    print("\n" + "="*50)
    print("RESULT:")
    print("="*50)
    print(result)

    # Clean up
    await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
