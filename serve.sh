#!/usr/bin/env bash
# Локальный просмотр зеркала.
cd "$(dirname "$0")"
PORT="${1:-8080}"
echo "Serving http://localhost:${PORT}  (Ctrl+C to stop)"
python3 -m http.server "$PORT"
