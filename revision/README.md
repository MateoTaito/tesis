# Revisión del Escrito Final V2

Infraestructura para revisar la tesis **sección por sección**, con verificación
de citas contra las fuentes. Existe porque una corrida única ("revisa todo y
verifica cada cita") no aguanta: el contexto se llena releyendo los mismos PDFs
y el criterio "listo cuando todo pase" no tiene condición de salida.

## Archivos

| Archivo | Qué es |
|---|---|
| `RUBRICA.md` | Los 8 criterios y qué significa "review positiva". Se escribe antes de mirar resultados. |
| `LEDGER.md` | Estado de verificación de las 47 citas. **Aquí vive el trabajo**: se preserva al regenerar. |
| `build_ledger.py` | Genera/actualiza el ledger desde `citas.bib` + los `.tex`. Empareja cita → PDF por DOI o título literal (no por nombre de archivo). |
| `run_reviews.sh` | Lanza una sesión de OpenCode por sección, reanudable. |
| `secciones/<Sec>.md` | Informe de cada sección (lo escribe el revisor). |
| `logs/` | Salida cruda de cada sesión. |
| `ESTADO.md` | Bitácora de resultados por sección. |

## Flujo

```bash
# 0. Punto de restauración: las ediciones se hacen sobre los .tex
git add -A && git commit -m "baseline antes de revisión V2"

# 1. Ledger al día (si cambió el .bib o los capítulos)
python3 revision/build_ledger.py

# 2. Ensayo con la sección más corta
revision/run_reviews.sh --only Introduccion

# 3. El resto
revision/run_reviews.sh

# 4. Ver dónde quedó cada cosa
cat revision/ESTADO.md
```

Reanudar es gratis: si `revision/secciones/<Sec>.md` termina en
`RESULTADO: PASA`, la sección se salta. `--force` la rehace.

## Decisiones de diseño

- **Una sesión por sección.** Contexto fresco, sin arrastrar 300k tokens de PDFs
  leídos en otro capítulo.
- **Máximo 2 pasadas.** Sin tope, un criterio auto-evaluado se convierte en un
  loop que no termina. A la tercera, `BLOQUEADA` y se escala al autor.
- **Una sección a la vez.** El script nunca toca dos capítulos en la misma
  sesión; así un fallo no contamina el resto.
- **`timeout` por pasada (45 min).** Si se cuelga, se corta y queda el estado
  anterior. Recuperación: `git checkout -- "<capítulo>"`.
- **La verificación es del ledger, no del informe.** El informe es desechable;
  el ledger acumula páginas y veredictos entre corridas.

## Qué NO hace

- No compila LaTeX. Después de una tanda: `cd "$TESIS" && latexmk -pdf main.tex`.
- No decide contenido. Lo que requiere criterio del autor se reporta como
  `PARA DECISIÓN DEL AUTOR`.
- No inventa fuentes. Sin PDF local ni acceso en línea, la cita queda
  `NO_ENCONTRADA` y así se reporta.
