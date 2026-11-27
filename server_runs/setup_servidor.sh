#!/usr/bin/env bash
# Instalación sin sudo de todo lo necesario. Idempotente.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
LOCAL="$HOME/local"
mkdir -p "$LOCAL" "$HERE/logs"

log(){ echo "[$(date '+%F %T')] $*"; }

# ---------- Java (portatil si no hay sistema) ----------
if command -v java >/dev/null 2>&1; then
  log "java de sistema: $(java -version 2>&1 | head -n1)"
elif [ -x "$LOCAL/jdk17/bin/java" ]; then
  log "java portatil ya instalado"
else
  log "descargando Temurin 17 (portatil, sin sudo)"
  URL="https://api.adoptium.net/v3/binary/latest/17/ga/linux/x64/jdk/hotspot/normal/eclipse"
  curl -fsSL -o /tmp/jdk17.tgz "$URL" && mkdir -p "$LOCAL/jdk17" \
    && tar xzf /tmp/jdk17.tgz -C "$LOCAL/jdk17" --strip-components=1 \
    && rm -f /tmp/jdk17.tgz && log "java portatil en $LOCAL/jdk17"
fi
export JAVA_HOME="${JAVA_HOME:-$LOCAL/jdk17}"
export PATH="$JAVA_HOME/bin:$PATH"

# ---------- NetLogo ----------
NL="${NETLOGO_HOME:-$LOCAL/netlogo}"
if [ -x "$NL/netlogo-headless.sh" ]; then
  log "netlogo ya instalado en $NL"
else
  log "descargando NetLogo 6.4.0 (~353 MB)"
  curl -fsSL -o /tmp/netlogo.tgz https://downloads.netlogo.org/6.4.0/NetLogo-6.4.0-64.tgz \
    && mkdir -p "$NL" && tar xzf /tmp/netlogo.tgz -C "$NL" --strip-components=1 \
    && rm -f /tmp/netlogo.tgz && log "netlogo en $NL"
fi
mkdir -p "$HOME/.local/bin"
for s in netlogo netlogo-headless; do
  cat > "$HOME/.local/bin/$s" <<EOF
#!/bin/bash
exec "$NL/${s}.sh" "\$@"
EOF
  chmod +x "$HOME/.local/bin/$s"
done

# ---------- uv + venv ----------
if ! command -v uv >/dev/null 2>&1 && ! [ -x "$HOME/.local/bin/uv" ]; then
  log "instalando uv"
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
export PATH="$HOME/.local/bin:$PATH"
VENV="$ROOT/Resultados_experimentos/venv"
if [ ! -x "$VENV/bin/python" ]; then
  log "creando venv"
  uv venv "$VENV" --python 3.11 2>/dev/null || uv venv "$VENV"
fi
log "instalando dependencias python"
uv pip install --python "$VENV/bin/python" pandas numpy scipy scikit-learn matplotlib seaborn diptest duckdb zstandard 2>&1 | tail -n 3

# ---------- git ----------
git -C "$ROOT" config user.email >/dev/null 2>&1 || log "AVISO: define git user.email/user.name"

log "setup terminado. Ejecuta: bash server_runs/check_env.sh"
