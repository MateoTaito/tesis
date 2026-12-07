#!/usr/bin/env bash
# Revisión sección por sección del Escrito Final V2.
#
# Una sesión de OpenCode por sección = contexto fresco por capítulo, sin la
# degradación de una corrida única de 5 horas. Reanudable: si el informe ya
# existe y dice PASA, se salta.
#
# Uso:
#   revision/run_reviews.sh                     # todas las secciones, en orden
#   revision/run_reviews.sh --only Resultados   # una sola
#   revision/run_reviews.sh --dry-run           # no llama al modelo, solo muestra
#   revision/run_reviews.sh --force --only ODD  # rehacer aunque ya pase
#   MODEL='openai/gpt-6.2-sol#xhigh' revision/run_reviews.sh --only Conclusiones
#
# Variables:
#   MODEL   modelo y variante (default: openai/gpt-6.2-sol#high)
#   PASSES  máximo de pasadas por sección (default: 2)
#   LIMIT   timeout por pasada (default: 45m)

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

TESIS="Entregas taller/Escrito_final/EntregaFinal_v2"
OUTDIR="revision/secciones"
LOGDIR="revision/logs"
ESTADO="revision/ESTADO.md"

MODEL="${MODEL:-openai/gpt-6.2-sol#high}"
PASSES="${PASSES:-2}"
LIMIT="${LIMIT:-45m}"

SECCIONES=(Introduccion Problema EstadoArte Hipotesis Metodologia Resultados Conclusiones ODD AppendixTemplate)

ONLY=""
FORCE=0
DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --only)    ONLY="${2:-}"; shift 2 ;;
    --force)   FORCE=1; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) sed -n '2,25p' "$0"; exit 0 ;;
    *) echo "argumento desconocido: $1" >&2; exit 2 ;;
  esac
done

mkdir -p "$OUTDIR" "$LOGDIR"

archivo_de() {
  case "$1" in
    ODD)             echo "$TESIS/Appendices/ODD.tex" ;;
    AppendixTemplate) echo "$TESIS/Appendices/AppendixTemplate.tex" ;;
    *)               echo "$TESIS/Chapters/$1.tex" ;;
  esac
}

estado_de() {  # PASA | NO_PASA | BLOQUEADA | ""
  local f="$OUTDIR/$1.md"
  [ -f "$f" ] || { echo ""; return; }
  if grep -q "^RESULTADO: PASA" "$f"; then echo "PASA"
  elif grep -q "^RESULTADO: BLOQUEADA" "$f"; then echo "BLOQUEADA"
  else echo "NO_PASA"; fi
}

prompt_pasada1() {
  local sec="$1" arch="$2" out="$3"
  cat <<EOF
Eres revisor de tesis. Revisas UNA sección: ${sec} (${arch}).

Contexto obligatorio, léelo antes de nada:
- revision/RUBRICA.md — los 8 criterios y qué significa "review positiva".
- revision/LEDGER.md — estado de verificación de cada cita.
- ${arch} — la sección a revisar.
- Papers/TesisAlvaroParker.pdf — tesis de referencia para formato y registro.

Procedimiento, en este orden:

1. LEE la sección completa. Diagnostica los 8 criterios de la rúbrica y anota
   evidencia textual (frase + línea). No edites nada todavía.

2. VERIFICA LAS CITAS de esta sección. Para cada \\textcite/\\parencite:
   a. Busca la fila en revision/LEDGER.md.
   b. Si tiene pdf_local, NO leas el PDF entero. Localiza el pasaje:
        pdftotext -f 1 -l 40 "ruta.pdf" - | grep -n -i -A6 -B6 "palabra clave"
      y luego abre solo el rango de páginas relevante. Anota página exacta.
   c. Si no tiene PDF local, intenta localizarlo (DOI del .bib, búsqueda web,
      o el PDF si existe bajo otro nombre en Papers/). Si no lo consigues:
      estado NO_ENCONTRADA. No inventes ni parafrasees de memoria.
   d. Actualiza la fila en revision/LEDGER.md: estado (VERIFICADA / PARCIAL /
      CITA_DUDOSA / NO_ENCONTRADA) y nota con página o sección exacta.
      Nunca borres notas previas; si algo cambia, reescribe la nota completa.
   e. Distingue con cuidado el caso "la fuente no dice eso" (CITA_DUDOSA) de
      "la fuente lo dice con matices" (PARCIAL). El texto se corrige en ambos.

3. EDITA la sección para corregir lo que falle: redacción, ortografía, flujo,
   párrafos, referentes, conceptos sin definir, afirmaciones mal atribuidas.
   Cambios quirúrgicos: conserva la voz del autor y el sentido. No reescribas
   párrafos que ya funcionan. No toques otros capítulos ni main.tex.

4. ESCRIBE el informe en ${out} con el formato exacto de "Formato del informe"
   de la rúbrica. La última línea del archivo debe ser una de:
     RESULTADO: PASA
     RESULTADO: NO PASA (Cx, Cy)
     RESULTADO: BLOQUEADA
   "PASA" exige C1–C8 en PASA y cero citas PENDIENTE en esta sección.

Sé crítico: si el párrafo no aporta, dilo; si una idea falta, dilo; si una cita
no respalda lo atribuido, dilo con la página. Reportar un problema es más útil
que maquillarlo. Si algo requiere una decisión de contenido que no te
corresponde, va en "Para decisión del autor".
EOF
}

