"""
CLI del sistema local de agentes (CrewAI + Ollama).

Uso:
    python cli.py

Comandos especiales:
    /listar      → muestra los empleados registrados
    /nuevo       → crea un empleado manualmente paso a paso
    salir/exit   → termina el programa
"""
import json
import sys
from src.registry import list_agents, create_agent
from src.manager import run_manager_decision, run_with_employee
from src.observability import init_agentops, end_session


def cmd_listar() -> None:
    agents = list_agents()
    if not agents:
        print("  (no hay empleados registrados)")
        return
    print(f"\n  {'NOMBRE':<15} {'ROL':<30} {'GOAL'}")
    print("  " + "-" * 80)
    for a in agents:
        print(f"  {a['nombre']:<15} {a['rol']:<30} {a['goal'][:60]}")
    print()


def cmd_nuevo() -> None:
    print("\nCrear empleado manualmente:")
    nombre = input("  Nombre (slug): ").strip()
    rol = input("  Rol: ").strip()
    goal = input("  Goal: ").strip()
    backstory = input("  Backstory: ").strip()
    try:
        entry = create_agent(nombre, rol, goal, backstory)
        print(f"\n  ✓ Empleado '{entry['nombre']}' creado con id {entry['id']}\n")
    except ValueError as e:
        print(f"\n  Error: {e}\n")


def main() -> None:
    print("=" * 60)
    print("  Sistema local de agentes — CrewAI + Ollama")
    print("  Comandos: /listar  /nuevo  salir")
    print("=" * 60)
    print()

    # Inicializar AgentOps ANTES de crear cualquier Crew
    init_agentops()

    while True:
        try:
            user_input = input("Vos: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nHasta luego.")
            sys.exit(0)

        if not user_input:
            continue

        if user_input.lower() in {"salir", "exit", "q"}:
            print("Hasta luego.")
            break

        if user_input.lower() == "/listar":
            cmd_listar()
            continue

        if user_input.lower() == "/nuevo":
            cmd_nuevo()
            continue

        # --- Flujo principal: gerente decide ---
        print("\n[Gerente] Analizando solicitud...\n")
        try:
            decision = run_manager_decision(user_input)
        except (ValueError, json.JSONDecodeError) as e:
            print(f"\n[Error] El gerente no pudo procesar la solicitud: {e}\n")
            continue

        accion = decision.get("accion", "")
        empleado = decision.get("empleado", "").strip().lower()
        tarea = decision.get("tarea", user_input)

        print(f"\n[Gerente] Acción   : {accion}")
        print(f"[Gerente] Empleado : {empleado}")
        print(f"[Gerente] Tarea    : {tarea}\n")

        # Si el gerente creó uno nuevo, ya estará en el registro (via tool)
        print("[Sistema] Ejecutando tarea...\n")
        try:
            resultado = run_with_employee(empleado, tarea)
        except ValueError as e:
            print(f"\n[Error] {e}\n")
            end_session("Fail")
            continue

        print("\n" + "=" * 60)
        print("RESULTADO:")
        print("=" * 60)
        print(resultado)
        print("=" * 60 + "\n")
        end_session("Success")


if __name__ == "__main__":
    main()
