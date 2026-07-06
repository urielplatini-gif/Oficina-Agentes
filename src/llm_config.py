"""Configuración del LLM local via Ollama (sin costo de API)."""
import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

# Evitar que CrewAI/LiteLLM exija una clave de OpenAI
os.environ.setdefault("OPENAI_API_KEY", "NA")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")


def get_ollama_llm(temperature: float = 0.3) -> LLM:
    """Devuelve una instancia LLM apuntando al servidor Ollama local."""
    return LLM(
        model=f"ollama/{OLLAMA_MODEL}",
        base_url=OLLAMA_BASE_URL,
        api_key="ollama",   # requerido por LiteLLM, Ollama lo ignora
        temperature=temperature,
    )
