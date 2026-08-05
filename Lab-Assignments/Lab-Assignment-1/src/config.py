import os
from pathlib import Path

from dotenv import load_dotenv

# Apply LiteLLM patch BEFORE CrewAI starts using the LLM
from . import litellm_patch

from crewai import LLM


# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# .env location
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(ENV_FILE)


# Get Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError(
        f"GROQ_API_KEY not found in {ENV_FILE}"
    )


# Groq LLM
llm = LLM(
    model="groq/qwen/qwen3.6-27b",
    temperature=0.2,
)