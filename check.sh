#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

full=false
args=()
for arg in "$@"; do
  if [[ "$arg" == "--full" ]]; then
    full=true
  else
    args+=("$arg")
  fi
done

python3 -m py_compile server.py

if [[ "$full" == true ]]; then
  node tests/test_runner.js "${args[@]+"${args[@]}"}"
else
  node tests/test_runner.js --fast "${args[@]+"${args[@]}"}"
fi
