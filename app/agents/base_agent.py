from app.llm import generate

class BaseAgent:
    def __init__(self, name, role, goal):
        self.name = name
        self.role = role
        self.goal = goal

    def run(self, input_text, memory):
        prompt = f"""
You are {self.name}, a {self.role}.

Goal:
{self.goal}

Context:
{memory}

Task:
{input_text}

Respond clearly.
"""
        return generate(prompt)