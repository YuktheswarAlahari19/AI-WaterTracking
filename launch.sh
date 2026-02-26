#!/bin/bash

echo "=== AI Water Tracker Launcher ==="

echo "Starting Docker containers..."
docker compose up -d --build

echo ""
echo "Services starting..."
echo "  API:       http://localhost:8001"
echo "  Dashboard: http://localhost:8501"
echo "  Ollama:    http://localhost:11434"
echo ""
echo "To view logs: docker compose logs -f"
echo "To stop:     docker compose down"
