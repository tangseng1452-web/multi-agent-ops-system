
from fastapi import FastAPI
from pydantic import BaseModel
from workflow import MultiAgentWorkflow

app = FastAPI(
    title="Multi-Agent Operations System"
)

workflow = MultiAgentWorkflow()


class TaskRequest(BaseModel):
    task: str


@app.get("/")
def root():
    return {
        "message": "Multi-Agent System Running"
    }


@app.post("/run")
def run_agents(request: TaskRequest):

    result = workflow.run(request.task)

    return {
        "status": "success",
        "result": result
    }
