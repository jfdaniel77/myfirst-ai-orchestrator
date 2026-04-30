from fastapi import FastAPI
from pydantic import BaseModel
from app.orchestration.pipeline import run_pipeline

app = FastAPI()

class TaskRequest(BaseModel):
    task: str

@app.post("/run")
def run_task(req: TaskRequest):
    result = run_pipeline(req.task)
    return result