# message_bus.py
import asyncio
from typing import Dict, Any, List, Callable
from collections import defaultdict
from asyncio import Queue

class MessageBus:
    def __init__(self):
        self.queues = defaultdict(Queue)  # queue per agent name
        self.listeners = {}  # optionally register callbacks

    async def send(self, recipient: str, message: Dict[str, Any]):
        await self.queues[recipient].put(message)

    async def broadcast(self, recipients: List[str], message: Dict[str, Any]):
        for r in recipients:
            await self.send(r, message)

    async def receive(self, agent_name: str, timeout: float = None):
        try:
            if timeout:
                return await asyncio.wait_for(self.queues[agent_name].get(), timeout=timeout)
            else:
                return await self.queues[agent_name].get()
        except asyncio.TimeoutError:
            return None
