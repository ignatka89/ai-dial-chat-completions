# 🚀 AI Learning Environment Setup Guide

## ✅ Environment Status

Your Python AI learning environment is now ready! Here's what has been set up:

### What's Installed:
- ✅ Python 3.10.12 (compatible with project requirements)
- ✅ Virtual environment (`.venv`) created and configured
- ✅ All required packages installed:
  - `requests==2.28.0` - For HTTP requests
  - `aiohttp==3.13.2` - For async HTTP requests
  - `aidial-client==0.3.0` - DIAL AI client library
- ✅ Project structure verified
- ✅ Python 3.10 compatibility fixes applied

## 🎯 Quick Start

### 1. Activate Virtual Environment

**Bash/Zsh:**
```bash
source .venv/bin/activate
```

**Fish:**
```bash
source .venv/bin/activate.fish
```

**PowerShell:**
```powershell
.venv\Scripts\Activate.ps1
```

You'll know it's activated when you see `(.venv)` in your terminal prompt.

### 2. Set Your API Key

The DIAL API requires an API key. Set it as an environment variable:

```bash
export DIAL_API_KEY='your-api-key-here'
```

**To get your API key:**
1. Connect to EPAM VPN
2. Visit: https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c

**To make it persistent**, add to your `~/.bashrc` or `~/.zshrc`:
```bash
echo 'export DIAL_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Check Your Environment

Run the environment check script:
```bash
python check_environment.py
```

### 4. Run the Application

```bash
python -m task.app
```

## 📚 Learning Path

This project teaches you:

1. **Working with AI APIs** - Learn how to communicate with LLMs
2. **REST Requests** - Make HTTP requests to AI services
3. **Streaming Responses** - Handle real-time streaming data
4. **Async Programming** - Work with async/await patterns
5. **API Response Handling** - Parse and process AI responses

## 🛠️ Project Structure

```
ai-dial-chat-completions/
├── .venv/                    # Virtual environment (don't edit)
├── task/
│   ├── models/              # Data models (✅ Complete)
│   │   ├── role.py          # User/AI roles
│   │   ├── message.py       # Message structure
│   │   └── conversation.py  # Conversation history
│   ├── clients/             # API clients
│   │   ├── base.py          # Base client (✅ Complete)
│   │   ├── client.py        # 🚧 TODO: Implement
│   │   └── custom_client.py # 🚧 TODO: Implement
│   ├── app.py               # 🚧 TODO: Main application
│   └── constants.py         # Configuration
├── requirements.txt          # Dependencies
├── check_environment.py     # Environment checker
└── README.md                # Full documentation
```

## 🧪 Testing Your Setup

### Test 1: Check Environment
```bash
python check_environment.py
```

### Test 2: Test Imports
```bash
python -c "from task.models.role import Role; print('✅ Imports work!')"
```

### Test 3: Check Available Models
```bash
curl https://ai-proxy.lab.epam.com/openai/models
```

## 📖 Next Steps

1. **Read the README.md** - Full project documentation
2. **Complete `task/app.py`** - Implement the main chat loop
3. **Complete `task/clients/client.py`** - Implement API calls
4. **Complete `task/clients/custom_client.py`** - Implement custom client
5. **Test with different prompts** - Try the calculator and troubleshooting scenarios

## 🔧 Troubleshooting

### Virtual Environment Not Activating?
```bash
# Recreate it
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Import Errors?
```bash
# Make sure you're in the virtual environment
which python  # Should show .venv/bin/python
```

### API Key Issues?
```bash
# Check if it's set
echo $DIAL_API_KEY

# Set it if missing
export DIAL_API_KEY='your-key'
```

## 💡 Tips for Learning

1. **Start Simple** - Begin with synchronous requests before async
2. **Use Print Statements** - Debug by printing request/response data
3. **Read Error Messages** - They often tell you exactly what's wrong
4. **Check the Examples** - The README has detailed API examples
5. **Test Incrementally** - Test each function as you write it

## 🎓 Resources

- **Project README**: `README.md` - Complete task description
- **API Documentation**: Check Postman collection `dial-basics.postman_collection.json`
- **Available Models**: https://ai-proxy.lab.epam.com/openai/models

Happy Learning! 🚀

