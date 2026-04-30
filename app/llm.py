import requests
import os

OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

def generate(prompt):
    res = requests.post(f"{OLLAMA_URL}/api/generate", json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })
    return res.json()["response"]