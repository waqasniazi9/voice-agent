"""
Waqas Niazi AI - Simple Chat Interface
ChatGPT/DeepSeek/Grok Style - Just Start Chatting!

Author: Waqas Niazi
Version: 2.0.0 - Direct Chat Edition
"""
import asyncio
import os
from datetime import datetime
from pathlib import Path
import json
from typing import List, Dict


class WaqasNiaziSimpleChat:
    """Simple, direct chat interface - no menus, no complications"""

    def __init__(self):
        self.name = "Waqas Niazi AI"
        self.version = "2.0.0"

        # Try multiple API key sources
        self.api_key = (
            os.getenv("OPENAI_API_KEY") or
            os.getenv("DEEPSEEK_API_KEY") or
            os.getenv("GITHUB_TOKEN")
        )

        # Determine which API to use
        if os.getenv("DEEPSEEK_API_KEY"):
            self.model = "deepseek-chat"
            self.base_url = "https://api.deepseek.com/v1"
            self.api_key = os.getenv("DEEPSEEK_API_KEY")
        elif os.getenv("GITHUB_TOKEN"):
            self.model = "gpt-4o"
            self.base_url = "https://models.inference.ai.azure.com"
            self.api_key = os.getenv("GITHUB_TOKEN")
        else:
            self.model = "gpt-4o"
            self.base_url = None
            self.api_key = os.getenv("OPENAI_API_KEY")

        # Chat history (in-memory for current session)
        self.messages = []

        # Config directory for saving chats
        self.config_dir = Path.home() / ".waqas_niazi_chat"
        self.config_dir.mkdir(exist_ok=True)
        self.chat_log = self.config_dir / \
            f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    def display_welcome(self):
        """Show simple, clean welcome message"""
        print("\n" + "="*70)
        print(f"  🤖 {self.name} - Chat Mode")
        print("="*70)
        print("\n  Just type your message and press Enter to chat!")
        print("  Commands:")
        print("    • 'exit' or 'quit' - End chat")
        print("    • 'clear' - Clear conversation history")
        print("    • 'save' - Save chat to file")
        print("    • '/help' - Show all available features")
        print("\n" + "="*70 + "\n")

    async def get_ai_response(self, user_message: str) -> str:
        """Get AI response using OpenAI-compatible API"""
        try:
            from openai import AsyncOpenAI

            # Create OpenAI client (works with DeepSeek too!)
            if self.base_url:
                client = AsyncOpenAI(
                    api_key=self.api_key,
                    base_url=self.base_url
                )
            else:
                client = AsyncOpenAI(api_key=self.api_key)

            # Build messages with context
            conversation = [
                {
                    "role": "system",
                    "content": """You are Waqas Niazi AI - a helpful, friendly, and knowledgeable AI assistant.

Your style:
- Clear and direct answers
- Friendly but professional tone
- Provide practical, actionable advice
- Use examples when helpful
- Ask clarifying questions if needed

Capabilities:
- Answer any question across all domains
- Write and analyze code
- Research and analyze information
- Creative writing and content creation
- Business and technical advice
- Problem-solving and planning
- Data analysis and insights

Always be helpful, accurate, and conversational."""
                }
            ]

            # Add conversation history (last 20 messages for context)
            conversation.extend(self.messages[-20:])

            # Add current user message
            conversation.append({"role": "user", "content": user_message})

            # Get response
            response = await client.chat.completions.create(
                model=self.model,
                messages=conversation
            )

            response_text = response.choices[0].message.content

            # Save to conversation
            self.messages.append({"role": "user", "content": user_message})
            self.messages.append(
                {"role": "assistant", "content": response_text})

            return response_text

        except Exception as e:
            return f"❌ Error: {str(e)}\n\nPlease check your API key is set correctly."

    def save_chat(self):
        """Save current chat to file"""
        chat_data = {
            "timestamp": datetime.now().isoformat(),
            "messages": self.messages,
            "model": self.model
        }

        with open(self.chat_log, 'w', encoding='utf-8') as f:
            json.dump(chat_data, f, indent=2, ensure_ascii=False)

        print(f"\n💾 Chat saved to: {self.chat_log}")

    def show_help(self):
        """Show available features and advanced options"""
        print("\n" + "="*70)
        print("  📚 WAQAS NIAZI AI - FEATURES & CAPABILITIES")
        print("="*70)
        print("\n  🎯 WHAT CAN I DO:")
        print("     • Answer any question (general knowledge, technical, business)")
        print("     • Write code in any programming language")
        print("     • Debug and explain code")
        print("     • Research topics and provide detailed analysis")
        print("     • Create content (articles, emails, stories, scripts)")
        print("     • Business planning and strategy")
        print("     • Data analysis and insights")
        print("     • Math and problem solving")
        print("     • Creative brainstorming")
        print("     • Learning and education support")
        print("\n  💡 TIPS:")
        print("     • Be specific in your questions for better answers")
        print("     • Ask follow-up questions to go deeper")
        print("     • Request examples, code, or step-by-step guides")
        print("     • I remember our conversation context")
        print("\n  ⚡ ADVANCED FEATURES:")
        print("     • Type '/research <topic>' for in-depth research")
        print("     • Type '/code <description>' for code generation")
        print("     • Type '/analyze <topic>' for detailed analysis")
        print("     • Type '/write <type>' for content creation")
        print("\n  ⌨️  COMMANDS:")
        print("     • 'exit' or 'quit' - End chat")
        print("     • 'clear' - Clear conversation")
        print("     • 'save' - Save chat log")
        print("     • '/help' - Show this help")
        print("\n" + "="*70 + "\n")

    async def handle_command(self, message: str) -> bool:
        """Handle special commands, return True if handled"""
        msg_lower = message.lower().strip()

        if msg_lower in ['exit', 'quit', 'bye']:
            self.save_chat()
            print("\n👋 Thanks for chatting! Goodbye!\n")
            return True

        elif msg_lower == 'clear':
            self.messages = []
            print("\n🗑️  Conversation cleared!\n")
            return False

        elif msg_lower == 'save':
            self.save_chat()
            return False

        elif msg_lower in ['/help', 'help']:
            self.show_help()
            return False

        # Advanced features shortcuts
        elif msg_lower.startswith('/research'):
            topic = message[9:].strip()
            if topic:
                enhanced_message = f"Please provide comprehensive research on: {topic}. Include key points, analysis, and conclusions."
                print("\n🔬 Research Mode Activated...\n")
                response = await self.get_ai_response(enhanced_message)
                print(f"\n🤖 AI: {response}\n")
            else:
                print("\n⚠️  Usage: /research <topic>\n")
            return False

        elif msg_lower.startswith('/code'):
            task = message[5:].strip()
            if task:
                enhanced_message = f"Please write clean, well-documented code for: {task}. Include explanations and usage examples."
                print("\n💻 Code Mode Activated...\n")
                response = await self.get_ai_response(enhanced_message)
                print(f"\n🤖 AI: {response}\n")
            else:
                print("\n⚠️  Usage: /code <description>\n")
            return False

        elif msg_lower.startswith('/analyze'):
            topic = message[8:].strip()
            if topic:
                enhanced_message = f"Please provide detailed analysis of: {topic}. Include insights, pros/cons, and recommendations."
                print("\n📊 Analysis Mode Activated...\n")
                response = await self.get_ai_response(enhanced_message)
                print(f"\n🤖 AI: {response}\n")
            else:
                print("\n⚠️  Usage: /analyze <topic>\n")
            return False

        elif msg_lower.startswith('/write'):
            content_type = message[6:].strip()
            if content_type:
                enhanced_message = f"Please write: {content_type}. Make it professional, engaging, and well-structured."
                print("\n✍️  Writing Mode Activated...\n")
                response = await self.get_ai_response(enhanced_message)
                print(f"\n🤖 AI: {response}\n")
            else:
                print("\n⚠️  Usage: /write <description>\n")
            return False

        return None  # Not a command, process as normal message

    async def chat_loop(self):
        """Main chat loop - simple and clean"""
        self.display_welcome()

        # Check API key
        if not self.api_key:
            print("⚠️  No API key found!")
            print("\nPlease set one of these environment variables:")
            print("  • OPENAI_API_KEY (for OpenAI GPT-4)")
            print("  • DEEPSEEK_API_KEY (for DeepSeek)")
            print("  • GITHUB_TOKEN (for GitHub Models)")
            print("\nExample:")
            print('  $env:DEEPSEEK_API_KEY="sk-your-key-here"')
            print("\nGet a key from:")
            print("  • DeepSeek: https://platform.deepseek.com/api_keys")
            print("  • OpenAI: https://platform.openai.com/api-keys")
            print("  • GitHub: https://github.com/settings/tokens\n")
            return

        print(f"🌟 Using model: {self.model}")
        print(f"🔑 API key: {'*' * 10}{self.api_key[-4:]}\n")

        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                # Handle commands
                command_result = await self.handle_command(user_input)
                if command_result is True:  # Exit command
                    break
                elif command_result is False:  # Other command handled
                    continue

                # Regular message - get AI response
                print("\n🤖 AI: ", end="", flush=True)

                response = await self.get_ai_response(user_input)
                print(f"{response}\n")

            except KeyboardInterrupt:
                print("\n\n👋 Chat interrupted. Saving and exiting...\n")
                self.save_chat()
                break
            except EOFError:
                self.save_chat()
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")


async def main():
    """Entry point"""
    chat = WaqasNiaziSimpleChat()
    await chat.chat_loop()


if __name__ == "__main__":
    asyncio.run(main())
