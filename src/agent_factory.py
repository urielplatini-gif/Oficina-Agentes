"""Construye instancias crewai.Agent a partir del registry."""
from crewai import Agent
from src.llm_config import get_ollama_llm
from src.registry import get_agent_by_nombre


def build_agent_from_registry(nombre: str) -> Agent:
    """
    Busca el empleado en registry.json y devuelve un Agent de CrewAI listo para usar.
    Lanza ValueError si no existe.
    """
    data = get_agent_by_nombre(nombre)
    if not data:
        raise ValueError(
            f"Empleado '{nombre}' no encontrado en registry.json. "
            "Usá listar_empleados() para ver los disponibles."
        )
    return Agent(
        role=data["rol"],
        goal=data["goal"],
        backstory=data["backstory"],
        llm=get_ollama_llm(),
        verbose=True,
        allow_delegation=False,
    )
