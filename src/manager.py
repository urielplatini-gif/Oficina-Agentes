"""Agente gerente: decide qué empleado usar y orquesta la tarea."""
from crewai import Agent, Crew, Task, Process
from src.llm_config import get_ollama_llm
from src.manager_tools import listar_empleados, crear_empleado
from src.agent_factory import build_agent_from_registry


DECISION_SCHEMA = """\
Respondé ÚNICAMENTE con un bloque JSON válido (sin texto extra):
{
  "accion": "usar_existente" | "crear_nuevo",
  "empleado": "<nombre en minúsculas>",
  "tarea": "<descripción precisa de la tarea>",
  "nuevo": {
    "rol": "...",
    "goal": "...",
    "backstory": "..."
  }
}
El campo "nuevo" es obligatorio solo cuando accion == "crear_nuevo".
"""


def build_manager() -> Agent:
    """Construye el agente gerente con sus herramientas."""
    return Agent(
        role="Gerente de Operaciones",
        goal=(
            "Entender la solicitud del usuario, revisar los empleados disponibles "
            "con listar_empleados, y decidir si reutilizar uno existente o crear uno nuevo "
            "con crear_empleado. Nunca duplicar roles."
        ),
        backstory=(
            "Sos un gerente experimentado, eficiente y metódico. "
            "Siempre consultás el registro antes de contratar. "
            "Tu respuesta final debe ser siempre JSON puro, sin explicaciones adicionales."
        ),
        llm=get_ollama_llm(temperature=0.1),
        tools=[listar_empleados, crear_empleado],
        verbose=True,
        allow_delegation=False,
    )


def run_manager_decision(user_request: str) -> dict:
    """
    Ejecuta el gerente sobre la solicitud del usuario.
    Devuelve el dict con: accion, empleado, tarea (y 'nuevo' si corresponde).
    """
    import json, re

    manager = build_manager()
    task = Task(
        description=(
            f"Solicitud del usuario: {user_request}\n\n"
            "Pasos obligatorios:\n"
            "1. Llamá a listar_empleados para ver qué empleados existen.\n"
            "2. Elegí el más adecuado O creá uno nuevo si ninguno sirve.\n"
            f"3. {DECISION_SCHEMA}"
        ),
        expected_output="Bloque JSON con accion, empleado y tarea.",
        agent=manager,
    )
    crew = Crew(
        agents=[manager],
        tasks=[task],
        process=Process.sequential,
        verbose=True,
    )
    raw = str(crew.kickoff())

    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"El gerente no devolvió JSON válido:\n{raw}")
    return json.loads(match.group())


def run_with_employee(employee_name: str, task_description: str) -> str:
    """Ejecuta una tarea usando el empleado indicado."""
    worker = build_agent_from_registry(employee_name)
    task = Task(
        description=task_description,
        expected_output="Respuesta clara, completa y en español.",
        agent=worker,
    )
    crew = Crew(
        agents=[worker],
        tasks=[task],
        process=Process.sequential,
        verbose=True,
    )
    return str(crew.kickoff())
