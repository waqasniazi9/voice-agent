"""
Custom Local Agent - No API Required
Demonstrates: Creating agents without external LLM APIs, custom logic
This example works offline using rule-based behavior
"""
import asyncio
from typing import Any, Dict, List
from dataclasses import dataclass


@dataclass
class Task:
    """Represents a task for the agent"""
    description: str
    priority: str = "medium"
    status: str = "pending"


class CustomTaskManagerAgent:
    """
    A custom agent that manages tasks without requiring external APIs.
    Demonstrates: Custom agent logic, state management, autonomous behavior
    """

    def __init__(self, name: str):
        self.name = name
        self.tasks: List[Task] = []
        self.completed_count = 0

    def add_task(self, description: str, priority: str = "medium") -> str:
        """Add a new task"""
        task = Task(description=description, priority=priority)
        self.tasks.append(task)
        return f"✅ Task added: '{description}' (Priority: {priority})"

    def list_tasks(self) -> str:
        """List all current tasks"""
        if not self.tasks:
            return "📋 No tasks currently."

        output = [f"\n📋 Current Tasks ({len(self.tasks)} total):"]
        for i, task in enumerate(self.tasks, 1):
            status_icon = "✓" if task.status == "completed" else "○"
            priority_icon = {"high": "🔴", "medium": "🟡",
                             "low": "🟢"}.get(task.priority, "⚪")
            output.append(
                f"  {status_icon} {i}. {task.description} {priority_icon}")

        return "\n".join(output)

    def complete_task(self, task_number: int) -> str:
        """Mark a task as completed"""
        if 0 < task_number <= len(self.tasks):
            task = self.tasks[task_number - 1]
            if task.status == "completed":
                return f"⚠️  Task {task_number} is already completed."
            task.status = "completed"
            self.completed_count += 1
            return f"✅ Completed: '{task.description}'"
        return f"❌ Task {task_number} not found."

    def get_statistics(self) -> str:
        """Get task statistics"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.status == "completed")
        pending = total - completed

        by_priority = {"high": 0, "medium": 0, "low": 0}
        for task in self.tasks:
            if task.status == "pending":
                by_priority[task.priority] = by_priority.get(
                    task.priority, 0) + 1

        output = [
            "\n📊 Task Statistics:",
            f"  Total: {total}",
            f"  Completed: {completed}",
            f"  Pending: {pending}",
            "\n  Pending by Priority:",
            f"    🔴 High: {by_priority['high']}",
            f"    🟡 Medium: {by_priority['medium']}",
            f"    🟢 Low: {by_priority['low']}"
        ]
        return "\n".join(output)

    def suggest_next_task(self) -> str:
        """Autonomously suggest which task to work on next"""
        pending = [t for t in self.tasks if t.status == "pending"]
        if not pending:
            return "🎉 All tasks completed! Great job!"

        # Prioritize: high > medium > low
        priority_order = {"high": 3, "medium": 2, "low": 1}
        next_task = max(
            pending, key=lambda t: priority_order.get(t.priority, 0))
        task_num = self.tasks.index(next_task) + 1

        return f"💡 Suggestion: Work on task #{task_num} - '{next_task.description}' (Priority: {next_task.priority})"

    async def run_interactive(self):
        """Run an interactive session with the agent"""
        print("\n" + "="*70)
        print(f"🤖 {self.name} - Custom Task Manager Agent")
        print("="*70)
        print("\nThis is a LOCAL agent - no API key required!")
        print("It demonstrates custom agent logic and autonomous behavior.\n")

        commands = {
            "1": ("Add a task", self._add_task_interactive),
            "2": ("List all tasks", lambda: print(self.list_tasks())),
            "3": ("Complete a task", self._complete_task_interactive),
            "4": ("Get statistics", lambda: print(self.get_statistics())),
            "5": ("Get suggestion", lambda: print(self.suggest_next_task())),
            "6": ("Demo mode", self._run_demo),
            "0": ("Exit", None)
        }

        while True:
            print("\n" + "-"*70)
            print("Available Commands:")
            for key, (desc, _) in commands.items():
                print(f"  {key}. {desc}")

            choice = input("\nEnter choice: ").strip()

            if choice == "0":
                print("\n👋 Goodbye!")
                break

            if choice in commands:
                _, action = commands[choice]
                if action:
                    if asyncio.iscoroutinefunction(action):
                        await action()
                    else:
                        action()
            else:
                print("❌ Invalid choice. Try again.")

    def _add_task_interactive(self):
        """Interactive task addition"""
        description = input("Task description: ").strip()
        if not description:
            print("❌ Description cannot be empty.")
            return

        print("\nPriority: 1=High, 2=Medium, 3=Low")
        priority_choice = input("Enter priority (default=Medium): ").strip()
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_choice, "medium")

        print(self.add_task(description, priority))

    def _complete_task_interactive(self):
        """Interactive task completion"""
        print(self.list_tasks())
        task_num = input("\nEnter task number to complete: ").strip()
        if task_num.isdigit():
            print(self.complete_task(int(task_num)))
        else:
            print("❌ Please enter a valid task number.")

    async def _run_demo(self):
        """Run a demonstration of agent capabilities"""
        print("\n" + "="*70)
        print("🎬 DEMO MODE - Automated Agent Demonstration")
        print("="*70)

        demo_tasks = [
            ("Review project documentation", "high"),
            ("Update dependencies", "medium"),
            ("Write unit tests", "high"),
            ("Refactor old code", "low"),
            ("Fix bug #123", "high"),
        ]

        print("\n1️⃣  Adding sample tasks...")
        await asyncio.sleep(1)
        for desc, priority in demo_tasks:
            print(f"   {self.add_task(desc, priority)}")
            await asyncio.sleep(0.5)

        print("\n2️⃣  Listing tasks...")
        await asyncio.sleep(1)
        print(self.list_tasks())

        print("\n3️⃣  Agent suggests next task...")
        await asyncio.sleep(1)
        print(self.suggest_next_task())

        print("\n4️⃣  Completing high priority tasks...")
        await asyncio.sleep(1)
        high_priority_tasks = [i+1 for i, t in enumerate(self.tasks)
                               if t.priority == "high" and t.status == "pending"]
        for task_num in high_priority_tasks[:2]:
            print(f"   {self.complete_task(task_num)}")
            await asyncio.sleep(0.5)

        print("\n5️⃣  Final statistics...")
        await asyncio.sleep(1)
        print(self.get_statistics())

        print("\n" + "="*70)
        print("✅ Demo complete! The agent can manage tasks autonomously.")
        print("="*70)


async def main():
    """Main entry point"""
    agent = CustomTaskManagerAgent(name="TaskMaster-3000")

    # Show demo or interactive mode
    print("\nChoose mode:")
    print("  1. Interactive mode")
    print("  2. Demo mode (automated)")

    choice = input("\nEnter choice (default=1): ").strip()

    if choice == "2":
        await agent._run_demo()
    else:
        await agent.run_interactive()


if __name__ == "__main__":
    asyncio.run(main())
