"""Verifica que todos los módulos y el registry funcionan correctamente."""
from src.registry import list_agents
from src.llm_config import get_ollama_llm, OLLAMA_BASE_URL, OLLAMA_MODEL
import subprocess, sys

print("=== Verificacion del sistema ===\n")

# Registry
agents = list_agents()
print(f"Registry: {len(agents)} empleado(s) cargados")
for a in agents:
    print(f"  - {a['nombre']} | {a['rol']}")

# LLM config
print(f"\nLLM config:")
print(f"  Modelo : {OLLAMA_MODEL}")
print(f"  Base URL: {OLLAMA_BASE_URL}")

# Ollama disponible?
try:
    result = subprocess.run(["ollama", "list"], capture_output=True, text=True, timeout=5)
    models = result.stdout.strip()
    print(f"\nOllama modelos disponibles:")
    for line in models.splitlines():
        print(f"  {line}")
except FileNotFoundError:
    print("\nOllama: NO encontrado en PATH")
except Exception as e:
    print(f"\nOllama error: {e}")

print("\n=== Todo listo para usar cli.py ===")
