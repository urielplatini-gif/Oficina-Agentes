"""Persistencia de agentes empleados en agents/registry.json."""
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

REGISTRY_PATH = Path(__file__).resolve().parent.parent / "agents" / "registry.json"


def _ensure_registry() -> list[dict]:
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not REGISTRY_PATH.exists():
        REGISTRY_PATH.write_text("[]", encoding="utf-8")
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def _save(agents: list[dict]) -> None:
    REGISTRY_PATH.write_text(
        json.dumps(agents, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def list_agents() -> list[dict]:
    """Devuelve todos los empleados registrados."""
    return _ensure_registry()


def create_agent(nombre: str, rol: str, goal: str, backstory: str) -> dict:
    """
    Registra un nuevo empleado y lo persiste en registry.json.
    Lanza ValueError si ya existe un agente con ese nombre.
    """
    agents = _ensure_registry()
    nombre_norm = nombre.strip().lower()

    if any(a["nombre"] == nombre_norm for a in agents):
        raise ValueError(f"Ya existe un agente con nombre '{nombre_norm}'.")

    entry = {
        "id": str(uuid.uuid4()),
        "nombre": nombre_norm,
        "rol": rol.strip(),
        "goal": goal.strip(),
        "backstory": backstory.strip(),
        "fecha_creacion": datetime.now(timezone.utc).isoformat(),
    }
    agents.append(entry)
    _save(agents)
    return entry


def get_agent_by_nombre(nombre: str) -> Optional[dict]:
    """Busca un empleado por nombre (insensible a mayúsculas)."""
    nombre_norm = nombre.strip().lower()
    for a in list_agents():
        if a["nombre"] == nombre_norm:
            return a
    return None


def delete_agent(nombre: str) -> bool:
    """Elimina un empleado del registro. Devuelve True si lo encontró."""
    agents = _ensure_registry()
    nombre_norm = nombre.strip().lower()
    nuevos = [a for a in agents if a["nombre"] != nombre_norm]
    if len(nuevos) == len(agents):
        return False
    _save(nuevos)
    return True
