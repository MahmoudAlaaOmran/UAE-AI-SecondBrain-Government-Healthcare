#!/bin/sh
cd "$(dirname "$0")"
echo "Open http://localhost:8080 in your browser."
exec python3 server.py
