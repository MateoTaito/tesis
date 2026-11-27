#!/usr/bin/env bash
# Verificación rápida del entorno. NO instala nada. Uso: bash server_runs/check_env.sh
set -u
echo "=================================================="
echo " check_env  $(date '+%F %T %z')  $(hostname)"
echo "=================================================="
printf '%-26s %s\n' "usuario"        "$(whoami)"
printf '%-26s %s\n' "HOME"           "$HOME"
printf '%-26s %s\n' "nucleos"        "$(nproc)"
printf '%-26s %s\n' "load (1/5/15)"  "$(awk '{print $1" "$2" "$3}' /proc/loadavg)"
printf '%-26s %s\n' "RAM total/libre" "$(free -h | awk '/^Mem:/{print $2" / "$7}')"
printf '%-26s %s\n' "disco HOME"      "$(df -h "$HOME" | awk 'NR==2{print $4" libres de "$2" ("$5" usado)"}')"
printf '%-26s %s\n' "disco /var/tmp"  "$(df -h /var/tmp 2>/dev/null | awk 'NR==2{print $4" libres de "$2}')"
if command -v quota >/dev/null 2>&1; then
  printf '%-26s %s\n' "cuota" "$(quota -s 2>/dev/null | awk 'NR==3||NR==4{print $0}' | tr '\n' ' ')"
else
  printf '%-26s %s\n' "cuota" "(quota no disponible)"
fi

echo "--------------------------------------------------"
for c in java python3 git curl tmux flock nice ionice zstd; do
  if command -v "$c" >/dev/null 2>&1; then
    printf '%-10s OK   %s\n' "$c" "$(command -v $c)"
  else
    printf '%-10s FALTA\n' "$c"
  fi
done

echo "--------------------------------------------------"
NL="${NETLOGO_HOME:-$HOME/local/netlogo}"
if [ -x "$NL/netlogo-headless.sh" ]; then
  echo "netlogo    OK   $NL"
else
  echo "netlogo    FALTA ($NL)"
fi
if command -v java >/dev/null 2>&1; then
  echo "java       $(java -version 2>&1 | head -n1)"
elif [ -x "$HOME/local/jdk17/bin/java" ]; then
  echo "java       OK (portatil) $($HOME/local/jdk17/bin/java -version 2>&1 | head -n1)"
else
  echo "java       FALTA"
fi
VENV="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/Resultados_experimentos/venv"
if [ -x "$VENV/bin/python" ]; then
  echo "venv       OK   $VENV"
  "$VENV/bin/python" - <<'PY' 2>/dev/null || echo "venv       deps INCOMPLETAS"
import pandas, numpy, scipy, sklearn, matplotlib, diptest
print("deps       OK   pandas+numpy+scipy+sklearn+matplotlib+diptest")
PY
else
  echo "venv       FALTA"
fi
echo "=================================================="
