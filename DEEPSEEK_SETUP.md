# DeepSeek API Setup Guide

## ✅ Your AI Assistant Now Uses DeepSeek

The Waqas Niazi AI Ultimate has been configured to use DeepSeek's powerful AI models instead of OpenAI.

## 🚀 Quick Setup (3 Steps)

### Step 1: Get Your DeepSeek API Key

1. Go to: <https://platform.deepseek.com/api_keys>
2. Sign in with your DeepSeek account
3. Create a new API key or copy your existing one
4. It should look like: `sk-xxxxxxxxxxxxxxxxxxxxxxxxxx`

### Step 2: Set the API Key

**PowerShell:**

```powershell
$env:DEEPSEEK_API_KEY="sk-your-deepseek-key-here"
```

**CMD:**

```cmd
set DEEPSEEK_API_KEY=sk-your-deepseek-key-here
```

**Or set it permanently (recommended):**

PowerShell (as Administrator):

```powershell
[System.Environment]::SetEnvironmentVariable('DEEPSEEK_API_KEY', 'sk-your-key-here', 'User')
```

### Step 3: Run the Application

```powershell
cd C:\Users\OTS\Downloads\autogen-main\autogen-main\python
python waqas_ai_ultimate.py
```

## 🎯 What's Changed?

- ✅ Using **DeepSeek Chat** model (deepseek-chat)
- ✅ Connected to DeepSeek API endpoint
- ✅ Cost-effective alternative to OpenAI
- ✅ Same powerful features, different AI backend

## 💡 DeepSeek Models Available

The system now uses:

- **deepseek-chat**: General purpose chat and reasoning
- Optimized for research, writing, analysis, and coding

## 🔧 Verify It's Working

After running the app, you should see:

```
✅ Connected to DeepSeek API
🚀 Mode: Ultimate Agent System - AutoGen Powered
```

## ⚠️ Troubleshooting

### Issue: "DEEPSEEK_API_KEY not set"

**Fix:** Make sure you set the environment variable before running

### Issue: API Key Invalid

**Fix:**

- Check your key at <https://platform.deepseek.com/api_keys>
- Ensure you copied the complete key (starts with sk-)
- Verify your DeepSeek subscription is active

### Issue: Rate Limits

**Fix:**

- Check your DeepSeek plan limits
- Wait a moment between requests
- Upgrade your subscription if needed

## 📊 Cost Comparison

DeepSeek is typically more cost-effective:

- Lower per-token pricing
- Competitive with GPT-4 performance
- Good for high-volume usage

## 🎓 Full Features Still Available

All features work exactly the same:

- 🔬 Research Assistant
- ✍️ Content Writer
- 📊 Data Analyst
- 💻 Senior Developer
- 👥 Multi-Agent Team
- 📝 Research Papers

## 🔄 Want to Switch Back to OpenAI?

If you want to use OpenAI instead:

1. Set `OPENAI_API_KEY` environment variable
2. Change line 73 in waqas_ai_ultimate.py:
   - Model: `"gpt-4o"` or `"gpt-4"`
   - Remove or comment out: `base_url="https://api.deepseek.com"`

## 📚 Resources

- DeepSeek Platform: <https://platform.deepseek.com>
- API Documentation: <https://platform.deepseek.com/docs>
- Pricing: <https://platform.deepseek.com/pricing>

---

**Ready to use!** 🚀

Set your API key and run:

```powershell
$env:DEEPSEEK_API_KEY="your-key-here"
python waqas_ai_ultimate.py
```
