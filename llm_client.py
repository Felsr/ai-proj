# llm_client.py
import os
import asyncio
from typing import Dict, Any
from config import LLM_BACKEND, LLM_MODEL, OPENAI_API_KEY

# Basic structure so you can swap backend easily
class LLMClient:
    def __init__(self, backend=LLM_BACKEND, model=LLM_MODEL, api_key=OPENAI_API_KEY):
        self.backend = backend
        self.model = model
        self.api_key = api_key
        # initialize backend-specific clients as needed

    async def generate(self, prompt: str, temperature: float = 0.2, max_tokens: int = 512) -> str:
        # Example OpenAI-compatible HTTP call placeholder using httpx or openai library:
        if self.backend == "openai":
            import httpx
            headers = {"Authorization": f"Bearer {self.api_key}"}
            # Replace with your preferred OpenAI endpoint / client
            # This is a placeholder pattern — adapt to your account and model.
            url = "https://api.openai.com/v1/chat/completions"
            payload = {
                "model": self.model,
                "messages": [{"role":"user","content":prompt}],
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            async with httpx.AsyncClient(timeout=60.0) as client:
                r = await client.post(url, json=payload, headers=headers)
                r.raise_for_status()
                data = r.json()
                # adapt to response structure
                return data["choices"][0]["message"]["content"]
        else:
            # Local stub (for tests / offline): reply with echo
            await asyncio.sleep(0.1)
            return f"[LLM stub reply for prompt: {prompt[:200]}...]"
