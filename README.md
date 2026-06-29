# 🦙 LLaMA 3 API Utilities

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Together AI](https://img.shields.io/badge/Together%20AI-6C63FF?style=for-the-badge)
![LLaMA](https://img.shields.io/badge/LLaMA%203-8B-orange?style=for-the-badge)

**A clean, reusable Python wrapper for calling LLaMA 3 (8B) via Together AI's chat completions API.**

</div>

---

## 🎯 What is This?

A minimal, production-ready helper module for interacting with **LLaMA 3 (8B)** through Together AI's API. Used as the backbone across multiple agent projects — handles authentication, request formatting, error handling, and response parsing in one clean function.

## 🚀 Quickstart

```bash
git clone https://github.com/bhavnaa22/llama3-api-utils
cd llama3-api-utils
pip install requests
```

Set your API key:
```python
# In helper.py
TOGETHER_API_KEY = "your_key_here"
```

Use it:
```python
from helper import call_llama

response = call_llama("Explain quantum entanglement in one sentence.")
print(response)
# "Quantum entanglement is when two particles become correlated such that..."
```

## 📖 API Reference

### `call_llama(prompt: str) -> str`

Calls LLaMA 3-8b-chat-hf via Together AI and returns the response text.

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | `str` | The user message to send |
| **Returns** | `str` | Model response text, or error message |

**Default settings:**
- Model: `meta-llama/Llama-3-8b-chat-hf`
- Temperature: `0.7`
- Max tokens: `300`

## 🔧 Customization

```python
# Easy to extend — swap model, tune temperature
payload = {
    "model": "meta-llama/Llama-3-70b-chat-hf",  # Use bigger model
    "temperature": 0.2,                            # More deterministic
    "max_tokens": 1000,                            # Longer responses
}
```

## 📁 Files

```
llama3-api-utils/
├── helper.py       # Main API wrapper
└── README.md
```

## 🔗 Used In

- [⚔️ Duel Agent Simulation](https://github.com/bhavnaa22/duel-agent-simulation)
- [🤺 Together AI Duel Simulator](https://github.com/bhavnaa22/duel-agent-together-ai)
