@echo off
REM ================================
REM Game to Life API - Inicializar
REM ================================
echo.
echo ================================
echo Game to Life API - Inicializar
echo ================================
echo.

setlocal enabledelayedexpansion
set FRESH=0

if "%1"=="fresh" set FRESH=1
if "%1"=="-fresh" set FRESH=1
if "%1"=="--fresh" set FRESH=1

echo [1/3] Verificando ambiente virtual...
if not exist ".venv\" (
    echo Criando ambiente virtual...
    python -m venv .venv
    if errorlevel 1 (
        echo Erro ao criar ambiente virtual.
        exit /b 1
    )
)

echo [2/3] Ativando ambiente virtual e instalando dependencias...
call .venv\Scripts\activate.bat

if %FRESH%==1 (
    echo Modo Fresh - reinstalando todas as dependencias...
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt --force-reinstall
) else (
    python -m pip install -q -r requirements.txt 2>nul
)

echo.
echo [3/3] Iniciando servidor FastAPI...
echo.
echo Documentacao: http://localhost:8000/docs
echo API raiz: http://localhost:8000/
echo.

python main.py
pause
