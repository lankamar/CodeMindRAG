#!/bin/bash

# CodeMindRAG Quick Start Script

echo "Checking prerequisites..."

if ! command -v docker &> /dev/null
then
    echo "Docker is not installed. Please install Docker and Docker Compose."
    exit 1
fi

echo "Copying .env.example to .env..."
cp -n .env.example .env

echo "Starting Docker containers..."
docker-compose up -d

echo "Waiting for Ollama to boot up..."
for i in $(seq 1 30); do
    docker exec codemindrag_ollama ollama list >/dev/null 2>&1 && break
    sleep 2
done

echo "Pulling the default LLM model (llama3) into Ollama. This might take a while..."
docker exec codemindrag_ollama ollama pull llama3

echo "Setup complete! The API is running at http://localhost:8000"
echo "Open http://localhost:8000/ in your browser to start using CodeMindRAG."
