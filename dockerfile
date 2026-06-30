FROM python:3.11-slim

WORKDIR /app

# Instala as dependências primeiro (aproveita o cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Garante que o diretório atual (/app) faça parte do caminho de busca do Python
ENV PYTHONPATH=/app

# Copia todo o projeto para dentro de /app
COPY . .

EXPOSE 8000