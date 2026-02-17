#!/bin/bash
# Script para executar a API Bancária Assíncrona
# Ativa o ambiente virtual e inicia o uvicorn

source .venv/bin/activate 2>/dev/null || {
    echo "Ambiente virtual não encontrado. Execute: python -m venv .venv"
    exit 1
}

echo "Iniciando Async Banking API..."
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
