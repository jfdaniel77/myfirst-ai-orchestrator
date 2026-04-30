from app.agents.planner import Planner
from app.agents.researcher import ResearchAgent
from app.agents.writer import Writer
from app.agents.evaluator import Evaluator

def run_pipeline(task):
    planner = Planner()
    researcher = ResearchAgent()
    writer = Writer()
    evaluator = Evaluator()

    state = {}

    state["plan"] = planner.run(task, "")
    state["research"] = researcher.run(state["plan"], "")

    retry = 0

    while True:
        state["draft"] = writer.run(state["research"], "")
        result = evaluator.run(state)

        if result["pass"]:
            break

        retry += 1
        if retry > 2:
            break

    return {"final": state["draft"], "retries": retry}