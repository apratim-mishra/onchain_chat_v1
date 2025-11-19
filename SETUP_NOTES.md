# AgentKit Setup with Kimi (Moonshot AI) Support

## ✅ Changes Made

### 1. Updated `initialize_agent.py`
- ✅ Added `import os` for environment variable access
- ✅ Created `get_llm()` function with intelligent fallback logic
- ✅ **Primary LLM**: Kimi (kimi-k2-turbo-preview) via Moonshot AI
- ✅ **Fallback LLM**: OpenAI GPT-4o-mini
- ✅ Added visual indicators showing which LLM is being used

### 2. Updated `pyproject.toml`
- ✅ Added `openai = "^1.0.0"` dependency

### 3. Environment Variables Required

Your `.env` file should contain:

```bash
# CDP Credentials (Required)
CDP_API_KEY_ID=your_cdp_key_id
CDP_API_KEY_SECRET=your_cdp_secret
CDP_WALLET_SECRET=your_wallet_secret

# LLM API Keys (At least one required)
MOONSHOT_API_KEY=your_kimi_api_key_here    # Primary - Kimi AI
OPENAI_API_KEY=your_openai_key_here        # Fallback - OpenAI

# Network (Optional)
NETWORK_ID=base-sepolia
```

## 🚀 How It Works

### LLM Selection Logic

1. **Check for MOONSHOT_API_KEY**
   - If found → Use Kimi (kimi-k2-turbo-preview)
   - Print: 🌙 Using Kimi (Moonshot AI) - kimi-k2-turbo-preview

2. **Check for OPENAI_API_KEY** (if Moonshot not available)
   - If found → Use OpenAI (gpt-4o-mini)
   - Print: 🤖 Using OpenAI GPT-4o-mini (fallback)

3. **No API keys found**
   - Raise error with helpful message

### Kimi API Configuration
- **Model**: `kimi-k2-turbo-preview`
- **Base URL**: `https://api.moonshot.ai/v1`
- **Temperature**: 0.6 (balanced creativity)

### OpenAI Configuration
- **Model**: `gpt-4o-mini`
- **Temperature**: 0.7 (slightly more creative)

## 📦 Installation Steps

```bash
# 1. Navigate to project
cd /Users/Apratim1/Downloads/coding/onchain-agent

# 2. Update dependencies
poetry install

# 3. Verify .env file has both API keys
cat .env

# 4. Run the agent
poetry run python chatbot.py
```

## 🔍 Testing

When you run the agent, you'll see which LLM is being used:

```bash
Starting Agent...
🌙 Using Kimi (Moonshot AI) - kimi-k2-turbo-preview  # ← Shows active LLM
Wallet data saved to wallet_data_base_sepolia.txt

Welcome to the CDP Agent Chatbot!
Type 'exit' to quit the chat.

Available modes:
1. chat    - Interactive chat mode
2. auto    - Autonomous action mode
```

## 💡 Benefits

✅ **Flexibility**: Automatically uses best available API
✅ **Fallback**: Never fails if one API is down
✅ **Cost-Effective**: Use cheaper Kimi API as primary
✅ **Transparency**: Clear indication of which LLM is active
✅ **Easy Switching**: Just change .env to switch LLMs

## 🐛 Troubleshooting

### If agent fails to start:
1. Check both API keys are in `.env`
2. Verify keys are valid (no extra spaces)
3. Run: `poetry install` to update dependencies

### If using wrong LLM:
- Remove unwanted API key from `.env`
- Priority: MOONSHOT_API_KEY > OPENAI_API_KEY

### If API errors occur:
- Check API key validity
- Verify account has credits/quota
- Test API key directly using curl/postman

## 📝 Notes

- Both `langchain-openai` and Kimi API use OpenAI-compatible format
- No code changes needed to switch between APIs
- Agent tools and blockchain functionality work identically with both LLMs
- Temperature can be adjusted in `initialize_agent.py` `get_llm()` function

