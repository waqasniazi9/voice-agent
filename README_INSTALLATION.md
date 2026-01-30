# 🚀 Waqas Niazi AI Ultimate - Installation Guide

## Quick Start (3 Steps)

### Step 1: Install Dependencies

Double-click: **`Install_Dependencies.bat`**

- Installs all required Python packages automatically

### Step 2: Set API Key

Get your DeepSeek API key from: <https://platform.deepseek.com/api_keys>

Then run in PowerShell:

```powershell
setx DEEPSEEK_API_KEY "sk-your-actual-key-here"
```

Or you'll be prompted when you first launch the app.

### Step 3: Create Desktop Shortcut

Double-click: **`Create_Desktop_Shortcut.bat`**

- Creates a shortcut on your Desktop

## 🎯 Launch the Application

### Option 1: Desktop Shortcut (Recommended)

After creating the shortcut, just double-click:
**Waqas Niazi AI Ultimate** icon on your Desktop

### Option 2: Direct Launch

Double-click: **`WaqasAI_Ultimate.bat`**

### Option 3: Silent Launch (No Console Window)

Double-click: **`WaqasAI_Ultimate_Silent.vbs`**

## 📋 Files Included

| File | Purpose |
|------|---------|
| `waqas_ai_ultimate.py` | Main application (Python source) |
| `WaqasAI_Ultimate.bat` | Windows launcher with console |
| `WaqasAI_Ultimate_Silent.vbs` | Silent launcher (no console) |
| `Install_Dependencies.bat` | One-click dependency installer |
| `Create_Desktop_Shortcut.bat` | Creates desktop shortcut |
| `waqas_ai_icon.ico` | Application icon |

## 🛠️ System Requirements

- **OS:** Windows 10/11
- **Python:** 3.10 or higher
- **Internet:** Required for DeepSeek API
- **API Key:** DeepSeek account (free tier available)

## 🔧 Troubleshooting

### Python Not Found

Install Python from: <https://www.python.org/downloads/>
✅ Make sure to check "Add Python to PATH" during installation

### API Key Issues

Set permanently:

```powershell
setx DEEPSEEK_API_KEY "your-key-here"
```

Or set for current session:

```powershell
$env:DEEPSEEK_API_KEY="your-key-here"
```

### Import Errors

Re-run: **`Install_Dependencies.bat`**

## 🎨 Features

- ✅ General AI Chat Assistant
- ✅ Research Assistant
- ✅ Content Writer
- ✅ Data Analyst
- ✅ Senior Developer
- ✅ Multi-Agent Teams
- ✅ Research Paper Generation
- ✅ Goal-Based Planning
- ✅ Learning & Memory Systems
- ✅ Safety Guardrails

## 📞 Support

For issues or questions:

- Check error messages in the console
- Verify API key is set correctly
- Ensure all dependencies are installed
- Review logs in: `C:\Users\YourName\WaqasNiaziAI\Logs\`

## 🔐 Security Note

Your API key is stored as an environment variable on your local machine.
Never share your API key or commit it to version control.

---

**Version:** 5.0.0 - Advanced Agentic Edition  
**Powered by:** DeepSeek + AutoGen Framework  
**Author:** Waqas Niazi
