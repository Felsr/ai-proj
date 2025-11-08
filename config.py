# config.py
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_BACKEND = os.getenv("LLM_BACKEND", "openai")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "6"))
CONVERGENCE_THRESHOLD = float(os.getenv("CONVERGENCE_THRESHOLD", "0.85"))
PORT = int(os.getenv("PORT", "8000"))
