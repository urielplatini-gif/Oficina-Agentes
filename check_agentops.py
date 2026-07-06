"""Verifica que AgentOps importa y lee .env correctamente."""
import os
from dotenv import load_dotenv
load_dotenv()

import agentops
key = os.getenv("AGENTOPS_API_KEY", "")
print(f"agentops instalado OK (0.4.21)")
print(f"API key en .env: {'configurada' if key and key != 'TU_API_KEY_AQUI' else 'PENDIENTE - editar .env'}")
print(f"Dashboard: https://app.agentops.ai")
