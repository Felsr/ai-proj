# agents/evaluator.py
from llm_client import LLMClient
import asyncio
import re

class Evaluator:
    def __init__(self, name, bus, llm=None):
        self.name = name
        self.bus = bus
        self.llm = llm or LLMClient()

    async def score(self, draft):
        prompt = f"""You are Evaluator. Score the draft on a 0-1 scale for: factual accuracy, coherence, clarity. Provide numeric scores and a brief rationale.
Draft:
{draft['content']}
"""
        resp = await self.llm.generate(prompt)
        # parse numbers heuristically
        nums = re.findall(r"([0-1](?:\.\d+)?)", resp)
        # fallback: average
        if nums:
            scores = [float(x) for x in nums[:3]]
            avg = sum(scores)/len(scores)
        else:
            avg = 0.5
        message = {"sender": self.name, "type":"score", "score": avg, "raw": resp, "draft": draft}
        await self.bus.send("Orchestrator", message)
        return message
