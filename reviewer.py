# agents/reviewer.py
from llm_client import LLMClient
import asyncio

class Reviewer:
    def __init__(self, name, bus, llm=None):
        self.name = name
        self.bus = bus
        self.llm = llm or LLMClient()

    async def review(self, draft):
        prompt = f"""You are Reviewer. Critique the following draft for: logical consistency, missing citations, methodological gaps, clarity. Draft:
{draft['content']}
Return bullet points of issues and suggested fixes.
"""
        resp = await self.llm.generate(prompt)
        message = {"sender": self.name, "type":"review", "content": resp, "ref": draft}
        await self.bus.send("Editor", message)
        return message
