import requests

# Replace with your Together AI API key
TOGETHER_API_KEY = "your_api_key_here"
LLAMA3_MODEL = "meta-llama/Llama-3-8b-chat-hf"

def call_llama(prompt: str) -> str:
    """Call LLaMA 3 (8B) via Together AI and return the response text."""
    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": LLAMA3_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
        "max_tokens": 300,
    }
    try:
        response = requests.post(
            "https://api.together.xyz/v1/chat/completions",
            headers=headers,
            json=payload,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"❌ API error: {e}"
