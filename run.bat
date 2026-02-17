@echo off
REM Script para executar a API Bancária Assíncrona
REM Ativa o ambiente virtual e inicia o uvicorn

cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo Ambiente virtual não encontrado. Execute: python -m venv .venv
    exit /b 1
)

echo Iniciando Async Banking API...
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
