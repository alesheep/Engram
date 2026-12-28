#!/bin/bash
# ENGRAM 18D · avvio isolato su Apple Silicon
set -euo pipefail
if [[ "$(uname -s)" != Darwin || "$(uname -m)" != arm64 ]]; then
    echo "Apri Terminale su un Mac Apple Silicon senza Rosetta."
    exit 1
fi
root="$HOME/Engram-18D"
mkdir -p "$root"
cd "$root"
if command -v uv >/dev/null; then
    runner="$(command -v uv)"
else
    if ! xcode-select -p >/dev/null 2>&1 || ! command -v python3 >/dev/null; then
        echo "Installa uv oppure gli strumenti Apple con xcode-select --install e ripeti."
        exit 1
    fi
    if [[ ! -x .bootstrap/bin/uv ]]; then
        python3 -m venv .bootstrap
        .bootstrap/bin/python -m pip install uv
    fi
    runner="$root/.bootstrap/bin/uv"
fi
script=18D-b887186.py
if [[ ! -e "$script" ]]; then
    curl -fsSL "https://raw.githubusercontent.com/alesheep/Engram/b88718676839614a2038b89b8b9fdf8edd2c4a91/src/18D.py" -o "$script.part"
    mv "$script.part" "$script"
fi
echo "0b00b93ed4e76135d7419ba554af3dd579b41e5c95e8f438eaf9b62b36f1adbf  $script" | shasum -a 256 -c -
export HF_HUB_DISABLE_TELEMETRY=1
"$runner" run --python 3.12 "$script" "$@"
open "$root"
