"""Integración con AgentOps para monitoreo visual de sesiones."""
import os
from dotenv import load_dotenv

load_dotenv()

_initialized = False


def init_agentops() -> bool:
    """
    Inicializa AgentOps si hay API key configurada.
    Devuelve True si se inicializó, False si se omite (modo sin monitoreo).
    AgentOps debe iniciarse ANTES de crear cualquier Crew.
    """
    global _initialized
    if _initialized:
        return True

    api_key = os.getenv("AGENTOPS_API_KEY", "")
    if not api_key or api_key == "TU_API_KEY_AQUI":
        print("[AgentOps] Sin API key configurada — corriendo sin monitoreo web.")
        print("[AgentOps] Para activarlo: edita .env y pone tu clave de https://app.agentops.ai\n")
        return False

    try:
        import agentops
        agentops.init(api_key=api_key, skip_auto_end_session=True)
        _initialized = True
        print(f"[AgentOps] Monitoreo activo. Dashboard: https://app.agentops.ai\n")
        return True
    except ImportError:
        print("[AgentOps] Paquete no instalado. Corre: pip install agentops\n")
        return False
    except Exception as e:
        print(f"[AgentOps] No se pudo inicializar: {e}\n")
        return False


def end_session(status: str = "Success") -> None:
    """Cierra la sesión AgentOps al terminar una tarea. status: Success | Fail"""
    global _initialized
    if not _initialized:
        return
    try:
        import agentops
        agentops.end_session(status)
    except Exception:
        pass
