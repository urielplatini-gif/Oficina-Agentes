# crew-local — Sistema de agentes local (CrewAI + Ollama)

100 % local, sin costo de API.

## Requisitos previos

| Herramienta | Descarga | Notas |
|---|---|---|
| **Python 3.10+** | https://www.python.org/downloads/ | Marcar "Add Python to PATH" |
| **Ollama** | https://ollama.com/download | Instalar y reiniciar terminal |

## Setup rápido (una sola vez)

```powershell
# 1. Abrir PowerShell en esta carpeta
cd "C:\Users\ugarb\Desktop\Nueva carpeta\crew-local"

# 2. Permitir scripts (solo la primera vez)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 3. Ejecutar setup automático
.\setup.ps1
```

El script:
- Crea el venv `.venv`
- Instala `crewai`, `litellm` y dependencias
- Descarga el modelo `llama3.1:8b` (≈4.7 GB)
- Carga 3 empleados de prueba en `agents/registry.json`

## Uso diario

```powershell
# Activar entorno
.\.venv\Scripts\Activate.ps1

# Iniciar CLI
python cli.py
```

### Comandos especiales dentro de la CLI

| Comando | Acción |
|---|---|
| `/listar` | Ver todos los empleados registrados |
| `/nuevo` | Crear un empleado manualmente |
| `salir` | Salir del programa |

### Ejemplo de sesión

```
Vos: Necesito un resumen sobre las ventajas de Python para automatización
[Gerente] → usa empleado: investigador
[Sistema] → ejecutando tarea...
RESULTADO: Python es ampliamente usado en automatización por...

Vos: Redactá un post de blog sobre IA generativa
[Gerente] → usa empleado: redactor
...

Vos: Necesito un analista de datos
[Gerente] → no existe, crea "analista" y lo agrega al registro
...
```

## Estructura del proyecto

```
crew-local/
├── agents/
│   └── registry.json       ← empleados persistidos entre sesiones
├── src/
│   ├── llm_config.py       ← LLM de Ollama para CrewAI
│   ├── registry.py         ← list_agents(), create_agent()
│   ├── agent_factory.py    ← registry → Agent de CrewAI
│   ├── manager_tools.py    ← tools del gerente
│   └── manager.py          ← lógica del gerente
├── cli.py                  ← interfaz de terminal
├── seed_agents.py          ← carga empleados de prueba
├── setup.ps1               ← setup automático
└── requirements.txt
```

## Cambiar el modelo

Editar `.env`:

```
OLLAMA_MODEL=llama3.2:3b      # más rápido, menos RAM
OLLAMA_MODEL=llama3.1:8b      # balance calidad/velocidad (default)
OLLAMA_MODEL=mistral:7b       # alternativa
```

Luego: `ollama pull <modelo>` antes de usar.

## Troubleshooting

| Síntoma | Solución |
|---|---|
| `ollama` no reconocido | Reinstalar Ollama y abrir terminal nueva |
| Pide `OPENAI_API_KEY` | Verificar que `.env` tiene `OPENAI_API_KEY=NA` |
| Timeout / muy lento | Usar `llama3.2:3b` en `.env` |
| JSON inválido del gerente | Bajar temperature a `0.05` en `src/llm_config.py` |
| Error de conexión a Ollama | Ejecutar `ollama serve` en otra terminal |
