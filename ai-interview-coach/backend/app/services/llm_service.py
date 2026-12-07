import requests
from app.core.config import settings

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def call_llm(prompt: str):
    headers = {
        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 800,
    }

    response = requests.post(GROQ_URL, headers=headers, json=data)

    if response.status_code != 200:
        raise Exception(f"LLM Error: {response.text}")

    message = response.json()["choices"][0]["message"]
    content = (message.get("content") or "").strip()
    if not content:
        content = (message.get("reasoning") or "").strip()
    if not content:
        raise Exception("LLM returned an empty response")
    return content