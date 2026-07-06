# setup.ps1 - Configura el entorno de crew-local en Windows
# Ejecutar con: .\setup.ps1

$ErrorActionPreference = "Stop"
$ProjectDir = $PSScriptRoot

Write-Host "`n=== Setup crew-local (CrewAI + Ollama) ===" -ForegroundColor Cyan

# --- 1. Verificar Python ---
Write-Host "`n[1/5] Buscando Python..." -ForegroundColor Yellow
$pythonPaths = @(
    "C:\Python313\python.exe",
    "C:\Python312\python.exe",
    "C:\Python311\python.exe",
    "C:\Python310\python.exe",
    "C:\Python39\python.exe",
    "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe",
    "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe",
    "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe",
    "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe"
)
$pythonExe = $null
foreach ($p in $pythonPaths) {
    if (Test-Path $p) { $pythonExe = $p; break }
}
if (-not $pythonExe) {
    try { $pythonExe = (Get-Command python -ErrorAction Stop).Source } catch {}
}
if (-not $pythonExe) {
    Write-Host "  Python NO encontrado." -ForegroundColor Red
    Write-Host "  Descargalo desde: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "  Marca la casilla 'Add Python to PATH' durante la instalacion." -ForegroundColor Yellow
    exit 1
}
$pyVersion = & $pythonExe --version 2>&1
Write-Host "  OK: $pyVersion en $pythonExe" -ForegroundColor Green

# --- 2. Crear venv ---
Write-Host "`n[2/5] Creando entorno virtual..." -ForegroundColor Yellow
$venvDir = Join-Path $ProjectDir ".venv"
if (-not (Test-Path $venvDir)) {
    & $pythonExe -m venv $venvDir
    Write-Host "  OK: .venv creado" -ForegroundColor Green
} else {
    Write-Host "  Ya existe: .venv" -ForegroundColor DarkGray
}

$pip = Join-Path $venvDir "Scripts\pip.exe"

# --- 3. Instalar dependencias ---
Write-Host "`n[3/5] Instalando dependencias (puede tardar 2-5 min)..." -ForegroundColor Yellow
& $pip install --upgrade pip -q
& $pip install -r (Join-Path $ProjectDir "requirements.txt")
Write-Host "  OK: dependencias instaladas" -ForegroundColor Green

# --- 4. Verificar / instalar Ollama ---
Write-Host "`n[4/5] Verificando Ollama..." -ForegroundColor Yellow
$ollamaExe = $null
try { $ollamaExe = (Get-Command ollama -ErrorAction Stop).Source } catch {}
if (-not $ollamaExe) {
    Write-Host "  Ollama NO instalado." -ForegroundColor Red
    Write-Host "  Descargalo desde: https://ollama.com/download" -ForegroundColor Yellow
    Write-Host "  Despues ejecuta: ollama pull llama3.1:8b" -ForegroundColor Yellow
    Write-Host "  (podés continuar el setup, pero la CLI fallara sin Ollama)" -ForegroundColor DarkYellow
} else {
    $ollamaVersion = & ollama --version 2>&1
    Write-Host "  OK: $ollamaVersion" -ForegroundColor Green

    $models = & ollama list 2>&1
    if ($models -notmatch "llama3.1:8b") {
        Write-Host "  Bajando modelo llama3.1:8b (~4.7 GB)..." -ForegroundColor Yellow
        & ollama pull llama3.1:8b
        Write-Host "  OK: modelo descargado" -ForegroundColor Green
    } else {
        Write-Host "  OK: llama3.1:8b ya disponible" -ForegroundColor Green
    }
}

# --- 5. Cargar empleados semilla ---
Write-Host "`n[5/5] Cargando empleados semilla..." -ForegroundColor Yellow
$pythonVenv = Join-Path $venvDir "Scripts\python.exe"
& $pythonVenv (Join-Path $ProjectDir "seed_agents.py")

Write-Host "`n=== Setup completado ===" -ForegroundColor Cyan
Write-Host "Para iniciar la CLI:" -ForegroundColor White
Write-Host "  .\.venv\Scripts\Activate.ps1" -ForegroundColor Green
Write-Host "  python cli.py" -ForegroundColor Green
Write-Host ""
