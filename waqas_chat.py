"""
Waqas Niazi AI Chat - ChatGPT/DeepSeek Style Interface
Simple conversational AI - just chat naturally!

Author: Waqas Niazi
Version: 1.0.0
"""
import asyncio
import os
from datetime import datetime
from pathlib import Path
import json


class WaqasNiaziChat:
    """ChatGPT-style interface for Waqas Niazi AI Agent"""

    def __init__(self):
        self.name = "Waqas Niazi AI"
        self.version = "1.0.0"
        self.api_key = os.getenv("OPENAI_API_KEY")

        # Chat history
        self.conversation_history = []

        # Config
        self.config_dir = Path.home() / ".waqas_niazi_chat"
        self.config_dir.mkdir(exist_ok=True)
        self.chat_log = self.config_dir / "chat_history.json"

        self.load_history()

    def load_history(self):
        """Load previous chat sessions"""
        if self.chat_log.exists():
            with open(self.chat_log, 'r', encoding='utf-8') as f:
                self.history = json.load(f)
        else:
            self.history = {
                "sessions": [],
                "total_messages": 0
            }

    def save_message(self, user_msg: str, ai_response: str):
        """Save chat message"""
        self.conversation_history.append({
            "user": user_msg,
            "assistant": ai_response,
            "timestamp": datetime.now().isoformat()
        })

        self.history["total_messages"] += 1
        self.history["sessions"].append({
            "timestamp": datetime.now().isoformat(),
            "user": user_msg,
            "assistant": ai_response[:200] + "..." if len(ai_response) > 200 else ai_response
        })

        with open(self.chat_log, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, indent=2)

    async def chat_with_ai(self, message: str) -> str:
        """Chat with AI (full GPT-4o power)"""
        try:
            from autogen_ext.models.openai import OpenAIChatCompletionClient

            model_client = OpenAIChatCompletionClient(
                model="gpt-4o",
                api_key=self.api_key
            )

            # Build conversation context
            messages = []

            # System message
            messages.append({
                "role": "system",
                "content": f"""You are Waqas Niazi AI - a professional AI assistant created for Waqas Niazi.

Your personality:
- Professional yet friendly
- Clear and helpful
- Knowledgeable across multiple domains
- Provide actionable advice
- Be concise unless asked for details

Always:
- Give direct, useful answers
- Use examples when helpful
- Offer follow-up suggestions
- Stay professional but approachable

You can help with: business strategy, technical development, creative content, research, analysis, coding, writing, planning, and general questions.

Respond naturally as if having a conversation."""
            })

            # Add recent conversation history (last 10 messages for context)
            for msg in self.conversation_history[-10:]:
                messages.append({"role": "user", "content": msg["user"]})
                messages.append(
                    {"role": "assistant", "content": msg["assistant"]})

            # Add current message
            messages.append({"role": "user", "content": message})

            # Get response
            from autogen_core.models import UserMessage
            response = await model_client.create(messages=[UserMessage(content=message, source="user")])

            ai_response = response.content

            await model_client.close()

            return ai_response

        except ImportError:
            return "⚠️ AutoGen not installed yet. AI features will be available once installation completes."
        except Exception as e:
            return f"⚠️ Error: {str(e)}\nMake sure your OpenAI API key is set correctly."

    def chat_standalone(self, message: str) -> str:
        """Chat without AI (demo mode)"""

        message_lower = message.lower()

        # Smart responses based on keywords
        if any(word in message_lower for word in ['hello', 'hi', 'hey']):
            return f"""Hello Waqas! 👋

I'm your AI assistant, ready to help you with:
- Business & Strategy
- Technical Development  
- Content Creation
- Research & Analysis
- General Questions

What can I help you with today?"""

        elif any(word in message_lower for word in ['who are you', 'what are you', 'introduce']):
            return f"""I'm **Waqas Niazi AI** - your personal AI assistant! 🤖

Built specifically for you using the AutoGen framework, I'm here to help with professional tasks like:

✓ Business planning and strategy
✓ Technical projects and coding
✓ Content creation and writing
✓ Research and analysis
✓ Problem-solving and advice

Think of me as your AI partner - always available, always helpful!

Currently running in demo mode. Once you add an OpenAI API key, I'll have full GPT-4o intelligence.

What would you like to work on?"""

        elif any(word in message_lower for word in ['help', 'what can you do', 'capabilities']):
            return """**I can help you with:**

💼 **Business & Strategy**
   - Business plans and proposals
   - Market analysis
   - Project planning
   - ROI calculations

💻 **Technical & Development**
   - Code review and debugging
   - Architecture design
   - Technical documentation
   - Best practices

✍️ **Creative & Content**
   - Writing and editing
   - Marketing copy
   - Presentations
   - Brand strategy

🔬 **Research & Analysis**
   - Market research
   - Competitive analysis
   - Data interpretation
   - Trend analysis

💡 **General Assistant**
   - Answer questions
   - Brainstorm ideas
   - Problem-solving
   - Task planning

Just ask me anything! Try:
- "Help me write a business proposal"
- "Review this code for me"
- "Create a marketing strategy"
- "Research AI trends in 2026" """

        elif any(word in message_lower for word in ['business', 'strategy', 'plan', 'market']):
            return f"""**Business Analysis Mode Activated** 💼

For your business query: "{message}"

**Professional Approach:**

1️⃣ **Define Clear Objectives**
   - What's the desired outcome?
   - Success metrics?
   - Timeline?

2️⃣ **Strategic Analysis**
   - Market opportunity
   - Competitive landscape
   - Resource requirements
   - Risk assessment

3️⃣ **Action Plan**
   - Prioritized steps
   - Milestones
   - Stakeholders
   - KPIs

4️⃣ **Implementation**
   - Phased rollout
   - Regular reviews
   - Adjustments

**Next Steps:**
Give me more details about your specific business need, and I'll provide a detailed analysis and actionable plan.

*(Note: With full AI, I'll generate custom strategies for your exact situation!)*"""

        elif any(word in message_lower for word in ['code', 'programming', 'development', 'technical', 'bug']):
            return f"""**Technical Expert Mode Activated** 💻

For your technical question: "{message}"

**Best Practices Approach:**

✓ **Clean Code Principles**
   - Readable and maintainable
   - Proper naming conventions
   - DRY (Don't Repeat Yourself)
   - SOLID principles

✓ **Security First**
   - Input validation
   - Authentication/authorization
   - Data encryption
   - Regular updates

✓ **Performance**
   - Optimize critical paths
   - Efficient algorithms
   - Caching strategies
   - Load testing

✓ **Quality Assurance**
   - Unit tests
   - Integration tests
   - Code reviews
   - Documentation

**What I can help with:**
- Debugging code
- Architecture design
- Performance optimization
- Security review
- Best practices

Share your code or technical challenge, and I'll provide specific guidance!

*(Note: With full AI, I'll write and review actual code for you!)*"""

        elif any(word in message_lower for word in ['write', 'content', 'creative', 'marketing']):
            return f"""**Creative Content Mode Activated** ✍️

For your content need: "{message}"

**Content Strategy Framework:**

🎯 **Audience First**
   - Who are you reaching?
   - What do they need?
   - Where are they?

✨ **Compelling Message**
   - Clear value proposition
   - Engaging narrative
   - Strong call-to-action

📊 **Content Types**
   - Blog posts & articles
   - Social media content
   - Email campaigns
   - Presentations
   - Marketing copy

🎨 **Style & Tone**
   - Professional yet approachable
   - Clear and concise
   - Authentic voice
   - Data-backed claims

**Ready to create!**
Tell me:
- What type of content?
- Who's the audience?
- What's the goal?

I'll help you create professional, engaging content!

*(Note: With full AI, I'll write complete, polished content for you!)*"""

        elif any(word in message_lower for word in ['research', 'analyze', 'study', 'investigate']):
            return f"""**Research & Analysis Mode Activated** 🔬

For your research topic: "{message}"

**Research Framework:**

📋 **Investigation Areas**
   1. Current state analysis
   2. Trends and patterns
   3. Expert opinions
   4. Data and statistics
   5. Future projections

🔍 **Methodology**
   - Primary sources
   - Secondary sources
   - Cross-validation
   - Critical analysis
   - Synthesis

📊 **Deliverables**
   - Executive summary
   - Key findings
   - Data visualization concepts
   - Recommendations
   - Action items

**Research Process:**
1. Define scope and objectives
2. Gather information
3. Analyze data
4. Validate findings
5. Present insights

Give me more specifics about what you want to research, and I'll provide a comprehensive analysis!

*(Note: With full AI, I'll conduct actual research and provide detailed reports!)*"""

        else:
            return f"""**Processing your request:** "{message}"

I understand you're asking about: {message}

**How I can help:**

I can assist with business strategy, technical development, content creation, research, and general questions.

**For best results, try being more specific:**
- "Help me create a business plan for [your idea]"
- "Review this code: [paste code]"
- "Write marketing copy for [your product]"
- "Research [specific topic]"

**Or ask me:**
- Questions about any topic
- For advice or recommendations
- To explain concepts
- To brainstorm ideas

**Upgrade Note:** 
Currently in demo mode. With OpenAI API key, I'll provide:
✓ Real AI-powered responses
✓ Custom content generation
✓ Deep analysis and insights
✓ Code writing and review
✓ Professional reports

What specific help do you need? I'm here for you! 💪"""

    async def start_chat(self):
        """Start chat interface"""

        has_ai = self.api_key and os.path.exists(os.path.join(
            os.path.dirname(__file__), '../packages/autogen-ext'))

        print("\n" + "="*80)
        print(f"💬 {self.name} - ChatGPT-Style Interface")
        print("="*80)
        print(f"\n👤 Hey Waqas! I'm your AI assistant.")
        print(f"📊 Total conversations: {self.history['total_messages']}")

        if has_ai:
            print("✅ AI Mode: FULL (GPT-4o powered)")
        else:
            print("⚡ AI Mode: DEMO (Upgrade with OpenAI key for full power)")

        print("\n" + "─"*80)
        print("Just chat naturally! I can help with:")
        print("  • Business & Strategy")
        print("  • Technical & Coding")
        print("  • Content & Writing")
        print("  • Research & Analysis")
        print("  • General Questions")
        print("\nCommands: '/help' = show help | '/history' = recent chats | '/clear' = new session | '/exit' = quit")
        print("─"*80)

        while True:
            try:
                user_input = input("\n💬 You: ").strip()

                if not user_input:
                    continue

                # Commands
                if user_input.lower() == '/exit':
                    print(f"\n👋 Goodbye, Waqas! Chat with you soon!")
                    break

                elif user_input.lower() == '/clear':
                    self.conversation_history = []
                    print("\n✨ New conversation started!")
                    continue

                elif user_input.lower() == '/history':
                    print("\n" + "─"*80)
                    print("Recent Conversations:")
                    for msg in self.history["sessions"][-5:]:
                        print(f"\n[{msg['timestamp'][:19]}]")
                        print(f"You: {msg['user']}")
                        print(f"AI: {msg['assistant'][:100]}...")
                    print("─"*80)
                    continue

                elif user_input.lower() == '/help':
                    print("""
Commands:
  /help    - Show this help
  /history - View recent conversations
  /clear   - Start new conversation
  /exit    - Exit chat

Tips:
  - Just type your question naturally
  - Be specific for better answers
  - Ask follow-up questions
  - Request examples or details
                    """)
                    continue

                # Get AI response
                print(f"\n🤖 {self.name}: ", end="", flush=True)

                if has_ai:
                    response = await self.chat_with_ai(user_input)
                else:
                    response = self.chat_standalone(user_input)

                print(response)

                # Save to history
                self.save_message(user_input, response)

            except KeyboardInterrupt:
                print(f"\n\n👋 Goodbye, Waqas!")
                break
            except EOFError:
                break
            except Exception as e:
                print(f"\n⚠️ Error: {e}")


async def main():
    """Main entry point"""
    chat = WaqasNiaziChat()
    await chat.start_chat()


if __name__ == "__main__":
    asyncio.run(main())
