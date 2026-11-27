#!/usr/bin/env bash
# Prueba de humo del pipeline completo. Uso: bash server_runs/smoke_test.sh [--push]
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
PY="$ROOT/Resultados_experimentos/venv/bin/python"
PUSH="${1:-}"

echo "== 1/5 netlogo (2 runs x 200 ticks) =="
bash "$HERE/run_batch.sh" smoke smoke || { echo "FALLO: netlogo"; exit 1; }

echo "== 2/5 merge =="
"$PY" "$HERE/merge_batches.py" smoke --target 2 || { echo "FALLO: merge"; exit 1; }
"$PY" "$HERE/merge_batches.py" smoke || { echo "FALLO: merge final"; exit 1; }

echo "== 3/5 downsample =="
"$PY" "$HERE/downsample.py" smoke 100 || { echo "FALLO: downsample"; exit 1; }

echo "== 4/5 status =="
"$PY" "$HERE/status.py" || { echo "FALLO: status"; exit 1; }

echo "== 5/5 archivos generados =="
ls -lh "$HERE/data/slim/" 2>/dev/null
echo
echo "SMOKE OK. Para commit+push: git add -A && git commit && git push"
[ "$PUSH" = "--push" ] && git -C "$ROOT" add -A server_runs && git -C "$ROOT" commit -q -m "smoke test servidor" && git -C "$ROOT" push
exit 0
