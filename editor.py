# agents/editor.py
from llm_client import LLMClient
import asyncio

class Editor:
    def __init__(self, name, bus, llm=None):
        self.name = name
        self.bus = bus
        self.llm = llm or LLMClient()
        self.latest_draft = None

    async def integrate(self, draft, reviews, fact_checks):
        # Build prompt merging feedback and produce improved draft
        prompt = f"""You are Editor. Improve the draft below by applying reviewer comments and fact-check results.
Draft:
{draft['content']}

Reviewer comments:
{reviews}

Fact-checker:
{fact_checks}

Produce: improved draft (Title, Abstract, Sections), and short change log.
"""
        resp = await self.llm.generate(prompt)
        self.latest_draft = {"sender": self.name, "type": "draft", "content": resp}
        # broadcast updated draft for evaluation
        await self.bus.broadcast(["Evaluator", "Reviewer", "FactChecker"], self.latest_draft)
        return self.latest_draft
