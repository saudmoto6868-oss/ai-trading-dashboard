#!/usr/bin/env bash
# Gemini Live Companion Quick Launcher
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

PORT="${PORT:-3000}"
URL="http://localhost:$PORT"

echo "🎙️ Starting Gemini Live Companion on $URL..."

# Open browser if on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
  (sleep 1 && open "$URL") &
elif which xdg-open > /dev/null; then
  (sleep 1 && xdg-open "$URL") &
fi

# Prefer Node.js if available, otherwise Python 3
if which node > /dev/null 2>&1; then
  node server.js
elif which python3 > /dev/null 2>&1; then
  python3 server.py
else
  echo "Error: Neither Node.js nor Python 3 found."
  exit 1
fi
