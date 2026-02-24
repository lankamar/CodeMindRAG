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
sleep 10

echo "Pulling the default LLM model (llama3) into Ollama. This might take a while..."
docker exec -it codemindrag_ollama ollama pull llama3

echo "Setup complete! The API is running at http://localhost:8000"
echo "Open frontend/index.html in your browser to start using CodeMindRAG."
