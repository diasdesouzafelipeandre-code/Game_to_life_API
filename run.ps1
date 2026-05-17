#!/usr/bin/env pwsh
param(
    [switch]$Fresh,
    [switch]$Help
)

if ($Help) {
    Write-Host "Uso: .\run.ps1 [opcoes]" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Opcoes:" -ForegroundColor Green
    Write-Host "  -Fresh    Reinstala todas as dependencias"
    Write-Host "  -Help     Mostra esta mensagem de ajuda"
    exit 0
}

Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Game to Life API - Inicializar" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

$venvPath = ".\.venv\Scripts\Activate.ps1"

Write-Host "[1/3] Verificando ambiente virtual..." -ForegroundColor Yellow
if (-not (Test-Path $venvPath)) {
    Write-Host "Criando ambiente virtual..." -ForegroundColor Yellow
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erro ao criar ambiente virtual." -ForegroundColor Red
        exit 1
    }
}

Write-Host "[2/3] Ativando ambiente virtual e instalando dependencias..." -ForegroundColor Yellow
& $venvPath

if ($Fresh) {
    Write-Host "Modo Fresh - reinstalando todas as dependencias..." -ForegroundColor Yellow
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt --force-reinstall
} else {
    python -m pip install -q -r requirements.txt 2>$null
}

Write-Host ""
Write-Host "[3/3] Iniciando servidor FastAPI..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Documentacao: http://localhost:8000/docs" -ForegroundColor Green
Write-Host "API raiz: http://localhost:8000/" -ForegroundColor Green
Write-Host ""

python main.py