prompt_pasada2() {
  local sec="$1" arch="$2" out="$3"
  cat <<EOF
Segunda y última pasada de la sección ${sec} (${arch}).

Lee ${out}. Corrige ÚNICAMENTE los ítems marcados FALLA y las citas que sigan
PENDIENTE. No reabras lo que ya está en PASA, no reescribas por estilo.

Al terminar: actualiza ${out} (diagnóstico, cambios aplicados) y vuelve a
escribir la línea final RESULTADO. Si un ítem no se puede cerrar sin una
decisión del autor, márcalo en "Para decisión del autor" y deja
RESULTADO: BLOQUEADA con el criterio que queda abierto.
EOF
}

nota_estado() {  # sec, resultado, modelo
  local sec="$1" res="$2" modelo="$3"
  [ -f "$ESTADO" ] || printf '# Estado de la revisión\n\n| fecha | sección | resultado | modelo |\n|---|---|---|---|\n' > "$ESTADO"
  printf '| %s | %s | %s | %s |\n' "$(date '+%Y-%m-%d %H:%M')" "$sec" "$res" "$modelo" >> "$ESTADO"
}

correr() {  # sec, arch, prompt_file
  local sec="$1" arch="$2" pf="$3"
  local log="$LOGDIR/${sec}-$(date +%Y%m%d-%H%M%S).log"
  echo "    modelo=$MODEL  timeout=$LIMIT  log=$log"
  timeout "$LIMIT" opencode run --auto -m "$MODEL" \
    --title "Revisión ${sec} (V2)" "$(cat "$pf")" 2>&1 | tee "$log"
  local rc=${PIPESTATUS[0]}
  [ "$rc" -eq 124 ] && echo "    [!] timeout tras $LIMIT — la sección queda como está"
  return "$rc"
}

for sec in "${SECCIONES[@]}"; do
  [ -n "$ONLY" ] && [ "$ONLY" != "$sec" ] && continue

  arch="$(archivo_de "$sec")"
  out="$OUTDIR/$sec.md"
  est="$(estado_de "$sec")"

  if [ ! -f "$arch" ]; then
    echo "[$sec] falta $arch — se omite"
    continue
  fi
  if [ "$est" = "PASA" ] && [ "$FORCE" -eq 0 ]; then
    echo "[$sec] ya PASA — se omite (usa --force para rehacer)"
    continue
  fi

  echo
  echo "== $sec  ($arch)  estado=${est:-sin informe}"

  if [ "$DRY" -eq 1 ]; then
    echo "   [dry-run] se lanzarían $PASSES pasada(s) con $MODEL"
    continue
  fi

  for ((p = 1; p <= PASSES; p++)); do
    pf="$(mktemp)"
    if [ "$p" -eq 1 ]; then
      prompt_pasada1 "$sec" "$arch" "$out" > "$pf"
    else
      if [ "$(estado_de "$sec")" = "PASA" ]; then rm -f "$pf"; break; fi
      prompt_pasada2 "$sec" "$arch" "$out" > "$pf"
    fi
    echo "  pasada $p/$PASSES"
    correr "$sec" "$arch" "$pf"
    rc=$?
    rm -f "$pf"

    est="$(estado_de "$sec")"
    if [ "$est" = "PASA" ]; then break; fi
    if [ "$rc" -eq 124 ]; then break; fi
  done

  est="$(estado_de "$sec")"
  if [ -z "$est" ]; then est="SIN_INFORME"; fi
  echo "  -> $est"
  nota_estado "$sec" "$est" "$MODEL"
done

echo
echo "Resumen:"
for sec in "${SECCIONES[@]}"; do
  [ -n "$ONLY" ] && [ "$ONLY" != "$sec" ] && continue
  printf '  %-18s %s\n' "$sec" "$(estado_de "$sec" || true)"
done
