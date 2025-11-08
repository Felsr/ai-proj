# retriever.py
from memory_store import MemoryStore
from typing import List, Dict

class Retriever:
    def __init__(self):
        self.store = MemoryStore()

    def ingest_documents(self, docs: List[Dict]):
        for d in docs:
            self.store.add(d.get("text", ""), meta=d)

    def retrieve(self, query: str, top_k=5):
        return self.store.search(query, top_k=top_k)

    def summarize_sources(self, sources):
        # lightweight combine (could call LLM)
        texts = [s["text"] for s in sources]
        return " ||| ".join(texts)
