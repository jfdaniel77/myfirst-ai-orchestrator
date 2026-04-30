#!/bin/bash

set -e

echo "🧹 Cleaning previous containers..."
docker compose down

echo "🚀 Starting Ollama and Redis..."
docker compose up -d ollama redis

echo "⏳ Waiting for Ollama to be ready..."
sleep 8

OLLAMA_CONTAINER=$(docker ps -qf "ancestor=ollama/ollama")

if [ -z "$OLLAMA_CONTAINER" ]; then
  echo "❌ Ollama container not found!"
  exit 1
fi

echo "📦 Checking if model exists..."
MODEL_EXISTS=$(docker exec $OLLAMA_CONTAINER ollama list | grep llama3 || true)

if [ -z "$MODEL_EXISTS" ]; then
  echo "⬇️ Pulling llama3 model (this may take time)..."
  docker exec -it $OLLAMA_CONTAINER ollama pull llama3
else
  echo "✅ Model already exists"
fi

echo "🔥 Starting application..."
docker compose up --build