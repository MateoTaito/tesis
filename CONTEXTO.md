# CONTEXTO — Traspaso de sesión (26 nov 2026)

Documento para retomar el proyecto en otra máquina o sesión. Resume decisiones,
estado y próximos pasos. No es texto de tesis.

---

## 1. Qué es este proyecto

Tesis de magíster (UAI): **ABM de evasión tributaria** en NetLogo, extensión del
modelo de Canessa–Peña–Quezada. Pregunta actual: **cómo interactúan la cobertura de
fiscalización, la estrategia de selección y la memoria social** para producir
cumplimiento alto, colapso o **biestabilidad**.

Repo: `git@github.com:MateoTaito/tesis.git` (rama `main`).

## 2. Decisión de marco (26 nov 2026)

**Enfoque A**: la tesis se reescribe alrededor de **cobertura × focalización ×
memoria social**. La **memoria institucional** (`institutional-memory`, `audit-noise`)
**sale del relato**: no se estudia, no genera celdas, queda solo como brecha futura.
Los parámetros siguen en el modelo, pinneados en `k=1`, `noise=0`.

Consecuencia: hay que **reescribir** `Problema`, `Estado del Arte` e `Hipótesis`
completos (hoy giran en torno a memoria institucional). `Metodologia`, `Resultados`
y `Conclusiones` no existen aún (están comentadas en `main.tex`).

## 3. Modelos

| Archivo | Qué es |
|---|---|
| `ABM_Original.nlogo` | Referencia Canessa. **No tocar.** |
| `ABM_TESIS_CHANGES.nlogo` | Extensión con memoria institucional + switches visuales |
| `ABM_TESIS_FIXBOOKS.nlogo` | **Modelo canónico actual**: igual al anterior + libros vivos (`income-reported = pct-income-report × income` cada tick, 3 líneas) |

Verificación: los experimentos nuevos corren sobre `ABM_TESIS_FIXBOOKS.nlogo`
(md5 `eaab6fc316d5d61ffb2801b622e800be`, idéntico en `main` y `server_exp_runs`).

## 4. Hallazgos establecidos

1. **El "umbral 0.04" del barrido a 10k era transitorio.** A 50k, `strategic PF1`
   domina en todo el rango (p<0.0001).
2. **La zona crítica es ~0.02**, no 0.04: `strategic PF5` colapsa uniforme en 0.015
   (PIR 0.23–0.34), es indeterminado/bimodal en 0.02 (0.27–0.99; GMM 0.45/0.90) y
   satura en techo desde 0.025. `random` es determinista en todas las celdas.
3. **El fenómeno es del targeting, no de PF5**: PF1 muestra lo mismo desplazado
   (disperso en 0.015, escape raro en 0.02).
4. **Libros congelados eran load-bearing**: con libros vivos los niveles suben,
   las varianzas colapsan, el escape PF1 desaparece y PF5 se vuelve bimodal genuino.
5. **No hay contagio vecinal de evasión** en el modelo: solo se propaga la disuasión.
   La "velocidad de expansión del fraude" no es medible; la de la auditoría sí
   (tasa de refresco de señales).
6. **Justificación sustantiva**: el SII real es "strategic" (67% de horas al 2.8% de
   contribuyentes) pero opera a cobertura 0.1–0.3%, bajo el umbral del modelo.
   Ley 21.713 aporta horizonte 3 años, denunciante anónimo y fiscalización de grupos.

## 5. Documentos clave

| Archivo | Contenido |
|---|---|
| `Notas/00_indice.md` | Índice de las 6 notas de trabajo |
| `Notas/05_cambio_de_fase.md` | Historia completa de los experimentos de fase |
| `Notas/06_justificacion_sustantiva.md` | Anclaje SII/Ley 21.713/literatura |
| `Resultados_experimentos/Exp_phase_transition/ANALISIS_PHASE50k.md` | N=10 |
| `Resultados_experimentos/Exp_trajectories/ANALISIS_TRAJECTORIES.md` | Trayectorias |
| `Resultados_experimentos/Exp_fixbooks/ANALISIS_FIXBOOKS.md` | Comparación libros vivos |
| `Resultados_experimentos/Exp_confirmacion/ANALISIS_CONFIRMACION.md` | N=30 confirmatorio |
| `Recursos/JUSTIFICACION_calibracion_chile.md` | Calibración a Chile (PGCT 2026) |

