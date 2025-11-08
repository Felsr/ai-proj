# memory_store.py
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
from typing import List, Dict, Any

class MemoryStore:
    def __init__(self, embed_model_name="all-MiniLM-L6-v2", dim=384):
        self.embed_model = SentenceTransformer(embed_model_name)
        self.dim = dim
        self.index = faiss.IndexFlatL2(self.dim)
        self.metadata = []

    def add(self, text: str, meta: Dict[str, Any] = None):
        """Add text and metadata to FAISS index"""
        vec = self.embed_model.encode([text])[0].astype("float32")
        self.index.add(np.array([vec]))
        self.metadata.append({"text": text, **(meta or {})})

    def search(self, query: str, top_k=5):
        """Safely search with fallback for empty index"""
        if self.index.ntotal == 0 or len(self.metadata) == 0:
            print("[yellow]MemoryStore empty — returning no results.[/yellow]")
            return []

        qv = self.embed_model.encode([query])[0].astype("float32")
        D, I = self.index.search(np.array([qv]), top_k)
        results = []
        for idx in I[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])
        return results
