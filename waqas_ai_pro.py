"""
Waqas Niazi AI Professional - Advanced Research & Writing Assistant
Powered by DeepSeek AI (FREE!)

Author: Waqas Niazi
Version: 2.0.0 Professional Edition - DeepSeek
"""
import asyncio
import os
from datetime import datetime
from pathlib import Path
import json
import re
from typing import List, Dict, Optional


class WaqasNiaziAIPro:
    """Professional AI Assistant with Research Paper Generation"""

    def __init__(self):
        self.name = "Waqas Niazi AI Professional"
        self.version = "2.0.0-DeepSeek"
        # Try DeepSeek first (free), fallback to OpenAI if available
        self.api_key = os.getenv(
            "DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.use_deepseek = bool(os.getenv("DEEPSEEK_API_KEY"))

        # Directories
        self.workspace = Path.home() / "WaqasNiaziAI"
        self.workspace.mkdir(exist_ok=True)
        self.documents = self.workspace / "Documents"
        self.documents.mkdir(exist_ok=True)
        self.research = self.workspace / "Research"
        self.research.mkdir(exist_ok=True)

        # Chat history
        self.conversation_history = []
        self.current_project = None

        # Config
        self.config_file = self.workspace / "config.json"
        self.load_config()

        print(f"✅ Workspace: {self.workspace}")

    def load_config(self):
        """Load configuration"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "total_documents": 0,
                "total_research_papers": 0,
                "projects": [],
                "preferences": {
                    "citation_style": "APA",
                    "temperature": 0.7,
                    "max_tokens": 4000
                }
            }
            self.save_config()

    def save_config(self):
        """Save configuration"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2)

    async def chat_with_ai(self, message: str, system_prompt: Optional[str] = None, temperature: float = 0.7) -> str:
        """Advanced AI chat with custom system prompts"""
        try:
            from openai import AsyncOpenAI

            # Configure for DeepSeek or OpenAI
            if self.use_deepseek:
                client = AsyncOpenAI(
                    api_key=self.api_key,
                    base_url="https://api.deepseek.com"
                )
                model = "deepseek-chat"
            else:
                client = AsyncOpenAI(
                    api_key=self.api_key
                )
                model = "gpt-4o"

            # Build messages
            messages = []

            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            else:
                messages.append({"role": "system", "content": f"""You are Waqas Niazi AI Professional - an advanced AI assistant created for Waqas Niazi.

You are an expert in:
- Academic research and writing
- Professional document creation
- Technical analysis and coding
- Business strategy and planning
- Creative content development

Your responses are:
- Thorough and well-researched
- Professionally formatted
- Academically rigorous when needed
- Clear and actionable
- Properly cited and referenced

You can write full research papers, reports, proposals, code, and any professional content.
Maintain the highest standards of quality."""})

            # Add conversation history for context (last 10 exchanges)
            for msg in self.conversation_history[-10:]:
                messages.append({"role": "user", "content": msg["user"]})
                if "assistant" in msg:
                    messages.append(
                        {"role": "assistant", "content": msg["assistant"]})

            # Add current message
            messages.append({"role": "user", "content": message})

            # Get response
            response = await client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=self.config["preferences"]["max_tokens"]
            )

            ai_response = response.choices[0].message.content

            return ai_response

        except Exception as e:
            provider = "DeepSeek" if self.use_deepseek else "OpenAI"
            key_var = "DEEPSEEK_API_KEY" if self.use_deepseek else "OPENAI_API_KEY"
            return f"⚠️ Error: {str(e)}\n\nMake sure:\n1. {provider} API key is set: $env:{key_var}=\"your-key\"\n2. You have internet connection\n3. API key is valid"

    async def generate_research_paper(self, topic: str, sections: List[str] = None):
        """Generate a complete research paper"""

        print(f"\n{'='*80}")
        print(f"📝 RESEARCH PAPER GENERATION")
        print(f"{'='*80}")
        print(f"Topic: {topic}")
        print(f"Author: Waqas Niazi")
        print(f"\n⏳ Generating comprehensive research paper...\n")

        if not sections:
            sections = [
                "Abstract",
                "Introduction",
                "Literature Review",
                "Methodology",
                "Results and Discussion",
                "Conclusion",
                "References"
            ]

        paper = {
            "title": topic,
            "author": "Waqas Niazi",
            "date": datetime.now().strftime("%B %d, %Y"),
            "sections": {}
        }

        # Generate each section
        for i, section in enumerate(sections, 1):
            print(f"[{i}/{len(sections)}] Writing: {section}...")

            if section.lower() == "abstract":
                prompt = f"""Write a comprehensive academic abstract for a research paper on: {topic}

Include:
- Background and context (2-3 sentences)
- Research objectives
- Methodology overview
- Key findings
- Conclusions and implications

Write 250-300 words in professional academic style."""

            elif section.lower() == "introduction":
                prompt = f"""Write a detailed Introduction section for a research paper on: {topic}

Include:
- Background and significance of the topic
- Current state of the field
- Research gap being addressed
- Research questions/objectives
- Overview of the paper structure

Write 800-1000 words with proper academic tone. Include relevant context and motivation."""

            elif section.lower() == "literature review":
                prompt = f"""Write a comprehensive Literature Review section for a research paper on: {topic}

Include:
- Review of key theories and frameworks
- Previous research findings
- Current trends and developments
- Gaps in existing research
- How this research contributes

Write 1200-1500 words. Organize thematically. Reference major works in the field (use [Author, Year] format)."""

            elif section.lower() == "methodology":
                prompt = f"""Write a detailed Methodology section for a research paper on: {topic}

Include:
- Research design and approach
- Data collection methods
- Analysis techniques
- Validation procedures
- Limitations and considerations

Write 800-1000 words. Be specific and replicable. Explain why each method was chosen."""

            elif section.lower() == "results and discussion" or section.lower() == "results":
                prompt = f"""Write a comprehensive Results and Discussion section for a research paper on: {topic}

Include:
- Key findings presented clearly
- Statistical/analytical results
- Interpretation of findings
- Comparison with previous research
- Implications of results
- Unexpected findings

Write 1500-2000 words. Use subheadings. Reference methodology. Discuss significance."""

            elif section.lower() == "conclusion":
                prompt = f"""Write a strong Conclusion section for a research paper on: {topic}

Include:
- Summary of key findings
- Theoretical and practical implications
- Contributions to the field
- Limitations of the study
- Recommendations for future research

Write 600-800 words. End with impact statement."""

            elif section.lower() == "references":
                prompt = f"""Generate a References section for a research paper on: {topic}

Create 20-30 realistic academic references in APA format including:
- Seminal works in the field
- Recent research (2020-2026)
- Mix of journal articles, books, conference papers
- Authoritative sources

Format each properly in APA 7th edition style."""

            else:
                prompt = f"""Write a detailed {section} section for a research paper on: {topic}

Provide comprehensive, well-researched content appropriate for this section.
Use professional academic writing style.
Write 800-1200 words."""

            content = await self.chat_with_ai(prompt, temperature=0.7)
            paper["sections"][section] = content
            print(f"✅ Completed: {section} ({len(content)} characters)\n")

        # Save the paper
        self.save_research_paper(paper)

        return paper

    def save_research_paper(self, paper: Dict):
        """Save research paper to file"""

        # Create filename
        safe_title = re.sub(r'[^\w\s-]', '', paper['title'])
        safe_title = re.sub(r'[-\s]+', '_', safe_title)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{safe_title}_{timestamp}.md"
        filepath = self.research / filename

        # Write markdown file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {paper['title']}\n\n")
            f.write(f"**Author:** {paper['author']}  \n")
            f.write(f"**Date:** {paper['date']}  \n")
            f.write(
                f"**Generated by:** Waqas Niazi AI Professional v{self.version}\n\n")
            f.write("---\n\n")

            for section, content in paper['sections'].items():
                f.write(f"## {section}\n\n")
                f.write(f"{content}\n\n")
                f.write("---\n\n")

        # Also save as text
        txt_file = filepath.with_suffix('.txt')
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write(f"{paper['title']}\n")
            f.write("=" * len(paper['title']) + "\n\n")
            f.write(f"Author: {paper['author']}\n")
            f.write(f"Date: {paper['date']}\n\n")

            for section, content in paper['sections'].items():
                f.write(f"\n{section.upper()}\n")
                f.write("-" * len(section) + "\n\n")
                f.write(f"{content}\n")

        # Update config
        self.config["total_research_papers"] += 1
        self.config["projects"].append({
            "title": paper['title'],
            "date": paper['date'],
            "file": str(filepath.name),
            "type": "research_paper"
        })
        self.save_config()

        print(f"\n{'='*80}")
        print(f"✅ RESEARCH PAPER SAVED!")
        print(f"{'='*80}")
        print(f"📄 Markdown: {filepath}")
        print(f"📄 Text: {txt_file}")
        print(
            f"📊 Word count: ~{sum(len(c.split()) for c in paper['sections'].values())} words")
        print(f"📁 Location: {self.research}")
        print(f"{'='*80}\n")

    async def write_document(self, doc_type: str, topic: str, length: str = "detailed"):
        """Write professional documents"""

        print(f"\n⏳ Writing {doc_type} on: {topic}...\n")

        prompts = {
            "business_proposal": f"""Write a comprehensive business proposal for: {topic}

Structure:
1. Executive Summary
2. Problem Statement
3. Proposed Solution
4. Implementation Plan
5. Budget and Resources
6. Timeline
7. Expected Outcomes
8. Conclusion

Make it professional, persuasive, and detailed. Include specific metrics and deliverables.""",

            "technical_report": f"""Write a detailed technical report on: {topic}

Include:
- Executive Summary
- Technical Background
- Architecture/Design
- Implementation Details
- Testing and Validation
- Performance Analysis
- Recommendations
- Appendices

Use technical language but remain clear. Include diagrams descriptions where relevant.""",

            "article": f"""Write a professional article on: {topic}

Create engaging, informative content with:
- Compelling introduction
- Well-structured body (3-5 main points)
- Real-world examples
- Expert insights
- Strong conclusion with call-to-action

Write 1500-2000 words. Make it publication-ready.""",

            "essay": f"""Write a comprehensive essay on: {topic}

Include:
- Introduction with thesis statement
- Multiple body paragraphs with evidence
- Critical analysis
- Counterarguments consideration
- Strong conclusion

Write 1200-1500 words in academic style.""",

            "report": f"""Write a professional report on: {topic}

Structure:
- Executive Summary
- Introduction and Context
- Findings and Analysis
- Recommendations
- Conclusion
- Appendices

Make it data-driven and actionable. 2000+ words."""
        }

        prompt = prompts.get(
            doc_type, f"Write a professional {doc_type} on: {topic}\n\nMake it comprehensive, well-structured, and professional. Include all necessary sections.")

        content = await self.chat_with_ai(prompt, temperature=0.7)

        # Save document
        safe_topic = re.sub(r'[^\w\s-]', '', topic)
        safe_topic = re.sub(r'[-\s]+', '_', safe_topic)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{doc_type}_{safe_topic}_{timestamp}.md"
        filepath = self.documents / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {topic}\n\n")
            f.write(f"**Type:** {doc_type.replace('_', ' ').title()}  \n")
            f.write(f"**Author:** Waqas Niazi  \n")
            f.write(f"**Date:** {datetime.now().strftime('%B %d, %Y')}  \n\n")
            f.write("---\n\n")
            f.write(content)

        self.config["total_documents"] += 1
        self.save_config()

        print(f"✅ Document saved: {filepath}")
        print(f"📊 Word count: ~{len(content.split())} words\n")

        return content

    async def deep_research(self, topic: str):
        """Conduct deep research on a topic"""

        print(f"\n🔬 DEEP RESEARCH MODE")
        print(f"Topic: {topic}\n")

        research_areas = [
            ("Overview and Context",
             f"Provide a comprehensive overview of {topic}. Include historical context, current state, and significance."),
            ("Key Concepts and Theories",
             f"Explain the key concepts, theories, and frameworks related to {topic}."),
            ("Current Trends and Developments",
             f"Discuss current trends, recent developments, and emerging patterns in {topic}."),
            ("Challenges and Opportunities",
             f"Analyze the main challenges and opportunities in {topic}."),
            ("Future Outlook",
             f"Provide insights on the future direction and potential impact of {topic}.")
        ]

        research_results = {}

        for i, (area, prompt) in enumerate(research_areas, 1):
            print(f"[{i}/{len(research_areas)}] Researching: {area}...")
            result = await self.chat_with_ai(prompt, temperature=0.6)
            research_results[area] = result
            print(f"✅ Completed\n")

        # Save research
        safe_topic = re.sub(r'[^\w\s-]', '', topic)
        safe_topic = re.sub(r'[-\s]+', '_', safe_topic)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"research_{safe_topic}_{timestamp}.md"
        filepath = self.research / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# Deep Research: {topic}\n\n")
            f.write(f"**Researcher:** Waqas Niazi AI  \n")
            f.write(f"**Date:** {datetime.now().strftime('%B %d, %Y')}  \n\n")
            f.write("---\n\n")

            for area, content in research_results.items():
                f.write(f"## {area}\n\n")
                f.write(f"{content}\n\n")
                f.write("---\n\n")

        print(f"✅ Research saved: {filepath}\n")

        return research_results

    async def interactive_chat(self):
        """Main interactive chat interface"""

        print("\n" + "="*80)
        print(f"🤖 {self.name} v{self.version}")
        print("="*80)
        print(f"\n👤 Welcome, Waqas Niazi!")
        print(f"📊 Documents Created: {self.config['total_documents']}")
        print(f"📝 Research Papers: {self.config['total_research_papers']}")

        if not self.api_key:
            print("\n⚠️  WARNING: No API key detected!")
            print("Set DeepSeek (FREE): $env:DEEPSEEK_API_KEY=\"your-key\"")
            print("Or OpenAI: $env:OPENAI_API_KEY=\"sk-...\"")
            print("\n❌ Cannot proceed without API key for professional features.\n")
            return

        provider = "DeepSeek (FREE)" if self.use_deepseek else "OpenAI GPT-4o"
        print(f"✅ AI: {provider}")
        print(f"📁 Workspace: {self.workspace}")

        print("\n" + "─"*80)
        print("PROFESSIONAL CAPABILITIES:")
        print("─"*80)
        print("""
📝 RESEARCH & WRITING:
   /research <topic>       - Generate full research paper
   /deep <topic>           - Deep research analysis
   /write <type> <topic>   - Write documents (proposal, report, article, essay)

💬 CHAT & ANALYSIS:
   Just type your question  - AI-powered conversation
   /analyze <text>         - Deep analysis
   /summarize <text>       - Professional summary

📊 PROJECT MANAGEMENT:
   /projects               - View all projects
   /workspace              - Open workspace folder
   /stats                  - View statistics

⚙️ SETTINGS:
   /config                 - View configuration
   /help                   - Show all commands
   /exit                   - Exit

Just chat naturally or use commands for specific tasks!
        """)
        print("─"*80)

        while True:
            try:
                user_input = input("\n💬 You: ").strip()

                if not user_input:
                    continue

                # Commands
                if user_input.lower() == '/exit':
                    print(
                        f"\n👋 Goodbye, Waqas! Your workspace: {self.workspace}")
                    break

                elif user_input.lower().startswith('/research '):
                    topic = user_input[10:].strip()
                    if topic:
                        paper = await self.generate_research_paper(topic)
                        print(f"\n📄 Research paper on '{topic}' is ready!")
                    else:
                        print("❌ Usage: /research <topic>")
                    continue

                elif user_input.lower().startswith('/deep '):
                    topic = user_input[6:].strip()
                    if topic:
                        await self.deep_research(topic)
                    else:
                        print("❌ Usage: /deep <topic>")
                    continue

                elif user_input.lower().startswith('/write '):
                    parts = user_input[7:].split(maxsplit=1)
                    if len(parts) == 2:
                        doc_type, topic = parts
                        await self.write_document(doc_type, topic)
                    else:
                        print("❌ Usage: /write <type> <topic>")
                        print(
                            "Types: proposal, report, article, essay, technical_report")
                    continue

                elif user_input.lower() == '/projects':
                    print("\n" + "─"*80)
                    print("YOUR PROJECTS:")
                    print("─"*80)
                    if self.config["projects"]:
                        for i, proj in enumerate(self.config["projects"], 1):
                            print(f"\n{i}. {proj['title']}")
                            print(f"   Type: {proj['type']}")
                            print(f"   Date: {proj['date']}")
                            print(f"   File: {proj['file']}")
                    else:
                        print("No projects yet. Try /research or /write commands!")
                    print("─"*80)
                    continue

                elif user_input.lower() == '/workspace':
                    print(f"\n📁 Workspace: {self.workspace}")
                    print(f"📄 Documents: {self.documents}")
                    print(f"🔬 Research: {self.research}")
                    continue

                elif user_input.lower() == '/stats':
                    print("\n" + "─"*80)
                    print("STATISTICS:")
                    print("─"*80)
                    print(
                        f"📄 Total Documents: {self.config['total_documents']}")
                    print(
                        f"📝 Research Papers: {self.config['total_research_papers']}")
                    print(
                        f"💬 Total Conversations: {len(self.conversation_history)}")
                    print(
                        f"🎯 Citation Style: {self.config['preferences']['citation_style']}")
                    print("─"*80)
                    continue

                elif user_input.lower() == '/config':
                    print("\n" + "─"*80)
                    print("CONFIGURATION:")
                    print("─"*80)
                    print(json.dumps(self.config, indent=2))
                    print("─"*80)
                    continue

                elif user_input.lower() == '/help':
                    print("""
COMMAND REFERENCE:
═════════════════════════════════════════════════════════════════════

RESEARCH & WRITING:
  /research <topic>              Generate complete research paper
  /deep <topic>                  Conduct deep research analysis
  /write <type> <topic>          Write professional document
  
  Document types:
    - proposal                   Business proposal
    - technical_report           Technical documentation
    - report                     General report
    - article                    Publication article
    - essay                      Academic essay

CONVERSATION:
  <any question>                 Chat with AI naturally
  /analyze <text/topic>          Deep analysis
  /summarize <text/topic>        Professional summary

PROJECT MANAGEMENT:
  /projects                      View all created projects
  /workspace                     Show workspace location
  /stats                         View statistics

SYSTEM:
  /config                        View configuration
  /help                          Show this help
  /exit                          Exit application

EXAMPLES:
  /research Artificial Intelligence in Healthcare 2026
  /deep Machine Learning Ethics
  /write proposal Cloud Migration Strategy
  How does quantum computing work?
  Analyze the impact of AI on employment

═════════════════════════════════════════════════════════════════════
                    """)
                    continue

                # Check if user wants research paper (natural language)
                lower_input = user_input.lower()
                if any(phrase in lower_input for phrase in ['research paper', 'write research', 'create research', 'generate research']):
                    # Extract topic
                    topic = user_input
                    for phrase in ['write a research paper on', 'write research paper on', 'create a research paper on',
                                   'create research paper on', 'generate a research paper on', 'generate research paper on',
                                   'write a research paper about', 'research paper on', 'research paper about']:
                        topic = re.sub(r'\b' + phrase + r'\b',
                                       '', topic, flags=re.IGNORECASE).strip()

                    if topic:
                        print(f"\n🔍 Detected research paper request!")
                        print(f"📝 Generating research paper on: {topic}\n")
                        await self.generate_research_paper(topic)
                        continue

                # Regular AI chat
                print(f"\n🤖 {self.name}: ", end="", flush=True)

                try:
                    # Add timeout protection
                    response = await asyncio.wait_for(
                        self.chat_with_ai(user_input),
                        timeout=120.0  # 2 minute timeout
                    )
                    print(response)

                    # Save to history
                    self.conversation_history.append({
                        "user": user_input,
                        "assistant": response,
                        "timestamp": datetime.now().isoformat()
                    })
                except asyncio.TimeoutError:
                    print(
                        "\n⚠️ Request timed out. Please try again or use /research command for papers.")
                except Exception as chat_error:
                    print(f"\n⚠️ Chat error: {chat_error}")
                    print("\n💡 For research papers, use: /research <topic>")

            except KeyboardInterrupt:
                print(f"\n\n👋 Goodbye, Waqas!")
                break
            except EOFError:
                break
            except Exception as e:
                print(f"\n⚠️ Error: {e}")
                print("Try again or type /help for commands")


async def main():
    """Main entry point"""

    ai = WaqasNiaziAIPro()
    await ai.interactive_chat()


if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║              🤖 WAQAS NIAZI AI PROFESSIONAL v2.0.0                        ║
║                                                                           ║
║              Advanced Research & Writing Assistant                       ║
║              Powered by DeepSeek AI (FREE!)                              ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """)

    asyncio.run(main())
