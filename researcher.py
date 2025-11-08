# agents/researcher.py
import asyncio
from llm_client import LLMClient

class Researcher:
    def __init__(self, name, bus, retriever, llm=None):
        self.name = name
        self.bus = bus
        self.retriever = retriever
        self.llm = llm or LLMClient()

    async def run_once(self, topic, shared_context):
        # Retrieve candidate documents
        docs = self.retriever.retrieve(topic, top_k=6)
        # build a prompt to synthesize an initial draft / hypothesis
        prompt = f"""You are Researcher. Topic: {topic}
Use sources: {', '.join([d.get('meta','').get('title','') if d.get('meta') else 'src' for d in docs])}
Produce: title, abstract (2-3 sentences), and 2-3 key claims + short evidence picks.
"""
        response = await self.llm.generate(prompt)
        # produce message to others
        draft = {
            "sender": self.name,
            "type": "draft",
            "content": response,
            "sources": docs
        }
        await self.bus.broadcast(["Reviewer", "FactChecker", "Editor"], draft)
        return draft
