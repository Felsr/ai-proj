# orchestrator.py
import asyncio
from message_bus import MessageBus
from retriever import Retriever
from llm_client import LLMClient
from agents.researcher import Researcher
from agents.reviewer import Reviewer
from agents.fact_checker import FactChecker
from agents.editor import Editor
from agents.evaluator import Evaluator
from config import MAX_ITERATIONS, CONVERGENCE_THRESHOLD
from rich import print

class Orchestrator:
    def __init__(self):
        self.bus = MessageBus()
        self.retriever = Retriever()
        self.llm = LLMClient()
        self.researcher = Researcher("Researcher", self.bus, self.retriever, self.llm)
        self.reviewer = Reviewer("Reviewer", self.bus, self.llm)
        self.fact_checker = FactChecker("FactChecker", self.bus, self.retriever, self.llm)
        self.editor = Editor("Editor", self.bus, self.llm)
        self.evaluator = Evaluator("Evaluator", self.bus, self.llm)
        self.iteration = 0
        self.history = []

    async def run(self, topic, seed_docs=None):
        # ✅ Safe default: Ensure retriever has something to index
        if not seed_docs or len(seed_docs) == 0:
            seed_docs = [
                {"text": f"Background information about {topic}.", "meta": {"title": "Auto Seed 1"}},
                {"text": f"Research overview of {topic} applications.", "meta": {"title": "Auto Seed 2"}},
            ]
        self.retriever.ingest_documents(seed_docs)

        draft = await self.researcher.run_once(topic, shared_context={})
        converged = False
        best_draft = draft
        best_score = 0.0

        while self.iteration < MAX_ITERATIONS and not converged:
            self.iteration += 1
            print(f"[bold cyan]Iteration {self.iteration}[/bold cyan]")

            review_msg = await self.reviewer.review(draft)
            fc_msg = await self.fact_checker.check(draft)
            draft = await self.editor.integrate(draft, review_msg["content"], fc_msg["content"])
            score_msg = await self.evaluator.score(draft)
            score = score_msg.get("score", 0.0)
            print(f"[green]Score: {score:.3f}[/green]")

            self.history.append({"iteration": self.iteration, "draft": draft, "score": score})
            if score > best_score:
                best_score = score
                best_draft = draft

            if score >= CONVERGENCE_THRESHOLD:
                converged = True
                print("[bold green]Converged![/bold green]")

        return {
            "converged": converged,
            "best_draft": best_draft,
            "best_score": best_score,
            "history": self.history
        }


if __name__ == "__main__":
    import json
    orch = Orchestrator()

    async def demo():
        result = await orch.run("AI in Disaster Management", seed_docs=None)
        print(json.dumps({"score": result["best_score"], "converged": result["converged"]}, indent=2))

    asyncio.run(demo())
