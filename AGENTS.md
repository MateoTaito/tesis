# AGENTS.md — Tesis Magíster: ABM Tax Evasion (cobertura × focalización × memoria social)

## Projecto

Tesis de magíster (UAI). Simulaciones NetLogo de evasión tributaria (modelo basado en
agentes), extensión del modelo de Canessa–Peña–Quezada. Pregunta actual: **cómo
interactúan la cobertura de fiscalización, la estrategia de selección y la memoria social**
para producir cumplimiento alto, colapso o biestabilidad.

- **Repo**: `git@github.com:MateoTaito/tesis.git` (rama `main`; experimentos en `server_exp_runs`)
- **Enfoque A (26 nov 2026)**: la memoria institucional (`institutional-memory`,
  `audit-noise`) **sale del relato**; queda pinneada en `k=1`, `noise=0` y solo como
  brecha futura. No genera celdas experimentales.
- **Sin reglas estrictas de contribución** — es investigación académica, se itera libremente.
- Contexto de traspaso y estado detallado: `CONTEXTO.md`.

## Modelos

| Archivo | Rol |
|---|---|
| `ABM_Original.nlogo` | Referencia Canessa. **No tocar.** |
| `ABM_TESIS_CHANGES.nlogo` | Extensión con memoria institucional + switches visuales |
| `ABM_TESIS_FIXBOOKS.nlogo` | **Modelo canónico actual**: CHANGES + libros vivos (3 líneas: `income-reported = pct-income-report × income` cada tick) |

md5 de `ABM_TESIS_FIXBOOKS.nlogo` (idéntico en `main` y `server_exp_runs`):
`eaab6fc316d5d61ffb2801b622e800be`.

## Estado actual (27 nov 2026)

- **El experimento definitivo está corriendo en un servidor aparte**, rama
  `server_exp_runs`, lanzado con `server_runs/supervisor.sh` dentro de `tmux`.
- El estado autoritativo es el remoto:
  `git show origin/server_exp_runs:server_runs/STATUS.md`. El `server_runs/STATUS.md`
  local puede estar desactualizado.
- **No lanzar el supervisor en esta máquina ni duplicar corridas** salvo pedido explícito.
- Si se toca `server_runs/` mientras corre, no romper la interfaz de `supervisor.sh`,
  `run_batch.sh`, nombres de tags ni el formato de `STATUS.md`.

## NetLogo

Instalado en `/home/mts/local/netlogo` (v6.4.0, trae Java 17 propio).
Wrappers en `~/.local/bin` (`netlogo`, `netlogo-headless`) — requiere `~/.local/bin` en `PATH`.

| Comando | Uso |
|---------|-----|
| `netlogo` | Abre la GUI. Opcional: `netlogo modelo.nlogo` |
| `netlogo-headless` | Ejecuta BehaviorSpace sin UI. Requiere `--model`, `--setup-file`/`--experiment`, y `--table` o `--spreadsheet` |

### Ejemplo headless

```bash
netlogo-headless \
  --model "ABM_TESIS_FIXBOOKS.nlogo" \
  --setup-file server_runs/xml/smoke.xml \
  --experiment smoke \
  --table results.csv
```

### Experimentos

- **Activo**: harness `server_runs/` — 5 XMLs generados por `make_xmls.py`, supervisor
  reanudable, merge/downsample/status en streaming, commit+push automático. Ver
  `server_runs/README_SERVIDOR.md`.
- Diseño: 8 `audit-rate` × 3 estrategias × 2 `period-frauds`; N=30 `strategic`/`random`,
  N=15 `income-level`, N=5 controles per-step. Total 1.660 runs (1.360 a 50k + 300 a
  100k en celdas conflictivas).
- **Históricos**: `Especificacion_Exper_emu_paper.md` (interacción memoria social ×
  estrategia, previo al Enfoque A) y XMLs dentro de los `.nlogo`. No son el diseño vigente.

## Modelo: Tax-Evasion

### Agentes
- **tax-payers**: contribuyentes que deciden cuánto ingreso reportar (`pct-income-report`)
- **auditors**: fiscalizadores con eficiencia imperfecta; `strategy` define a quién auditan

### Parámetros relevantes hoy
- `audit-rate` (cobertura), `strategy` {`random`, `strategic`, `income-level`},
  `period-frauds` {1, 5}, `penalty-rate`, `risk-aversion` y sus reglas de actualización.
- `institutional-memory=1` y `audit-noise=0` pinneados (la maquinaria sigue en el modelo,
  pero no se estudia).

### Memoria institucional (legado, fuera del relato)
- `institutional-memory` (1–15), `audit-noise` (0–0.5).
- Cada contribuyente mantiene `income-history` (FIFO) y `audited-periods` (ventana
  deslizante sincronizada).
- Ver `Docu/Especificación ABM_ Tax-Evation_1_2_con_memoria_institucional.md`.

### Libros vivos
`ABM_TESIS_FIXBOOKS.nlogo` actualiza `income-reported` cada tick. Sin esto quedaba
congelado en `setup` y los resultados no eran interpretables. Los libros vivos son
load-bearing: cambian niveles, varianzas y el tipo de biestabilidad.

