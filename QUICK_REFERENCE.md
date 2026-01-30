# 🚀 Quick Reference - Waqas AI Ultimate v5.0

## Setup (30 seconds)

```powershell
$env:DEEPSEEK_API_KEY="sk-your-deepseek-key-here"
python waqas_ai_ultimate.py
```

## Main Menu Options

### 🎯 Agent Modes (1-6)

| # | Mode | Use For |
|---|------|---------|
| 1 | 🔬 Research Assistant | Deep research with reasoning shown |
| 2 | ✍️ Content Writer | Professional writing with planning |
| 3 | 📊 Data Analyst | Statistical analysis with insights |
| 4 | 💻 Senior Developer | Code generation with architecture |
| 5 | 👥 Research Team | Multi-agent collaboration |
| 6 | 📝 Research Paper | 10,000+ word comprehensive papers |

### 🤖 Agentic Features (7-11)

| # | Feature | What It Does |
|---|---------|--------------|
| 7 | 🎯 Goal-Based Planning | Autonomously breaks down complex goals |
| 8 | 🧠 Memory Viewer | Explore short/long-term agent memories |
| 9 | 📚 Learning Insights | View performance metrics & adaptation |
| 10 | 🤖 Autonomous Mode | Toggle full autonomy vs human approval |
| 11 | 🛡️ Safety Controls | Configure guardrails & restrictions |

### ⚙️ System (12-14)

| # | Option | Purpose |
|---|--------|---------|
| 12 | ⚙️ Settings | Configure citation style, modes, stats |
| 13 | 📋 View History | See past conversations |
| 14 | ❌ Exit | Close application |

## Key Agentic Capabilities

### 🧠 Memory System

- **Short-term**: Last 50 interactions (current session)
- **Long-term**: Persistent across sessions
- **Episodic**: Past experiences & outcomes
- **Working**: Active task context

### 📚 Learning & Adaptation

- Tracks success/failure rates
- Learns from feedback (1-5 ratings)
- Adapts strategies over time
- Shows improvement trends

### 🎯 Goal-Oriented Planning

- Breaks goals into subtasks
- Prioritizes (1-5 scale)
- Tracks execution status
- Requests approval when needed

### 🔍 Advanced Reasoning

**Chain-of-Thought (CoT)**:

```
📋 PLAN → 🎯 KEY POINTS → ✍️ STYLE → 📝 DRAFT → 🔍 REVIEW
```

**ReAct (Reason + Act)**:

```
💭 THOUGHT → 🎯 ACTION → 📊 OBSERVATION → ✨ OUTPUT
```

### 🛡️ Safety Features

- Forbidden action patterns
- Human approval gates
- Self-reflection quality checks
- Configurable guardrails

## Quick Workflows

### Research Project

```
1. Option 7 (Goal Planning)
2. Enter: "Research quantum computing applications"
3. Review decomposed plan
4. Approve → Agent executes
5. Provide feedback → Agent learns
```

### Code Generation

```
1. Option 4 (Developer)
2. Enter: "Create Python REST API with auth"
3. Get code with reasoning shown
4. Save when prompted
5. Rate quality → Agent improves
```

### Multi-Agent Collaboration

```
1. Option 5 (Research Team)
2. Enter complex project
3. Watch agents collaborate:
   - Coordinator plans
   - Writer creates content
   - Analyst provides insights
   - Technical adds code
4. Review comprehensive output
```

## Operation Modes

### 🤖 Autonomous Mode

- No approval needed
- Faster execution
- Guardrails still active
- Best for: Routine tasks

### 👤 Human-in-Loop (Default)

- Approve each task
- Full control
- Safer for critical work
- Best for: Important decisions

## Memory Viewer Tips

**Search memories**:

```
Option 8 → 4 (Search) → Enter keywords
```

**Review learning**:

```
Option 8 → 3 (Episodic) → See past outcomes
```

**Check knowledge**:

```
Option 8 → 2 (Long-term) → View persistent learnings
```

## Learning System

### Provide Feedback After Tasks

```
Rating: 1-5 (5 = excellent)
Feedback: Specific comments
→ Agent learns your preferences
```

### Monitor Performance

```
Option 9 (Learning Insights)
- View success rate
- Check quality trends
- See improvements
```

## Safety Configuration

### Add Restrictions

```
Option 11 → 2 (Add Forbidden Action)
Enter: "access_database"
```

### Emergency Disable

```
Option 11 → 1 (Toggle Safety)
```

## Keyboard Shortcuts

- **Ctrl+C**: Interrupt current task
- **Enter** (empty): Skip optional inputs
- **'yes' or 'y'**: Quick approval
- **'no' or 'n'**: Quick rejection

## Common Tasks

| Task | Best Option | Tip |
|------|-------------|-----|
| Research topic | Option 1 or 7 | Use 7 for complex goals |
| Write document | Option 2 | Specify length & style |
| Analyze data | Option 3 | Mention criteria clearly |
| Generate code | Option 4 | Include requirements |
| Complex project | Option 5 | Multi-agent team |
| Academic paper | Option 6 | 10K+ words auto-generated |

## Status Indicators

- ✅ **Success/Approved**
- ❌ **Failed/Rejected**  
- ⚠️ **Warning/Needs Attention**
- 🔄 **In Progress**
- 💭 **Thinking/Reasoning**
- 🤖 **Autonomous Decision**
- 👤 **Approval Requested**

## Tips for Best Results

1. **Be Specific**: Clear goals get better plans
2. **Provide Feedback**: Rate outputs to help agent learn
3. **Review Memory**: Check what agent learned
4. **Start Human-in-Loop**: Build trust before autonomy
5. **Use Teams**: Complex tasks benefit from collaboration

## Troubleshooting

| Issue | Solution |
|-------|----------|
| API Key Error | Set `$env:DEEPSEEK_API_KEY="sk-..."` |
| No Memory | Check `%USERPROFILE%\WaqasNiaziAI\Memory\` |
| Low Quality | Provide feedback to improve |
| Too Fast | Switch to Human-in-Loop mode |
| Too Slow | Enable Autonomous mode |

## File Locations

```
%USERPROFILE%\WaqasNiaziAI\
├── Documents\          # Generated documents
├── Research\          # Research papers
├── Code\             # Generated code
├── Analysis\         # Analysis reports
├── Logs\             # Conversation logs
├── Memory\           # Agent memory files
└── Learning\         # Feedback & metrics
```

## Example Commands

**Goal Planning**:

```
Goal: Create business plan for AI startup
Description: Comprehensive plan with market analysis, financials, strategy
```

**Research**:

```
Task: Explain blockchain technology in detail
```

**Code**:

```
Task: Build Python web scraper for e-commerce with error handling
```

**Analysis**:

```
Task: Compare React vs Vue vs Angular for enterprise apps
```

---

## Quick Stats Display

The main menu shows:

- 📈 Total Tasks Completed
- 🤖 Autonomous Decisions Made
- 👤 Approvals Requested
- 📚 Learning Cycles
- 🧠 Memory Entries

Monitor these to track agent performance!

---

**Pro Tip**: Start with Option 7 (Goal Planning) to see autonomous task decomposition in action! 🚀
