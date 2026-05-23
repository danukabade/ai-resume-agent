#!/bin/bash

# AI Resume Analyzer - Quick Start Script

echo "🚀 Starting AI Resume Analyzer with Docker..."
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker found!"
echo ""

# Check if Ollama model is available
echo "📦 Checking Ollama model..."
if ! docker run --rm ollama/ollama:latest ollama list | grep -q "gemma3:1b"; then
    echo "⚠️  Note: First run will download the model (~2-3GB)"
    echo "    This may take 5-10 minutes on first startup"
fi

echo ""
echo "🐳 Starting Docker containers..."
docker-compose up -d

echo ""
echo "⏳ Waiting for services to start (30 seconds)..."
sleep 30

echo ""
echo "✅ Services started!"
echo ""
echo "📍 Access the application at:"
echo "   🌐 Frontend: http://localhost:3000"
echo "   📚 API Docs: http://localhost:8000/docs"
echo ""
echo "📋 View logs:"
echo "   docker-compose logs -f"
echo ""
echo "🛑 Stop services:"
echo "   docker-compose down"
echo ""
echo "Happy analyzing! 🚀"
