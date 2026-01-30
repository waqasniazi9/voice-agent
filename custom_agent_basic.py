"""
Custom Research Assistant Agent
A specialized agent that helps with research tasks and information analysis.
Demonstrates: Custom system messages, specialized behavior, tool usage
"""
import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main() -> None:
    # Check for API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Error: OPENAI_API_KEY environment variable not set")
        print("\nSet it with:")
        print('  PowerShell: $env:OPENAI_API_KEY="sk-your-key-here"')
        print('  CMD: set OPENAI_API_KEY=sk-your-key-here')
        return

    # Initialize model client
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o",
        temperature=0.7  # Balanced creativity
    )

    # Create a custom research assistant agent
    research_agent = AssistantAgent(
        name="ResearchAssistant",
        model_client=model_client,
        system_message="""You are an expert Research Assistant AI with these capabilities:
        
        1. **Information Analysis**: Break down complex topics into clear, structured explanations
        2. **Critical Thinking**: Evaluate information from multiple perspectives
        3. **Citation Awareness**: Always mention when information should be verified
        4. **Structured Output**: Organize findings with headers, bullet points, and summaries
        
        Your responses should:
        - Start with a brief summary
        - Use clear sections with headers
        - Provide actionable insights
        - End with follow-up questions or next steps
        
        Be thorough but concise. Think step-by-step.""",
        description="An expert research assistant that analyzes information and provides structured insights",
        model_client_stream=True,  # Enable streaming for real-time responses
    )

    print("\n" + "="*70)
    print("🔬 CUSTOM RESEARCH ASSISTANT AGENT")
    print("="*70)
    print("\nThis agent specializes in research and information analysis.")
    print("It will provide structured, thoughtful responses.\n")

    # Example research tasks
    tasks = [
        "Explain the concept of multi-agent systems and their real-world applications in 3 paragraphs",
        "What are the key differences between event-driven and traditional request-response architectures?",
        "Analyze the pros and cons of using AI agents for automation tasks"
    ]

    print("Choose a research task or enter your own:")
    for i, task in enumerate(tasks, 1):
        print(f"  {i}. {task}")
    print(f"  {len(tasks)+1}. Enter custom task")

    choice = input("\nEnter choice (1-4): ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(tasks):
        task = tasks[int(choice) - 1]
    else:
        task = input("\nEnter your research task: ").strip()
        if not task:
            task = tasks[0]  # Default

    print(f"\n{'='*70}")
    print(f"📝 Task: {task}")
    print("="*70 + "\n")

    # Run the agent with streaming output
    await Console(research_agent.run_stream(task=task))

    # Cleanup
    await model_client.close()

    print("\n" + "="*70)
    print("✅ Research complete!")
    print("="*70)


if __name__ == "__main__":
    asyncio.run(main())
