# Tesis Magíster — ABM de evasión tributaria (UAI)

Simulaciones en NetLogo de evasión tributaria (modelo basado en agentes), extensión del
modelo de Canessa–Peña–Quezada. La pregunta de investigación actual es **cómo interactúan
la cobertura de fiscalización, la estrategia de selección de auditores y la memoria social
para producir cumplimiento alto, colapso o biestabilidad**.

Repo: `git@github.com:MateoTaito/tesis.git` (rama `main`).

## Estado actual (27 nov 2026)

- **Marco decidido — Enfoque A**: la tesis se articula alrededor de **cobertura ×
  focalización × memoria social**. La memoria institucional (`institutional-memory`,
  `audit-noise`) **sale del relato**: los parámetros siguen en el modelo, pinneados en
  `k=1`, `noise=0`, y quedan solo como brecha futura.
- **El experimento definitivo está corriendo en un servidor aparte**, en la rama
  `server_exp_runs`. El avance se monitorea en `server_runs/STATUS.md` del remoto
  (`git show origin/server_exp_runs:server_runs/STATUS.md`). No lanzar una segunda
  instancia del supervisor.
- La tesis está en reescritura: `Problema`, `Estado del Arte` e `Hipótesis` giran hoy en
  torno a memoria institucional y deben rehacerse. `Metodología`, `Resultados` y
  `Conclusiones` aún no existen.

## Modelos

| Archivo | Rol |
|---|---|
| `ABM_Original.nlogo` | Referencia de Canessa. **No modificar.** |
| `ABM_TESIS_CHANGES.nlogo` | Extensión con memoria institucional + switches visuales |
| `ABM_TESIS_FIXBOOKS.nlogo` | **Modelo canónico actual**: CHANGES + libros vivos (`income-reported = pct-income-report × income` cada tick) |

md5 de `ABM_TESIS_FIXBOOKS.nlogo` (idéntico en `main` y `server_exp_runs`):
`eaab6fc316d5d61ffb2801b622e800be`.

## Experimento definitivo

Diseño pre-registrado: **8 tasas × 3 estrategias × 2 PF**, con N=30 para
`strategic`/`random`, N=15 para `income-level` y N=5 para los controles per-step.
En total **1.660 runs**: 1.360 a 50k ticks + 300 a 100k en las celdas conflictivas.

- `audit-rate`: {0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04}
- `strategy`: {random, strategic, income-level}
- `period-frauds`: {1, 5}
- `institutional-memory=1`, `audit-noise=0`; switches visuales en `false`.
- per-step solo para `strategic` (480 runs); `random` e `income-level` solo valor final
  (controles per-step aparte).
- Se reportan **ambas métricas**: valor final y ventana 30k–50k.
- Regla para 100k: celdas sin convergencia o con fracción en techo entre 0.10 y 0.90.

Harness, XMLs y guía operativa: `server_runs/README_SERVIDOR.md`.

## Hallazgos establecidos

1. El "umbral 0.04" del barrido a 10k era transitorio; a 50k, `strategic PF1` domina en
   todo el rango (p<0.0001).
2. La zona crítica es ~0.02: `strategic PF5` colapsa en 0.015, es indeterminado/bimodal
   en 0.02 y satura en techo desde 0.025. `random` es determinista en todas las celdas.
3. El fenómeno es del **targeting**, no de PF5: PF1 muestra lo mismo desplazado.
4. Los **libros vivos** son load-bearing: suben niveles, colapsan varianzas, eliminan el
   escape de PF1 y vuelven PF5 bimodal genuino.
5. No hay contagio vecinal de evasión; solo se propaga la disuasión. La "velocidad de
   expansión del fraude" no es medible; la de la auditoría sí.
6. Justificación sustantiva: el SII es "strategic" (67% de horas al 2.8% de
   contribuyentes) pero opera a cobertura 0.1–0.3%, bajo el umbral del modelo. Ley 21.713
   aporta horizonte de 3 años, denunciante anónimo y fiscalización de grupos.

Detalle y caveats: `CONTEXTO.md`, `Notas/00_indice.md` y
`Resultados_experimentos/*/ANALISIS_*.md`.

## Estructura del repo

| Ruta | Contenido |
|---|---|
| `ABM_*.nlogo` | Modelos NetLogo |
| `Docu/` | Especificación del modelo y protocolo ODD |
| `Notas/` | Notas de trabajo (fase, contagio, justificación sustantiva) |
| `Entregas taller/Escrito_final/EntregaFinal/` | Documento de tesis en LaTeX (`main.tex`, capítulos) |
| `Resultados_experimentos/` | Experimentos previos, CSV finales, scripts y venv de análisis |
| `server_runs/` | Harness del experimento definitivo (XMLs, supervisor, merge, status) |
| `Recursos/` | Calibración a Chile, PGCT 2026, changelog |

## Entorno local

- NetLogo 6.4.0 en `/home/mts/local/netlogo`; wrappers `netlogo` y `netlogo-headless`
  en `~/.local/bin` (requiere ese directorio en `PATH`).
- venv de análisis en `Resultados_experimentos/venv/` (`pandas`, `matplotlib`, `seaborn`,
  `numpy`).

```bash
# GUI
netlogo ABM_TESIS_FIXBOOKS.nlogo

# Headless (ejemplo)
netlogo-headless --model ABM_TESIS_FIXBOOKS.nlogo \
  --setup-file server_runs/xml/smoke.xml --experiment smoke --table salida.csv

# Gráficos de análisis
cd Resultados_experimentos && source venv/bin/activate && python3 plot_interaction_analysis.py
```

## Reglas de trabajo

- No modificar `ABM_Original.nlogo`.
- Declarar toda extensión secuencial de N (N=10 y N=30 ya analizados).
- Pre-registrar las reglas de decisión antes de mirar resultados.
- Reportar también los resultados nulos o incómodos (dip test incluido).
- Documentos en español; inglés solo si se apunta a una revista.