## 6. Experimento definitivo (en ejecución, 27 nov 2026)

Diseño acordado: **8 tasas × 3 estrategias × 2 PF**, con N=30 para `strategic`/`random`,
N=15 para `income-level` y N=5 para los controles per-step. En total **1.660 runs**:
1.360 a 50k ticks + 300 a 100k para las celdas conflictivas.

- `audit-rate`: {0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04}
- estrategias: {random, strategic, income-level}
- `period-frauds`: {1, 5}
- `k=1`, `noise=0` pinneados; switches visuales en false.
- **per-step solo para strategic** (480 runs, ~5,2 GB medidos: 215 B/fila); random e income-level solo
  valor final; controles per-step con N=5 (`random` e `income-level`, ~2,4 GB).
- Se reportan **ambas métricas**: valor final y ventana 30k–50k.
- `income-level` con N=15 (control negativo).

Harness en `server_runs/` (ver `server_runs/README_SERVIDOR.md`). Las corridas están
en marcha en un servidor aparte, rama `server_exp_runs`; el estado autoritativo es
`git show origin/server_exp_runs:server_runs/STATUS.md`.

## 7. Cómo correr en el servidor

```bash
git clone git@github.com:MateoTaito/tesis.git && cd tesis
git checkout -b server_exp_runs
bash server_runs/check_env.sh
bash server_runs/setup_servidor.sh
bash server_runs/smoke_test.sh          # NO continuar si falla
tmux new -s tesis
bash server_runs/supervisor.sh
```

- Reanudable: cuenta runs ya escritos y no repite.
- `@reboot` en crontab para sobrevivir cortes de luz.
- Respeta a otros usuarios: `--threads 8`, `nice 19`, `ionice -c3`, gate de carga.
- Datos crudos NO van a git; `data/slim/` (cada 100 ticks) y finales sí.

## 8. Estado de la infraestructura

| Componente | Estado |
|---|---|
| NetLogo 6.4.0 + venv local | OK (esta máquina) |
| Harness `server_runs/` | OK, smoke test pasa en 5 s |
| XMLs (5 + smoke) | Generados por `make_xmls.py` |
| Merge/slim/status | OK, streaming (soporta GB), renumeración verificada |
| Deck `avance_tesis_sustantivo` | 27 vistas, incluye corrección libros vivos y N=30 |

## 9. Próximos pasos (orden acordado)

1. **Experimento definitivo**: corriendo en el servidor (rama `server_exp_runs`);
   monitorear `STATUS.md` remoto.
2. **Análisis de resultados** (cuando existan): zona de fase completa, ambas métricas.
3. **100k** solo en celdas conflictivas (regla pre-registrada: no convergencia o
   fracción en techo entre 0.10 y 0.90).
4. **Justificación de sensibilidades** de parámetros (ampliar PGCT 2026).
5. **Análisis estadístico** (ANOVA F descriptiva + Welch/Brown–Forsythe + Wilcoxon
   por celda + dip/GMM) — debe entenderse para la defensa.
6. **Tesis completa**: reescribir Problema/Estado del Arte/Hipótesis; escribir
   Metodología, Resultados, Conclusiones.
7. **Paper** (formato Canessa), después de la tesis.
8. **Deck final** con resultados definitivos.

## 10. Reglas de trabajo

- No modificar `ABM_Original.nlogo`.
- Declarar toda extensión secuencial de N (N=10 y N=30 ya analizados).
- Pre-registrar reglas de decisión antes de mirar resultados.
- Reportar también los resultados nulos o incómodos (dip test incluido).
- Español en documentos; inglés solo si se apunta a revista.
