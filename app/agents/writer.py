from .base_agent import BaseAgent

class Writer(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Writer",
            role="Content Creator",
            goal="Write clear structured output"
        )