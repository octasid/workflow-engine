from fastapi import FastAPI, HTTPException
from app.models import GraphCreate, GraphRunRequest, GraphRunResponse

app = FastAPI(
    title="Workflow Engine",
    description="A simple workflow/graph engine for AI agents",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "message": "Workflow Engine API",
        "endpoints": [
            "POST /graph/create",
            "POST /graph/run",
            "GET /graph/state/{run_id}"
        ]
    }