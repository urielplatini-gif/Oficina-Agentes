"""Tools que el agente gerente puede invocar desde CrewAI."""
import json
from crewai.tools import tool
from src.registry import list_agents, create_agent


@tool("listar_empleados")
def listar_empleados() -> str:
    """
    Lista todos los empleados disponibles en el registro.
    Devuelve JSON con id, nombre, rol y goal de cada uno.
    Usar SIEMPRE antes de crear un empleado nuevo.
    """
    agents = list_agents()
    if not agents:
        return "No hay empleados registrados."
    resumen = [
        {"nombre": a["nombre"], "rol": a["rol"], "goal": a["goal"]}
        for a in agents
    ]
    return json.dumps(resumen, ensure_ascii=False, indent=2)


@tool("crear_empleado")
def crear_empleado(nombre: str, rol: str, goal: str, backstory: str) -> str:
    """
    Crea y registra un nuevo empleado con nombre único, rol, goal y backstory.
    Usar SOLO si ningún empleado existente es adecuado para la tarea.
    Devuelve JSON con los datos del empleado creado.
    """
    try:
        entry = create_agent(nombre, rol, goal, backstory)
        return json.dumps(entry, ensure_ascii=False, indent=2)
    except ValueError as e:
        return str(e)
