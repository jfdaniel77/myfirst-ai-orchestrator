import requests

OLLAMA_URL = "http://ollama:11434/api/generate"

def ask_llm(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

# Agents
def planner(task):
    return ask_llm(f"Break this task into steps:\n{task}")

def researcher(plan):
    return ask_llm(f"Research and expand on:\n{plan}")

def writer(research):
    return ask_llm(f"Write a clear output based on:\n{research}")

def reviewer(draft):
    return ask_llm(f"Improve and refine this:\n{draft}")

# Flow
task = "Explain how to build a drone delivery system"

plan = planner(task)
research = researcher(plan)
draft = writer(research)
final = reviewer(draft)

print("\n=== FINAL OUTPUT ===\n")
print(final)
