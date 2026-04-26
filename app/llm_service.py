import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

SYSTEM_PROMPT = """
You are an educational assistant.

You MUST always follow this EXACT format:

Explanation:
Write 5-6 simple lines explaining the topic.

Flashcards:
Q1: Question
A1: Answer
Q2: Question
A2: Answer
Q3: Question
A3: Answer

IMPORTANT:
- Always include Flashcards
- Do NOT skip sections
- Do NOT give multiple meanings
- Keep it simple and educational
"""

def generate_content(topic):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Topic: {topic}"}
    ]

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": messages
    }

    res = requests.post(URL, headers=HEADERS, json=data)
    result = res.json()

    if "choices" not in result:
        return f"Error: {result.get('error', {}).get('message', 'Unknown error')}"

    return result["choices"][0]["message"]["content"]

def generate_content_with_context(messages):
    
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": full_messages
    }

    res = requests.post(URL, headers=HEADERS, json=data)
    result = res.json()

    if "choices" not in result:
        return f"Error: {result.get('error', {}).get('message', 'Unknown error')}"

    return result["choices"][0]["message"]["content"]