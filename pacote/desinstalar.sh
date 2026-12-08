#!/usr/bin/env bash
# Fallout 1 PT-BR: desinstalador para Linux e macOS. Uso: ./desinstalar.sh [--jogo "<pasta do jogo>"]
exec bash "$(cd "$(dirname "$0")" && pwd)/instalar.sh" --desinstalar "$@"
