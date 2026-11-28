#!/usr/bin/env bash
# Supervisor de corridas: tanda -> merge -> downsample -> status -> commit -> push.
# Uso:
#   bash server_runs/supervisor.sh            # plan completo
#   bash server_runs/supervisor.sh --once TAG # una sola invocacion del tag
#   bash server_runs/supervisor.sh --plan     # solo muestra el plan
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
PY="$ROOT/Resultados_experimentos/venv/bin/python"
LOGS="$HERE/logs"
mkdir -p "$LOGS" "$HERE/data/raw" "$HERE/data/merged" "$HERE/data/slim"

THREADS="${THREADS:-8}"
export THREADS
MAX_LOAD_FRACTION="${MAX_LOAD_FRACTION:-0.6}"
GATE_SLEEP="${GATE_SLEEP:-300}"

# tag | xml | objetivo por celda | runs por invocacion
# Se puede sustituir con SUPERVISOR_PLAN=archivo (lineas "tag|xml|target|inc")
PLAN=(
  "strategic_50k|strategic_50k_perstep|30|5"
  "random_50k|random_50k_final|30|10"
  "income_50k|income_50k_final|15|5"
  "controles_50k|controles_50k_perstep|5|1"
  "conflictivos_100k|conflictivos_100k|30|5"
)

log(){ echo "[$(date '+%F %T')] $*" | tee -a "$LOGS/supervisor.log"; }

if [ -n "${SUPERVISOR_PLAN:-}" ] && [ -f "$SUPERVISOR_PLAN" ]; then
  PLAN=()
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    case "$line" in \#*) continue;; esac
    PLAN+=("$line")
  done < "$SUPERVISOR_PLAN"
fi

if [ "${1:-}" = "--plan" ]; then
  for p in "${PLAN[@]}"; do IFS='|' read -r tag xml tgt inc <<< "$p"; echo "$tag: $xml target=$tgt inc=$inc"; done
  exit 0
fi

# lock: una sola instancia
exec 9>"$HERE/.supervisor.lock"
if ! flock -n 9; then echo "ya hay un supervisor corriendo"; exit 1; fi

gate(){
  # el limite nunca debe quedar por debajo de los hilos propios (deadlock)
  local lim; lim=$(awk -v n="$(nproc)" -v f="$MAX_LOAD_FRACTION" -v t="$THREADS" \
    'BEGIN{l=n*f; if (l < t+1) l=t+1; printf "%.1f", l}')
  while :; do
    local l; l=$(awk '{print $1}' /proc/loadavg)
    if awk -v l="$l" -v m="$lim" 'BEGIN{exit !(l<m)}'; then return 0; fi
    log "gate: load $l >= $lim (limite), esperando ${GATE_SLEEP}s"
    sleep "$GATE_SLEEP"
  done
}

commit_push(){
  local msg="$1"
  if [ "${DRY_RUN:-0}" = "1" ]; then log "[dry-run] commit: $msg"; return 0; fi
  git -C "$ROOT" add -A server_runs/data server_runs/STATUS.md 2>/dev/null
  if git -C "$ROOT" diff --cached --quiet; then log "sin cambios que commitear"; return 0; fi
  git -C "$ROOT" commit -q -m "$msg" || { log "WARN commit fallo"; return 0; }
  for i in 1 2 3; do
    if git -C "$ROOT" push -q origin HEAD 2>>"$LOGS/push.log"; then log "push OK ($msg)"; return 0; fi
    log "push fallo (intento $i), esperando 60s"; sleep 60
  done
  log "WARN push no logrado tras 3 intentos"
}

run_one(){ # tag xml
  bash "$HERE/run_batch.sh" "$2" "$1" || { log "ERROR en tanda $1"; return 1; }
}

post(){ # tag xml
  "$PY" "$HERE/merge_batches.py" "$1" --target "$3" >> "$LOGS/supervisor.log" 2>&1 || log "WARN merge $1"
  "$PY" "$HERE/merge_batches.py" "$1" >> "$LOGS/supervisor.log" 2>&1
  "$PY" "$HERE/downsample.py" "$1" 100 >> "$LOGS/supervisor.log" 2>&1
  "$PY" "$HERE/status.py" >> "$LOGS/supervisor.log" 2>&1
}

if [ "${1:-}" = "--selftest" ]; then
  log "=== SELFTEST (plan reducido, DRY_RUN=${DRY_RUN:-0}) ==="
  gate; run_one smoke smoke || { log "selftest: run fallo"; exit 1; }
  post smoke smoke 2
  commit_push "selftest"
  log "=== SELFTEST OK ==="
  exit 0
fi

if [ "${1:-}" = "--once" ]; then
  TAG="${2:?falta tag}"
  for p in "${PLAN[@]}"; do
    IFS='|' read -r tag xml tgt inc <<< "$p"
    if [ "$tag" = "$TAG" ]; then
      gate; run_one "$tag" "$xml"; rc=$?
      post "$tag" "$xml" "$tgt"
      commit_push "server run: $tag $(date '+%F %T')"
      exit $rc
    fi
  done
  echo "tag desconocido: $TAG"; exit 2
fi

log "=== supervisor inicio (threads=$THREADS) ==="
"$PY" "$HERE/status.py" > /dev/null 2>&1
commit_push "server runs: inicio"

for p in "${PLAN[@]}"; do
  IFS='|' read -r tag xml target inc <<< "$p"
  max_batches=$(( (target + inc - 1) / inc ))
  for b in $(seq 1 "$max_batches"); do
    read -r MIN TOTAL REST <<< "$("$PY" "$HERE/merge_batches.py" "$tag" --target "$target" --count | awk -F'[= ]' '{print $2, $4, $6}')"
    if [ "${MIN:-0}" -ge "$target" ]; then
      log "$tag completo (min=$MIN)"
      break
    fi
    gate
    log "$tag tanda $b/$max_batches (min actual=$MIN/$target)"
    if ! run_one "$tag" "$xml"; then
      log "tanda fallida, reintento en 120s"; sleep 120
      if ! run_one "$tag" "$xml"; then log "segundo intento fallido: salto $tag"; break; fi
    fi
    post "$tag" "$xml" "$target"
    commit_push "server run: $tag batch $b ($(date '+%F %T'))"
  done
done

"$PY" "$HERE/status.py" > /dev/null 2>&1
echo "DONE $(date '+%F %T')" >> "$HERE/STATUS.md"
commit_push "server runs: DONE"
log "=== supervisor fin ==="
