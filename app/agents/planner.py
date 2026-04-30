from .base_agent import BaseAgent

class Planner(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Planner",
            role="Strategic Thinker",
            goal="Break tasks into steps"
        )