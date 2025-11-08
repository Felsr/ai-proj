# api_server.py
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from orchestrator import Orchestrator
import asyncio

app = FastAPI()
orch = Orchestrator()

class TopicRequest(BaseModel):
    topic: str
    seed_docs: list = None

@app.post("/start")
async def start_run(req: TopicRequest):
    # run orchestrator in background (but here we run and return result for demo)
    result = await orch.run(req.topic, seed_docs=req.seed_docs)
    return {"result": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