### Métricas principales
- `PIAR_ticks`: serie temporal de % ingreso reportado
- `RA_ticks`: serie temporal de aversión al riesgo
- `acum_frauds_detected`, `acum_frauds_perpretated`: fraudes detectados/cometidos
- `SS_PIAR`, `SS_RA`: ticks donde se alcanza pseudo estado estacionario

## Análisis de resultados

Scripts Python en `Resultados_experimentos/`:
- `plot_interaction_analysis.py` — gráficos de interacción (líneas, barras, heatmap, facetas)
- `plot_interaction_analysis_3runs.py` — variante para múltiples repeticiones
- `plot_full_inst_mem.py`, `plot_postfix.py` — análisis históricos
- Entorno: `Resultados_experimentos/venv/` (`uv venv`; `pandas`, `matplotlib`, `seaborn`,
  `numpy`). Scripts migrados a `Path(__file__).parent` (2026-10-14).
- Los CSV de BehaviorSpace traen **6 filas de metadata**; datos desde la fila 7.

### Re-generar gráficos

```bash
cd Resultados_experimentos
source venv/bin/activate
python3 plot_interaction_analysis.py
```

Si falta el venv: `uv venv Resultados_experimentos/venv && uv pip install --python Resultados_experimentos/venv/bin/python pandas matplotlib seaborn numpy`.

## Hallazgos establecidos

1. El "umbral 0.04" a 10k era transitorio; a 50k `strategic PF1` domina en todo el rango.
2. Zona crítica ~0.02: `strategic PF5` colapsa en 0.015 (PIR 0.23–0.34),
   indeterminado/bimodal en 0.02 (GMM 0.45/0.90) y satura desde 0.025. `random` es
   determinista en todas las celdas.
3. El fenómeno es del targeting, no de PF5: PF1 muestra lo mismo desplazado.
4. Libros vivos: suben niveles, colapsan varianzas, eliminan el escape de PF1 y hacen
   PF5 bimodal genuino.
5. No hay contagio vecinal de evasión; solo se propaga la disuasión. La velocidad de
   expansión del fraude no es medible; la de la auditoría sí.
6. SII real: strategic (67% de horas al 2.8% de contribuyentes) pero cobertura 0.1–0.3%,
   bajo el umbral del modelo. Ley 21.713: horizonte 3 años, denunciante anónimo,
   fiscalización de grupos.

## Documentos de referencia

| Archivo | Contenido |
|---------|-----------|
| `CONTEXTO.md` | Traspaso de sesión: decisiones, estado, próximos pasos |
| `Notas/00_indice.md` | Índice de las 6 notas de trabajo |
| `Notas/05_cambio_de_fase.md` | Historia de los experimentos de fase |
| `Notas/06_justificacion_sustantiva.md` | Anclaje SII / Ley 21.713 / literatura |
| `Resultados_experimentos/Exp_phase_transition/ANALISIS_PHASE50k.md` | N=10 |
| `Resultados_experimentos/Exp_trajectories/ANALISIS_TRAJECTORIES.md` | Trayectorias |
| `Resultados_experimentos/Exp_fixbooks/ANALISIS_FIXBOOKS.md` | Comparación libros vivos |
| `Resultados_experimentos/Exp_confirmacion/ANALISIS_CONFIRMACION.md` | N=30 confirmatorio |
| `Recursos/JUSTIFICACION_calibracion_chile.md` | Calibración a Chile (PGCT 2026) |
| `Docu/` | Especificación del modelo + ODD |
| `Entregas taller/Escritto_final/EntregaFinal/` | Tesis LaTeX (`main.tex` y capítulos) |

## Notas para agentes

- **No hay tests automatizados** — la verificación es visual (GUI) o por análisis de CSV.
- **El modelo tarda miles de ticks** en converger; 50k+ ticks es lo normal.
- **Los experimentos se definen en XML** compatible con BehaviorSpace (DTD `behaviorspace.dtd`).
- **No modificar `ABM_Original.nlogo`** — todo cambio va en los modelos de tesis.
- **Equivalencia bit-a-bit**: con `institutional-memory=1, audit-noise=0`,
  `ABM_TESIS_CHANGES.nlogo` reproduce `ABM_Original.nlogo` (seeds 42, 7, 100; 1000 ticks;
  3 estrategias). **FIXBOOKS no es equivalente**: los libros vivos cambian la dinámica.
  El fix se apoya en (a) captura de historial al inicio de `go` antes de `make-audit` y
  (b) guarda `any-audit-happened` para replicar la guarda original.
- **Captura de historial**: `ask turtle w` por who-number (no `ask tax-payers`) para no
  consumir aleatorio del agentset.
- **Equivalencia/reglas**: no declarar resultados nuevos sin revisar N; toda extensión
  secuencial de N debe declararse (N=10 y N=30 ya analizados).
- **Pre-registrar reglas de decisión** antes de mirar resultados; reportar también
  resultados nulos o incómodos (dip test incluido).
- **Datos crudos no van a git**: `server_runs/data/raw/` y `data/merged/` están ignorados;
  `data/slim/` (cada 100 ticks) y los finales sí se versionan.
- **Español** en documentos; inglés solo si se apunta a revista.
