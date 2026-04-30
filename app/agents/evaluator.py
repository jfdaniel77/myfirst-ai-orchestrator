from app.llm import generate

class Evaluator:
    def run(self, state):
        output = state.get("draft", "")

        prompt = f"""
Score this from 1-10:

{output}

Return only number.
"""
        score = int(generate(prompt).strip()[:1])

        return {"pass": score >= 7}