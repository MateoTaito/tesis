#!/usr/bin/env bash
# Ejecuta un XML completo con baja prioridad. Uso: run_batch.sh <xml_basename> <tag>
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
XML="$HERE/xml/${1}.xml"
TAG="$2"
THREADS="${THREADS:-8}"
OUT="$HERE/data/raw/${TAG}_$(date '+%Y%m%d_%H%M%S').csv"
MODEL="$ROOT/ABM_TESIS_FIXBOOKS.nlogo"
EXP=$(grep -o 'experiment name="[^"]*"' "$XML" | head -n1 | sed 's/.*name="//;s/"//')

mkdir -p "$HERE/data/raw" "$HERE/logs"
[ -f "$XML" ] || { echo "ERROR: no existe $XML"; exit 2; }
[ -f "$MODEL" ] || { echo "ERROR: no existe $MODEL"; exit 2; }

export PATH="$HOME/.local/bin:$HOME/local/jdk17/bin:$PATH"
NICE="nice -n ${NICE_LEVEL:-19}"
command -v ionice >/dev/null 2>&1 && NICE="ionice -c3 $NICE"

echo "[$(date '+%F %T')] BEGIN $TAG exp=$EXP threads=$THREADS -> $(basename "$OUT")"
$NICE "$HOME/local/netlogo/netlogo-headless.sh" \
  --model "$MODEL" --setup-file "$XML" --experiment "$EXP" \
  --table "$OUT" --threads "$THREADS" >> "$HERE/logs/${TAG}.log" 2>&1
RC=$?
[ $RC -ne 0 ] && { echo "[$(date '+%F %T')] FAIL $TAG rc=$RC"; exit $RC; }
[ -f "$OUT" ] || { echo "ERROR: no se genero salida"; exit 3; }
LINES=$(wc -l < "$OUT")
[ "$LINES" -gt 7 ] || { echo "ERROR: salida vacia ($LINES lineas)"; exit 4; }
echo "[$(date '+%F %T')] END $TAG lineas=$LINES"
