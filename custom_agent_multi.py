"""
Multi-Agent Custom System: Code Review Team
Demonstrates: Multiple specialized agents working together, agent orchestration
"""
import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.tools import AgentTool
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main() -> None:
    # Check for API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Error: OPENAI_API_KEY environment variable not set")
        print("\nSet it with:")
        print('  PowerShell: $env:OPENAI_API_KEY="sk-your-key-here"')
        return

    print("\n" + "="*70)
    print("👥 MULTI-AGENT CODE REVIEW TEAM")
    print("="*70)
    print("\nCreating specialized agents: Security Expert, Performance Analyst, Coordinator")
    print("="*70 + "\n")

    # Initialize shared model client
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o",
        temperature=0.3  # More focused for code review
    )

    # Agent 1: Security Expert
    security_agent = AssistantAgent(
        name="SecurityExpert",
        model_client=model_client,
        system_message="""You are a Security Expert specialized in code security review.
        
        Your responsibilities:
        - Identify potential security vulnerabilities
        - Check for common security issues (SQL injection, XSS, authentication flaws)
        - Recommend security best practices
        - Rate security concerns as: CRITICAL, HIGH, MEDIUM, LOW
        
        Format your response:
        **Security Analysis:**
        - Finding 1: [severity] description
        - Finding 2: [severity] description
        
        **Recommendations:**
        - Specific fixes for each finding""",
        description="Security expert that analyzes code for vulnerabilities",
        model_client_stream=True,
    )

    # Agent 2: Performance Analyst
    performance_agent = AssistantAgent(
        name="PerformanceAnalyst",
        model_client=model_client,
        system_message="""You are a Performance Analyst specialized in code optimization.
        
        Your responsibilities:
        - Identify performance bottlenecks
        - Suggest algorithmic improvements
        - Check for resource usage issues (memory, CPU)
        - Recommend optimization strategies
        
        Format your response:
        **Performance Analysis:**
        - Issue 1: description and impact
        - Issue 2: description and impact
        
        **Optimization Suggestions:**
        - Specific improvements with expected benefits""",
        description="Performance expert that optimizes code efficiency",
        model_client_stream=True,
    )

    # Convert agents to tools
    security_tool = AgentTool(
        security_agent, return_value_as_last_message=True)
    performance_tool = AgentTool(
        performance_agent, return_value_as_last_message=True)

    # Agent 3: Coordinator (uses other agents as tools)
    coordinator_agent = AssistantAgent(
        name="ReviewCoordinator",
        model_client=model_client,
        system_message="""You are a Code Review Coordinator managing a team of experts.
        
        Your workflow:
        1. Analyze the code review request
        2. Consult SecurityExpert for security analysis
        3. Consult PerformanceAnalyst for performance analysis
        4. Synthesize findings into a comprehensive review
        
        Your final report should include:
        - Executive summary
        - Security findings (from SecurityExpert)
        - Performance findings (from PerformanceAnalyst)
        - Overall recommendation (Approve/Request Changes/Reject)
        - Priority action items
        
        Be thorough but concise.""",
        tools=[security_tool, performance_tool],
        model_client_stream=True,
        max_tool_iterations=5,  # Allow multiple expert consultations
    )

    # Example code to review
    code_sample = """
def process_user_data(user_id, data):
    # Connect to database
    conn = db.connect()
    cursor = conn.cursor()
    
    # Get user information
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    cursor.execute(query)
    user = cursor.fetchone()
    
    # Process data
    results = []
    for item in data:
        # Heavy computation in loop
        result = complex_calculation(item)
        results.append(result)
        
        # Log each iteration
        with open('log.txt', 'a') as f:
            f.write(f"Processed {item}\\n")
    
    return results
"""

    review_request = f"""Please perform a comprehensive code review of this Python function:

```python
{code_sample}
```

Analyze it for security vulnerabilities and performance issues. Provide a complete review with recommendations."""

    print("📋 Code Review Request:")
    print(code_sample)
    print("\n" + "="*70)
    print("🤖 Agents working together to review code...")
    print("="*70 + "\n")

    # Run the coordinator which will use the expert agents
    await Console(coordinator_agent.run_stream(task=review_request))

    # Cleanup
    await model_client.close()

    print("\n" + "="*70)
    print("✅ Code review complete!")
    print("="*70)


if __name__ == "__main__":
    asyncio.run(main())
