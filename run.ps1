# Script para executar a automação Maily → Stravon

Write-Host "=====================================" -ForegroundColor Green
Write-Host "🚀 Automação Maily → Stravon" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host ""

# Verifica se Python está instalado
Write-Host "✓ Verificando Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "  $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "  ❌ Python não encontrado. Instale Python 3.9+" -ForegroundColor Red
    exit 1
}

# Verifica se .env existe
if (-not (Test-Path ".env")) {
    Write-Host "⚠️  Arquivo .env não encontrado!" -ForegroundColor Yellow
    Write-Host "   Criando a partir de .env.example..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
    Write-Host "   ✓ .env criado. CONFIGURE SUAS CREDENCIAIS ANTES!" -ForegroundColor Green
    exit 1
}

# Verifica se dependências estão instaladas
Write-Host "✓ Verificando dependências..." -ForegroundColor Yellow
python -c "import apscheduler, requests, dotenv" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "  Instalando dependências..." -ForegroundColor Yellow
    pip install -r requirements.txt
}

# Inicia a automação
Write-Host ""
Write-Host "=====================================" -ForegroundColor Green
Write-Host "▶️  Iniciando automação..." -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host "Scheduler está ativo e aguardando..." -ForegroundColor Cyan
Write-Host "Próxima execução: 08:00 (conforme .env)" -ForegroundColor Cyan
Write-Host "Logs: logs/app.log" -ForegroundColor Cyan
Write-Host ""

# Executa
python src/main.py
