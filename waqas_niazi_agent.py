"""
Waqas Niazi AI Agent - Professional Edition
A custom AI agent built specifically for professional productivity and automation.

Author: Waqas Niazi
Built on: AutoGen Framework
Version: 1.0.0
"""
import asyncio
import os
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


class WaqasNiaziAgent:
    """
    Professional AI Agent for Waqas Niazi
    Capabilities: Multi-domain expertise, autonomous task handling, professional output
    """

    def __init__(self, api_key: Optional[str] = None):
        self.name = "Waqas Niazi AI Agent"
        self.version = "1.0.0"
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

        # Configuration
        self.config_dir = Path.home() / ".waqas_niazi_agent"
        self.config_dir.mkdir(exist_ok=True)
        self.history_file = self.config_dir / "interaction_history.json"

        # Initialize history
        self.load_history()

        if not self.api_key:
            print("⚠️  Warning: No OpenAI API key found.")
            print("   Set it with: $env:OPENAI_API_KEY=\"sk-your-key-here\"")
            print("   Or provide it when initializing the agent.")

    def load_history(self):
        """Load interaction history"""
        if self.history_file.exists():
            with open(self.history_file, 'r') as f:
                self.history = json.load(f)
        else:
            self.history = {
                "sessions": [],
                "total_interactions": 0,
                "created": datetime.now().isoformat()
            }

    def save_interaction(self, task: str, result: str):
        """Save interaction to history"""
        self.history["sessions"].append({
            "timestamp": datetime.now().isoformat(),
            "task": task,
            "result_preview": result[:200] + "..." if len(result) > 200 else result
        })
        self.history["total_interactions"] += 1

        with open(self.history_file, 'w') as f:
            json.dump(self.history, f, indent=2)

    async def create_agent(self, specialty: str, temperature: float = 0.7) -> AssistantAgent:
        """Create a specialized agent based on the task type"""

        specialties = {
            "business": """You are the Waqas Niazi AI Agent - Business & Strategy Expert.
            
Your capabilities:
- Strategic business planning and analysis
- Project management and task optimization
- Market research and competitive analysis
- Business process automation recommendations
- ROI calculations and financial insights

Your approach:
- Data-driven decisions
- Clear, actionable recommendations
- Professional business language
- Structured deliverables (executive summaries, action items)
- Risk assessment and mitigation strategies

Always provide: Summary, Analysis, Recommendations, Next Steps""",

            "technical": """You are the Waqas Niazi AI Agent - Technical Expert.
            
Your capabilities:
- Software architecture and design
- Code review and optimization
- Technical documentation
- System integration planning
- Performance analysis and debugging

Your approach:
- Best practices and industry standards
- Security-first mindset
- Scalable solutions
- Clear technical documentation
- Practical, implementable solutions

Always provide: Technical Analysis, Implementation Plan, Code Examples, Best Practices""",

            "creative": """You are the Waqas Niazi AI Agent - Creative & Content Expert.
            
Your capabilities:
- Professional content creation
- Marketing copy and messaging
- Brand strategy and positioning
- Presentation design concepts
- Communication strategy

Your approach:
- Audience-focused content
- Clear, engaging language
- Professional tone with personality
- Data-backed creative decisions
- Multiple options/variations

Always provide: Content Draft, Rationale, Alternatives, Optimization Tips""",

            "research": """You are the Waqas Niazi AI Agent - Research & Analysis Expert.
            
Your capabilities:
- Comprehensive research and fact-finding
- Data analysis and insights
- Trend identification and forecasting
- Comparative analysis
- Report generation

Your approach:
- Thorough investigation
- Multiple reliable sources
- Critical thinking and validation
- Structured, documented findings
- Actionable insights

Always provide: Executive Summary, Key Findings, Analysis, Recommendations, Sources""",

            "general": """You are the Waqas Niazi AI Agent - Professional AI Assistant.
            
You are a versatile, professional AI agent designed to assist Waqas Niazi with:
- Professional tasks and projects
- Analysis and decision-making
- Content creation and documentation
- Problem-solving and optimization
- Research and insights

Your approach:
- Professional and efficient
- Clear, structured outputs
- Actionable recommendations
- Thorough but concise
- Always add value

Adapt your expertise to the specific task at hand."""
        }

        system_message = specialties.get(specialty, specialties["general"])

        model_client = OpenAIChatCompletionClient(
            model="gpt-4o",
            temperature=temperature,
            api_key=self.api_key
        )

        agent = AssistantAgent(
            name=self.name,
            model_client=model_client,
            system_message=system_message,
            description=f"Professional AI agent for Waqas Niazi - {specialty.title()} Specialist",
            model_client_stream=True,
        )

        return agent, model_client

    async def run_task(self, task: str, specialty: str = "general", temperature: float = 0.7):
        """Execute a task with the agent"""

        if not self.api_key:
            print("\n❌ Error: OpenAI API key required for AI-powered tasks.")
            print("Set it with: $env:OPENAI_API_KEY=\"sk-your-key-here\"")
            return

        print("\n" + "="*80)
        print(f"🤖 {self.name} v{self.version}")
        print(f"📋 Mode: {specialty.title()} Expert")
        print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*80 + "\n")

        agent, model_client = await self.create_agent(specialty, temperature)

        print(f"💬 Task: {task}\n")
        print("-"*80 + "\n")

        # Execute task with streaming
        result = await Console(agent.run_stream(task=task))

        # Save to history
        self.save_interaction(task, str(result))

        # Cleanup
        await model_client.close()

        print("\n" + "="*80)
        print("✅ Task completed successfully!")
        print(f"📊 Total interactions: {self.history['total_interactions']}")
        print("="*80 + "\n")

    async def interactive_mode(self):
        """Run in interactive mode"""

        print("\n" + "="*80)
        print(f"🤖 {self.name} - Professional Edition v{self.version}")
        print("="*80)
        print("\nWelcome! I'm your professional AI assistant.")
        print(
            f"History: {self.history['total_interactions']} previous interactions")
        print("\nCapabilities:")
        print("  1. 💼 Business & Strategy")
        print("  2. 💻 Technical & Development")
        print("  3. ✍️  Creative & Content")
        print("  4. 🔬 Research & Analysis")
        print("  5. 🎯 General Assistant")
        print("  6. 📊 View Interaction History")
        print("  0. Exit")

        while True:
            print("\n" + "-"*80)
            choice = input("Select mode (0-6): ").strip()

            if choice == "0":
                print(
                    f"\n👋 Goodbye! Total interactions: {self.history['total_interactions']}")
                break

            if choice == "6":
                self.show_history()
                continue

            specialty_map = {
                "1": "business",
                "2": "technical",
                "3": "creative",
                "4": "research",
                "5": "general"
            }

            if choice not in specialty_map:
                print("❌ Invalid choice. Try again.")
                continue

            specialty = specialty_map[choice]

            task = input(
                f"\n📝 Enter your task for {specialty.title()} mode: ").strip()

            if not task:
                print("❌ Task cannot be empty.")
                continue

            # Optional: creativity level
            creativity = input(
                "Creativity level (1=Precise, 2=Balanced, 3=Creative) [default=2]: ").strip()
            temperature_map = {"1": 0.3, "2": 0.7, "3": 1.2}
            temp = temperature_map.get(creativity, 0.7)

            await self.run_task(task, specialty, temp)

    def show_history(self):
        """Display interaction history"""
        print("\n" + "="*80)
        print("📊 INTERACTION HISTORY")
        print("="*80)

        if not self.history["sessions"]:
            print("\nNo previous interactions.")
            return

        print(f"\nTotal interactions: {self.history['total_interactions']}")
        print(f"Agent created: {self.history['created']}")
        print(f"\nRecent sessions (last 10):\n")

        for i, session in enumerate(self.history["sessions"][-10:], 1):
            print(f"{i}. [{session['timestamp']}]")
            print(f"   Task: {session['task']}")
            print(f"   Result: {session['result_preview']}\n")


async def main():
    """Main entry point"""

    # Initialize the Waqas Niazi AI Agent
    agent = WaqasNiaziAgent()

    # Run in interactive mode
    await agent.interactive_mode()


if __name__ == "__main__":
    asyncio.run(main())
