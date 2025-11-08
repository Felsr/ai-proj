# agents/fact_checker.py
from llm_client import LLMClient
import asyncio

class FactChecker:
    def __init__(self, name, bus, retriever, llm=None):
        self.name = name
        self.bus = bus
        self.retriever = retriever
        self.llm = llm or LLMClient()

    async def check(self, draft):
        # Extract claims (simplified) and verify via retriever
        prompt = f"""You are FactChecker. Identify verifiable claims in this draft and verify against available sources.
Draft:
{draft['content']}
Return a JSON-like array: [{'{'}"claim": "...", "verifiable": true/false, "evidence": "..."{'}'}, ...]
"""
        resp = await self.llm.generate(prompt)
        message = {"sender": self.name, "type":"fact_check", "content": resp, "ref": draft}
        await self.bus.send("Editor", message)
        return message
