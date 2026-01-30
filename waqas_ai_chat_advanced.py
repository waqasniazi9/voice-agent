"""
Waqas Niazi AI - Advanced Chat Interface
ChatGPT/DeepSeek/Grok Style - Enhanced Edition

Author: Waqas Niazi
Version: 3.1.0 - Advanced Edition with Image Generation

New Features:
- Streaming responses (see text as it's generated)
- Rich formatting with colors
- Token usage tracking
- Conversation templates
- Export in multiple formats
- Enhanced commands
- Better error handling
- Auto-save
- Session management
- Image generation (text-to-image)
- Image saving and management
"""
import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path
import json
from typing import List, Dict, Optional
import time
import base64
import requests

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass


class Colors:
    """ANSI color codes for terminal"""
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

    @staticmethod
    def disable():
        """Disable colors on Windows if not supported"""
        if os.name == 'nt':
            # Enable ANSI colors on Windows 10+
            os.system('color')


class WaqasNiaziAdvancedChat:
    """Advanced chat interface with streaming and enhanced features"""

    def __init__(self):
        Colors.disable()  # Enable colors

        self.name = "Waqas Niazi AI"
        self.version = "3.1.0"

        # Statistics
        self.total_tokens = 0
        self.session_start = datetime.now()
        self.message_count = 0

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
            self.provider = "DeepSeek"
        elif os.getenv("GITHUB_TOKEN"):
            self.model = "gpt-4o"
            self.base_url = "https://models.inference.ai.azure.com"
            self.api_key = os.getenv("GITHUB_TOKEN")
            self.provider = "GitHub"
        else:
            self.model = "gpt-4o"
            self.base_url = None
            self.api_key = os.getenv("OPENAI_API_KEY")
            self.provider = "OpenAI"

        # Chat history
        self.messages = []
        self.conversation_title = None

        # Config
        self.config_dir = Path.home() / ".waqas_niazi_chat"
        self.config_dir.mkdir(exist_ok=True)
        self.sessions_dir = self.config_dir / "sessions"
        self.sessions_dir.mkdir(exist_ok=True)
        self.images_dir = self.config_dir / "images"
        self.images_dir.mkdir(exist_ok=True)

        # Auto-save
        self.auto_save = True
        self.last_save = None

    def display_welcome(self):
        """Show enhanced welcome message"""
        print(f"\n{Colors.CYAN}{'='*75}{Colors.END}")
        print(
            f"{Colors.BOLD}{Colors.BLUE}  {self.name} - Advanced Chat v{self.version}{Colors.END}")
        print(f"{Colors.CYAN}{'='*75}{Colors.END}\n")

        print(
            f"{Colors.GREEN}  [*] NEW: Streaming responses, rich formatting, token tracking, IMAGE GENERATION!{Colors.END}")
        print(f"\n{Colors.YELLOW}  Quick Start:{Colors.END}")
        print(f"    • Just type your question and press Enter")
        print(f"    • Watch responses stream in real-time!")

        print(f"\n{Colors.YELLOW}  Commands:{Colors.END}")
        print(
            f"    • {Colors.CYAN}exit{Colors.END} or {Colors.CYAN}quit{Colors.END} - End chat")
        print(f"    • {Colors.CYAN}clear{Colors.END} - Fresh conversation")
        print(f"    • {Colors.CYAN}save{Colors.END} - Save current chat")
        print(
            f"    • {Colors.CYAN}export{Colors.END} - Export chat (markdown, txt, json)")
        print(f"    • {Colors.CYAN}stats{Colors.END} - Show session statistics")
        print(f"    • {Colors.CYAN}/help{Colors.END} - Show all features")

        print(f"\n{Colors.YELLOW}  Power Features:{Colors.END}")
        print(
            f"    • {Colors.CYAN}/research <topic>{Colors.END} - Deep research mode")
        print(f"    • {Colors.CYAN}/code <task>{Colors.END} - Code generation")
        print(
            f"    • {Colors.CYAN}/explain <concept>{Colors.END} - Detailed explanation")
        print(
            f"    • {Colors.CYAN}/summarize <text>{Colors.END} - Quick summary")
        print(
            f"    • {Colors.CYAN}/image <description>{Colors.END} - [*] Generate image")
        print(
            f"    • {Colors.CYAN}/template{Colors.END} - Load conversation templates")

        print(f"\n{Colors.CYAN}{'='*75}{Colors.END}\n")

    async def get_ai_response_stream(self, user_message: str) -> str:
        """Get AI response with streaming support"""
        try:
            from openai import AsyncOpenAI

            # Create client
            if self.base_url:
                client = AsyncOpenAI(api_key=self.api_key,
                                     base_url=self.base_url)
            else:
                client = AsyncOpenAI(api_key=self.api_key)

            # Build conversation
            conversation = [
                {
                    "role": "system",
                    "content": """You are Waqas Niazi AI - an advanced, helpful, and knowledgeable AI assistant.

Your capabilities:
- Answer questions with depth and accuracy
- Write and debug code in any language
- Conduct research and provide insights
- Create content (articles, emails, stories, reports)
- Analyze data and solve complex problems
- Explain concepts clearly and effectively
- Provide step-by-step guidance

Your style:
- Clear, concise, and well-structured responses
- Professional yet friendly tone
- Use formatting (headers, lists, code blocks) when helpful
- Provide examples and actionable advice
- Ask clarifying questions if needed

Always aim to be helpful, accurate, and conversational."""
                }
            ]

            # Add conversation history (last 20 messages)
            conversation.extend(self.messages[-20:])
            conversation.append({"role": "user", "content": user_message})

            # Stream response
            full_response = ""
            print(f"{Colors.GREEN}[AI]:{Colors.END} ", end="", flush=True)

            stream = await client.chat.completions.create(
                model=self.model,
                messages=conversation,
                stream=True
            )

            async for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    print(content, end="", flush=True)

            print()  # New line after streaming

            # Update statistics
            self.message_count += 1
            # Approximate token count (4 chars ≈ 1 token)
            self.total_tokens += len(user_message + full_response) // 4

            # Save to conversation
            self.messages.append({"role": "user", "content": user_message})
            self.messages.append(
                {"role": "assistant", "content": full_response})

            # Auto-save
            if self.auto_save and self.message_count % 5 == 0:
                await self.auto_save_session()

            return full_response

        except Exception as e:
            error_msg = f"[X] Error: {str(e)}"
            print(f"\n{Colors.RED}{error_msg}{Colors.END}")
            return error_msg

    async def auto_save_session(self):
        """Auto-save the session"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = self.sessions_dir / f"session_{timestamp}.json"

            session_data = {
                "timestamp": datetime.now().isoformat(),
                "provider": self.provider,
                "model": self.model,
                "messages": self.messages,
                "message_count": self.message_count,
                "total_tokens": self.total_tokens
            }

            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(session_data, f, indent=2, ensure_ascii=False)

            self.last_save = filename
        except Exception as e:
            pass  # Silent fail for auto-save

    def save_chat(self, format_type="json"):
        """Save current chat"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

            if format_type == "markdown":
                filename = self.sessions_dir / f"chat_{timestamp}.md"
                content = self.export_markdown()
            elif format_type == "txt":
                filename = self.sessions_dir / f"chat_{timestamp}.txt"
                content = self.export_text()
            else:  # json
                filename = self.sessions_dir / f"chat_{timestamp}.json"
                content = json.dumps({
                    "timestamp": datetime.now().isoformat(),
                    "provider": self.provider,
                    "model": self.model,
                    "messages": self.messages,
                    "statistics": {
                        "message_count": self.message_count,
                        "total_tokens": self.total_tokens,
                        "session_duration": str(datetime.now() - self.session_start)
                    }
                }, indent=2, ensure_ascii=False)

            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"\n{Colors.GREEN}[+] Chat saved to: {filename}{Colors.END}")
            self.last_save = filename

        except Exception as e:
            print(f"\n{Colors.RED}[X] Save failed: {e}{Colors.END}")

    def export_markdown(self) -> str:
        """Export chat as markdown"""
        md = f"# Chat Session - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        md += f"**Provider:** {self.provider} ({self.model})\n\n"
        md += "---\n\n"

        for msg in self.messages:
            role = "**You**" if msg["role"] == "user" else "**AI**"
            md += f"### {role}\n\n{msg['content']}\n\n"

        return md

    def export_text(self) -> str:
        """Export chat as plain text"""
        txt = f"Chat Session - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        txt += f"Provider: {self.provider} ({self.model})\n"
        txt += "=" * 70 + "\n\n"

        for msg in self.messages:
            role = "You" if msg["role"] == "user" else "AI"
            txt += f"{role}: {msg['content']}\n\n"

        return txt

    def show_stats(self):
        """Show session statistics"""
        duration = datetime.now() - self.session_start

        print(f"\n{Colors.CYAN}{'='*70}{Colors.END}")
        print(f"{Colors.BOLD}  [STATS] Session Statistics{Colors.END}")
        print(f"{Colors.CYAN}{'='*70}{Colors.END}")
        print(
            f"\n  {Colors.YELLOW}Provider:{Colors.END} {self.provider} ({self.model})")
        print(f"  {Colors.YELLOW}Messages:{Colors.END} {self.message_count}")
        print(f"  {Colors.YELLOW}Total Tokens:{Colors.END} ~{self.total_tokens}")
        print(f"  {Colors.YELLOW}Session Duration:{Colors.END} {duration}")
        print(f"  {Colors.YELLOW}Last Save:{Colors.END} {self.last_save or 'Never'}")
        print(f"\n{Colors.CYAN}{'='*70}{Colors.END}\n")

    def show_help(self):
        """Show comprehensive help"""
        print(f"\n{Colors.CYAN}{'='*75}{Colors.END}")
        print(
            f"{Colors.BOLD}{Colors.BLUE}  📚 WAQAS NIAZI AI - ADVANCED FEATURES{Colors.END}")
        print(f"{Colors.CYAN}{'='*75}{Colors.END}")

        print(f"\n{Colors.YELLOW}  🎯 CAPABILITIES:{Colors.END}")
        print(f"     • Answer any question with streaming responses")
        print(f"     • Write, debug, and explain code")
        print(f"     • Conduct research with citations")
        print(f"     • Create professional content")
        print(f"     • Analyze data and solve problems")
        print(f"     • Multi-turn conversations with context")

        print(f"\n{Colors.YELLOW}  [BASIC COMMANDS]:{Colors.END}")
        print(
            f"     • {Colors.CYAN}exit{Colors.END}, {Colors.CYAN}quit{Colors.END} - End chat session")
        print(
            f"     • {Colors.CYAN}clear{Colors.END} - Start fresh conversation")
        print(
            f"     • {Colors.CYAN}save{Colors.END} - Save current chat (JSON)")
        print(
            f"     • {Colors.CYAN}export{Colors.END} - Export chat in different formats")
        print(
            f"     • {Colors.CYAN}stats{Colors.END} - Show session statistics")

        print(f"\n{Colors.YELLOW}  [POWER COMMANDS]:{Colors.END}")
        print(f"     • {Colors.CYAN}/research <topic>{Colors.END}")
        print(f"       → In-depth research with analysis")
        print(f"     • {Colors.CYAN}/code <description>{Colors.END}")
        print(f"       → Generate well-documented code")
        print(f"     • {Colors.CYAN}/explain <concept>{Colors.END}")
        print(f"       → Detailed explanation with examples")
        print(f"     • {Colors.CYAN}/summarize <text>{Colors.END}")
        print(f"       → Concise summary of content")
        print(f"     • {Colors.CYAN}/analyze <topic>{Colors.END}")
        print(f"       → Deep analysis with insights")
        print(f"     • {Colors.CYAN}/write <type>{Colors.END}")
        print(f"       → Create content (email, article, etc.)")
        print(f"     • {Colors.CYAN}/debug <code>{Colors.END}")
        print(f"       → Debug and fix code issues")
        print(f"     • {Colors.CYAN}/image <description>{Colors.END}")
        print(f"       -> [IMAGE] Generate image from text (DALL-E 3)")

        print(f"\n{Colors.YELLOW}  [TIPS]:{Colors.END}")
        print(f"     • Be specific in your questions")
        print(f"     • Use follow-up questions for deeper insights")
        print(f"     • Responses stream in real-time")
        print(f"     • Auto-saves every 5 messages")
        print(f"     • Export chats in markdown, text, or JSON")

        print(f"\n{Colors.CYAN}{'='*75}{Colors.END}\n")

    async def handle_command(self, message: str) -> Optional[bool]:
        """Handle commands, return True to exit, False to continue, None for normal message"""
        msg_lower = message.lower().strip()

        # Exit commands
        if msg_lower in ['exit', 'quit', 'bye']:
            print(f"\n{Colors.YELLOW}[SAVE] Saving session...{Colors.END}")
            self.save_chat()
            self.show_stats()
            print(f"\n{Colors.GREEN}Thanks for chatting! Goodbye!{Colors.END}\n")
            return True

        # Clear conversation
        if msg_lower == 'clear':
            self.messages = []
            self.message_count = 0
            print(
                f"\n{Colors.GREEN}[CLEAR] Conversation cleared! Starting fresh.{Colors.END}\n")
            return False

        # Save chat
        if msg_lower == 'save':
            self.save_chat()
            return False

        # Export chat
        if msg_lower == 'export':
            print(f"\n{Colors.YELLOW}Export format:{Colors.END}")
            print(f"  1. Markdown (.md)")
            print(f"  2. Plain Text (.txt)")
            print(f"  3. JSON (.json)")
            try:
                choice = input(
                    f"\n{Colors.CYAN}Choose (1-3):{Colors.END} ").strip()
                formats = {"1": "markdown", "2": "txt", "3": "json"}
                self.save_chat(formats.get(choice, "json"))
            except:
                pass
            return False

        # Show statistics
        if msg_lower == 'stats':
            self.show_stats()
            return False

        # Show help
        if msg_lower in ['/help', 'help']:
            self.show_help()
            return False

        # Enhanced commands with templates
        if msg_lower.startswith('/research'):
            topic = message[9:].strip()
            if topic:
                enhanced_msg = f"""Please provide comprehensive research on: {topic}

Include:
- Key findings and insights
- Supporting evidence and data
- Different perspectives
- Practical implications
- Conclusions and recommendations"""
                print(
                    f"\n{Colors.MAGENTA}[RESEARCH] Research Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /research <topic>{Colors.END}\n")
            return False

        if msg_lower.startswith('/code'):
            task = message[5:].strip()
            if task:
                enhanced_msg = f"""Please write clean, well-documented code for: {task}

Requirements:
- Include comments and docstrings
- Follow best practices
- Add error handling
- Provide usage examples
- Explain the approach"""
                print(
                    f"\n{Colors.MAGENTA}[CODE] Code Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /code <description>{Colors.END}\n")
            return False

        if msg_lower.startswith('/explain'):
            concept = message[8:].strip()
            if concept:
                enhanced_msg = f"""Please provide a detailed explanation of: {concept}

Include:
- Clear definition
- Key concepts and principles
- Real-world examples
- Common misconceptions
- Practical applications"""
                print(
                    f"\n{Colors.MAGENTA}[EXPLAIN] Explain Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /explain <concept>{Colors.END}\n")
            return False

        if msg_lower.startswith('/summarize'):
            text = message[10:].strip()
            if text:
                enhanced_msg = f"Please provide a concise summary of the following:\n\n{text}"
                print(
                    f"\n{Colors.MAGENTA}[SUMMARIZE] Summarize Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /summarize <text>{Colors.END}\n")
            return False

        if msg_lower.startswith('/analyze'):
            topic = message[8:].strip()
            if topic:
                enhanced_msg = f"""Please provide detailed analysis of: {topic}

Include:
- Overview and context
- Key factors and components
- Pros and cons
- Insights and patterns
- Recommendations"""
                print(
                    f"\n{Colors.MAGENTA}[ANALYZE] Analysis Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /analyze <topic>{Colors.END}\n")
            return False

        if msg_lower.startswith('/write'):
            content_type = message[6:].strip()
            if content_type:
                enhanced_msg = f"Please write professional, well-structured content: {content_type}"
                print(
                    f"\n{Colors.MAGENTA}[WRITE] Writing Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /write <description>{Colors.END}\n")
            return False

        if msg_lower.startswith('/debug'):
            code = message[6:].strip()
            if code:
                enhanced_msg = f"""Please debug and fix the following code:

{code}

Provide:
- Identified issues
- Fixed code
- Explanation of fixes
- Best practices to follow"""
                print(
                    f"\n{Colors.MAGENTA}[DEBUG] Debug Mode Activated{Colors.END}\n")
                await self.get_ai_response_stream(enhanced_msg)
            else:
                print(f"\n{Colors.RED}[!] Usage: /debug <code>{Colors.END}\n")
            return False

        # Image generation command
        if msg_lower.startswith('/image'):
            description = message[6:].strip()
            if description:
                await self.generate_image(description)
            else:
                print(
                    f"\n{Colors.RED}[!] Usage: /image <description>{Colors.END}\n")
                print(
                    f"{Colors.YELLOW}Example: /image sunset over mountains with purple sky{Colors.END}\n")
            return False

        return None  # Normal message, not a command

    async def generate_image(self, description: str):
        """Generate image from text description"""
        try:
            print(
                f"\n{Colors.MAGENTA}[IMAGE] Image Generation Mode Activated{Colors.END}")
            print(f"{Colors.YELLOW}Description: {description}{Colors.END}\n")

            # Check for OpenAI API key
            openai_key = os.getenv("OPENAI_API_KEY")
            if not openai_key:
                print(
                    f"{Colors.RED}[!] Image generation requires OpenAI API key{Colors.END}\n")
                print(
                    f"{Colors.YELLOW}Please set OPENAI_API_KEY environment variable:{Colors.END}")
                print(
                    f"{Colors.CYAN}$env:OPENAI_API_KEY=\"sk-your-key-here\"{Colors.END}\n")
                print(
                    f"{Colors.YELLOW}Get your key at: https://platform.openai.com/api-keys{Colors.END}\n")
                return

            print(
                f"{Colors.CYAN}[...] Generating image with DALL-E 3... please wait...{Colors.END}\n")

            # Import OpenAI library
            try:
                from openai import AsyncOpenAI
            except ImportError:
                print(
                    f"{Colors.RED}[!] OpenAI library not installed{Colors.END}\n")
                print(
                    f"{Colors.YELLOW}Install it with: pip install openai{Colors.END}\n")
                return

            # Create OpenAI client
            client = AsyncOpenAI(api_key=openai_key)

            # Generate image
            response = await client.images.generate(
                model="dall-e-3",
                prompt=description,
                size="1024x1024",
                quality="standard",
                n=1,
            )

            # Get image URL
            image_url = response.data[0].url

            # Download and save image
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            image_filename = self.images_dir / f"image_{timestamp}.png"

            print(f"{Colors.CYAN}[...] Downloading image...{Colors.END}\n")

            # Download image
            img_response = requests.get(image_url, timeout=30)
            if img_response.status_code == 200:
                with open(image_filename, 'wb') as f:
                    f.write(img_response.content)

                print(
                    f"{Colors.GREEN}[OK] Image generated successfully!{Colors.END}\n")
                print(
                    f"{Colors.CYAN}[FILE] Saved to: {image_filename}{Colors.END}")
                print(f"{Colors.CYAN}[URL] {image_url}{Colors.END}\n")
                print(
                    f"{Colors.YELLOW}[TIP] Open the file to view your image!{Colors.END}\n")

                # Add to message history
                self.messages.append({
                    "role": "user",
                    "content": f"/image {description}"
                })
                self.messages.append({
                    "role": "assistant",
                    "content": f"Generated image: {image_filename}\nURL: {image_url}"
                })
                self.message_count += 2
            else:
                print(
                    f"{Colors.RED}[X] Failed to download image (HTTP {img_response.status_code}){Colors.END}\n")

        except ImportError as e:
            print(
                f"\n{Colors.RED}[X] Missing library: {str(e)}{Colors.END}\n")
            print(f"{Colors.YELLOW}Install required libraries with:{Colors.END}")
            print(f"{Colors.CYAN}pip install openai requests{Colors.END}\n")

        except Exception as e:
            error_message = str(e).lower()
            print(
                f"\n{Colors.RED}[X] Image generation failed: {str(e)}{Colors.END}\n")

            if "content_policy_violation" in error_message or "safety" in error_message:
                print(
                    f"{Colors.YELLOW}[!] Content policy violation detected{Colors.END}")
                print(
                    f"{Colors.YELLOW}Please ensure your description follows OpenAI's usage policies{Colors.END}\n")
            elif "api_key" in error_message or "authentication" in error_message:
                print(
                    f"{Colors.YELLOW}[!] API key issue - check your OPENAI_API_KEY{Colors.END}\n")
            elif "rate_limit" in error_message or "quota" in error_message:
                print(
                    f"{Colors.YELLOW}[!] Rate limit or quota exceeded - wait a moment and try again{Colors.END}\n")
            elif "billing" in error_message or "payment" in error_message:
                print(
                    f"{Colors.YELLOW}[!] Billing issue - check your OpenAI account has credits{Colors.END}\n")
            else:
                print(
                    f"{Colors.YELLOW}[!] Check your internet connection and API key{Colors.END}\n")

    async def chat_loop(self):
        """Main chat loop with streaming"""
        self.display_welcome()

        # Check API key
        if not self.api_key:
            print(f"{Colors.RED}[!] No API key found!{Colors.END}\n")
            print("Please set one of these environment variables:")
            print("  • DEEPSEEK_API_KEY (DeepSeek)")
            print("  • OPENAI_API_KEY (OpenAI GPT-4)")
            print("  • GITHUB_TOKEN (GitHub Models)")
            print("\nExample:")
            print('  $env:DEEPSEEK_API_KEY="sk-your-key-here"\n')
            return

        print(f"{Colors.GREEN}🌟 Using: {self.provider} - {self.model}{Colors.END}")
        print(
            f"{Colors.GREEN}🔑 API Key: {'*' * 10}{self.api_key[-4:]}{Colors.END}\n")

        while True:
            try:
                # Get user input
                user_input = input(
                    f"{Colors.BOLD}{Colors.BLUE}You:{Colors.END} ").strip()

                if not user_input:
                    continue

                # Handle commands
                command_result = await self.handle_command(user_input)
                if command_result is True:  # Exit
                    break
                elif command_result is False:  # Command handled
                    continue

                # Check if user is asking for image generation without using /image command
                user_lower = user_input.lower()
                image_keywords = ['generate image', 'create image', 'make image', 'draw',
                                  'generate a picture', 'create a picture', 'make a picture',
                                  'generate an image', 'create an image', 'make an image',
                                  'show me', 'generate the image', 'create the image']

                if any(keyword in user_lower for keyword in image_keywords):
                    print(
                        f"\n{Colors.YELLOW}[TIP] It looks like you want to generate an image!{Colors.END}")
                    print(
                        f"{Colors.CYAN}Use the /image command like this:{Colors.END}")

                    # Extract description from user input
                    description = user_input
                    for keyword in ['generate image of', 'create image of', 'make image of',
                                    'generate a picture of', 'create a picture of', 'make a picture of',
                                    'generate an image of', 'create an image of', 'make an image of',
                                    'generate the image of', 'create the image of', 'make the image of',
                                    'draw', 'show me']:
                        if keyword in user_lower:
                            description = user_input[user_lower.find(
                                keyword) + len(keyword):].strip()
                            break

                    print(f"{Colors.GREEN}/image {description}{Colors.END}\n")
                    print(
                        f"{Colors.YELLOW}Try copying the command above!{Colors.END}\n")
                    continue

                # Normal message - stream response
                print()
                await self.get_ai_response_stream(user_input)
                print()

            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}[!] Chat interrupted{Colors.END}")
                print(f"{Colors.YELLOW}💾 Saving session...{Colors.END}")
                self.save_chat()
                self.show_stats()
                print(f"\n{Colors.GREEN}👋 Goodbye!{Colors.END}\n")
                break
            except EOFError:
                self.save_chat()
                break
            except Exception as e:
                print(f"\n{Colors.RED}[X] Error: {e}{Colors.END}\n")


async def main():
    """Entry point"""
    chat = WaqasNiaziAdvancedChat()
    await chat.chat_loop()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
