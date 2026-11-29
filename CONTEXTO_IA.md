# Brief de contexto para una IA — Tesis de magíster (UAI): ABM de evasión tributaria

**Versión:** 28 de noviembre de 2026.  
**Para:** una IA que colaborará en análisis, escritura, revisión de literatura o preparación de defensa.  
**Cómo usarlo:** leer completo antes de responder. No inventar resultados. Distinguir siempre entre **hallazgo establecido**, **resultado provisional**, **hipótesis propuesta** y **decisión de diseño**. Si un dato no está aquí, preguntar antes de asumirlo.

---

## 0. Resumen ejecutivo en 10 líneas

1. Tesis de magíster UAI: ABM en NetLogo de evasión tributaria, extensión de Canessa–Peña–Quezada.
2. Pregunta actual: cómo interactúan **cobertura de fiscalización × estrategia de selección × memoria social** para producir cumplimiento alto, colapso o biestabilidad.
3. **Enfoque A (26 nov 2026):** la memoria institucional sale del relato; queda pinneada en `k=1`, `noise=0` y como línea futura.
4. Modelo canónico: `ABM_TESIS_FIXBOOKS.nlogo` (md5 `eaab6fc316d5d61ffb2801b622e800be`), con libros vivos.
5. El **experimento definitivo está corriendo en un servidor aparte**, rama `server_exp_runs`, lanzado con `server_runs/supervisor.sh` en tmux.
6. Diseño: 8 tasas × 3 estrategias × 2 PF; N=30 strategic/random, N=15 income-level, N=5 controles per-step; 1.660 runs (1.360 a 50k + 300 a 100k).
7. El estado autoritativo es el remoto: `git show origin/server_exp_runs:server_runs/STATUS.md`. No lanzar otra instancia ni duplicar corridas.
8. Hallazgos previos: el umbral 0.04 era transitorio; la zona crítica es ~0.02; el fenómeno es del targeting, no de PF5; los libros vivos son load-bearing; no hay contagio vecinal de evasión.
9. La tesis debe reescribirse: título, Problema, Estado del Arte e Hipótesis giran hoy en torno a memoria institucional; Metodología, Resultados y Conclusiones no existen aún.
10. El “piso firme” se construye con una cadena: supuestos explícitos + código reproducible + calibración a Chile + pre-registro + robustez + triangulación con evidencia de campo + límites declarados.

---

## 1. Identidad del proyecto

- **Autor:** Mateo Taito Stambuk.
- **Programa:** Magíster en Ciencias de la Ingeniería, mención Tecnologías de la Información, Universidad Adolfo Ibáñez (UAI).
- **Profesores guía:** Danilo Bórquez, Enrique Canessa, Richard Peña, Ariel Quezada.
- **Repo:** `git@github.com:MateoTaito/tesis.git`.
- **Rama principal:** `main`; los experimentos corren en `server_exp_runs`.
- **Título actual en `main.tex` (obsoleto):** “Simulaciones de Cumplimiento Tributario: La Interacción entre la Memoria Institucional y la Memoria Social en Modelos Basados en Agentes”.
- **Título propuesto para el Enfoque A:** “Cobertura, focalización y memoria social en la evasión tributaria: un modelo basado en agentes” (o variante; el título actual debe cambiarse).
- **Palabras clave actuales:** cumplimiento tributario, evasión fiscal, modelos basados en agentes, memoria institucional, memoria social, auditoría retrospectiva. Deben actualizarse a cobertura, focalización/targeting, memoria social, biestabilidad.

---

## 2. Pregunta de investigación y marco actual (Enfoque A)

### 2.1 Pregunta

**¿Cómo interactúan la cobertura de fiscalización, la estrategia de selección de auditores y la memoria social de los contribuyentes para producir cumplimiento alto, colapso o biestabilidad en un ABM de evasión tributaria?**

Subpreguntas:

- ¿Existe un piso de cobertura bajo el cual la focalización por riesgo deja de ser superior a la selección aleatoria?
- ¿La memoria social corta vs larga (PF=1 vs PF=5) modula ese umbral?
- ¿La focalización por nivel de ingreso queda dominada en todo el rango?
- ¿La zona crítica produce bimodalidad genuina o solo dispersión/transitorios lentos?
- ¿Qué implicancias cautious se siguen para el SII y la Ley 21.713?

### 2.2 Los tres ejes

1. **Cobertura (`actual-audit-rate`):** proporción del universo auditada por tick. En el modelo, `round(actual-audit-rate × 500)` contribuyentes por tick. Dominio experimental: `{0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04}`.
2. **Focalización (`tax-payer-audit-selection`):** `random`, `income-level`, `strategic`. La estrategia define a quién se audita, no cuánto se audita.
3. **Memoria social (`period-frauds`, PF):** número de períodos hacia atrás que el contribuyente observa las detecciones en su vecindad Moore. PF=1 (corta) vs PF=5 (larga).

### 2.3 Enfoque A (decisión del 26 nov 2026)

La **memoria institucional** (`institutional-memory`, `audit-noise`) **sale del relato central**. Los parámetros siguen existiendo en el modelo, pero quedan **pinneados en `institutional-memory=1` y `audit-noise=0`**. Se mencionan solo como:

- decisión de alcance,
- condición de borde,
- línea futura de investigación.

**Por qué salió:**

- Los resultados previos mostraron que la memoria institucional no era la dimensión load-bearing en el escenario calibrado; H1 fue rechazada y el ruido no era testeable porque `audit-noise` estaba en 0.
- El fenómeno robusto que quedó es la interacción **cobertura × targeting × memoria social**.
- La tesis necesitaba un relato más simple y defendible, con menos mecanismos y más foco en el resultado estructural.
- `k=1`/`noise=0` permite además la réplica del modelo base y reduce el espacio de hipótesis.

**Qué queda del viejo enfoque:**

- El modelo conserva la maquinaria de memoria institucional (historial, ventana, ruido, `audited-periods`).
- `Hokamp (2014)` y el back-auditing quedan como precedente y línea futura.
- No se generan celdas experimentales para `k>1` ni `noise>0`.

### 2.4 El puzzle sustantivo

El SII real es **estratégico**: el 67% de las horas de fiscalización en oficinas se dirige al 2,8% de los contribuyentes, que aportan el 81% de la recaudación (PGCT 2026, p. 21). Pero su cobertura efectiva es **muy baja**: 5.891 auditorías / 6.048.466 contribuyentes ≈ 0,097%; sumando revisiones de cumplimiento, 0,34%. El modelo pregunta: **¿paga focalizar cuando la cobertura es escasa?** La hipótesis es que bajo cierto piso de cobertura el targeting ingenuo concentra señales donde no rinde y deja regiones sin disuasión; sobre el piso, el targeting domina.

---

## 3. Estado actual del proyecto (28 nov 2026)

### 3.1 Experimento definitivo en ejecución

- **Máquina:** servidor aparte, no esta máquina local.
- **Rama:** `server_exp_runs`.
- **Lanzamiento:** `server_runs/supervisor.sh` dentro de `tmux` (sesión `tesis`), con `@reboot` en crontab como red de seguridad.
- **Último commit remoto observado:** `c58aa1b server runs: inicio`.
- **Último `STATUS.md` remoto observado:** 2026-11-27 15:02:16; todas las filas en “en curso”, 0 runs fusionados. Es esperable si la primera tanda aún no terminó; **consultar el remoto para el estado actual**.
- **Estado autoritativo:** `git show origin/server_exp_runs:server_runs/STATUS.md`. El `server_runs/STATUS.md` local puede estar desactualizado.
- **Regla:** no lanzar el supervisor en esta máquina ni duplicar corridas salvo pedido explícito.

### 3.2 Qué está pendiente

- Terminar las 1.660 corridas.
- Hacer merge/slim/status de las tandas.
- Analizar la zona de fase completa (8 tasas), ambas métricas (valor final y ventana 30k–50k).
- Decidir y ejecutar 100k solo en celdas conflictivas según la regla pre-registrada.
- Escribir Metodología, Resultados, Discusión y Conclusiones.
- Reescribir título, Problema, Estado del Arte e Hipótesis.
- Preparar defensa y paper.

### 3.3 Estado de la documentación

- `README.md`, `AGENTS.md` y `CONTEXTO.md` actualizados (commits `ed83071` y anteriores).
- `Notas/07_guia_literatura_y_defensa.md` creado (commit `c418c9c`) con la guía completa de literatura, acceso y defensa.
- `CONTEXTO.md` corregido: md5 real `eaab6fc3...` y total 1.660 runs (no 1.440).

---

## 4. Modelos y código

### 4.1 Archivos

| Archivo | Rol |
|---|---|
| `ABM_Original.nlogo` | Referencia Canessa–Peña–Quezada. **No modificar.** |
| `ABM_TESIS_CHANGES.nlogo` | Extensión con memoria institucional + switches visuales |
| `ABM_TESIS_FIXBOOKS.nlogo` | **Modelo canónico actual:** CHANGES + libros vivos |

**md5 de `ABM_TESIS_FIXBOOKS.nlogo`:** `eaab6fc316d5d61ffb2801b622e800be` (idéntico en `main` y `server_exp_runs`).

### 4.2 Libros vivos

`ABM_TESIS_FIXBOOKS.nlogo` agrega, en `tax-payers-adjust-pct-inc-rep`, después de actualizar `pct-income-report`:

```netlogo
; FIX: libros vivos — el reporte contable sigue al reporte
; conductual cada tick. Sin esto income-reported quedaba congelado en setup.
set income-reported pct-income-report * income
```

Sin esto, `income-reported` quedaba congelado en `setup` y los resultados no eran interpretables. Los libros vivos son **load-bearing**: suben niveles, colapsan varianzas, eliminan el escape de PF1 y hacen que PF5 sea bimodal genuino.

### 4.3 Equivalencia

- Con `institutional-memory=1`, `audit-noise=0`, `ABM_TESIS_CHANGES.nlogo` reproduce **bit-a-bit** `ABM_Original.nlogo` (seeds 42, 7, 100; 1000 ticks; 3 estrategias).
- El fix se apoya en:
  - captura de historial al inicio de `go`, antes de `make-audit`;
  - guarda `any-audit-happened` para replicar la guarda original;
  - captura con `ask turtle w` por who-number, no `ask tax-payers`, para no consumir aleatorio del agentset.
- **`FIXBOOKS` no es equivalente:** los libros vivos cambian la dinámica. No declarar equivalencia bit-a-bit para FIXBOOKS.

### 4.4 Agentes

- **`tax-payers`:** contribuyentes; deciden `pct-income-report`; tienen `income`, `risk-aversion`, `income-reported`, `fiscal-risk-score`, `fraud-detect-hist`, `income-history`, `audited-periods`, `evasion-streak`.
- **`auditors`:** fiscalizadores con `pct-audit-efficiency` (0.5–1), reparto de contribuyentes, fatiga intra-tick (`nr-audits-done -= 0.05` por auditoría/período).

### 4.5 Parámetros base del experimento

| Parámetro | Valor |
|---|---|
| `nr-tax-payers` | 500 |
| `nr-auditors` | 20 |
| `actual-audit-rate` | dominio 0.005–0.04 |
| `tax-rate` | 0.27 |
| `penalty-rate` | 1.5 |
| `learning-rate` | 0.05 |
| `initial-Risk-aversion` | 0.5 |
| `treshold-influence-income` | 1.65 |
| `institutional-memory` | 1 (pinneado) |
| `audit-noise` | 0 (pinneado) |
| `period-frauds` | 1 o 5 |
| `visual-fraud-spread?` | false |
| `start-all-honest?` | false |
| `seed-fraud?` | false |
| `max-nr-simulated-steps` | 50.000 o 100.000 |

### 4.6 Estrategias de selección (reglas exactas del código)

- **`random`:** `n-of (round (actual-audit-rate × nr-tax-payers)) tax-payers`; selección aleatoria.
- **`income-level`:** calcula la mediana de `income-reported`; selecciona hasta N contribuyentes con `income-reported >= mediana`; si faltan, completa al azar entre los no seleccionados. Es decir, **targetea ingreso reportado alto**, no evasión ni ingreso bajo.
- **`strategic`:** calcula `fiscal-risk-score = (1 - pct-income-report) × income × (1 - risk-aversion)` para todos; ordena descendente y selecciona los primeros N. Usa `income` y `risk-aversion` verdaderos, por lo que es un **score tipo oráculo estilizado**, no el algoritmo real del SII.

### 4.7 Proceso de auditoría

1. Se seleccionan `N = round(actual-audit-rate × 500)` contribuyentes.
2. Se reparten entre los 20 auditores.
3. Cada auditor revisa hasta `institutional-memory` períodos por contribuyente; con `k=1`, solo el período actual.
4. Eficiencia efectiva: `pct-audit-efficiency × nr-audits-done × (1 - audit-noise × period-offset)`.
5. Si el período ya fue auditado (`audited-periods`), se salta.
6. Se acumulan penalidades de todos los períodos detectados.
7. Solo si `any-audit-happened` se aplica el resultado al contribuyente (guarda que replica el original).
8. Se marcan los períodos revisados como auditados.
9. `acum_frauds_detected` y `acum_frauds_perpretated` solo se acumulan desde `ticks >= 25000`.

### 4.8 Actualización conductual

- `risk-aversion` se actualiza con `txp-adjust-risk-aversion`, usando penalidad posible, vecinos auditados y vecinos con fraude detectado.
- `pct-income-report` se actualiza multiplicativamente:
  - auditado y fraude detectado: `pct * 1.005^risk-aversion`;
  - auditado sin detección: `pct * 0.998^(1-risk-aversion)`;
  - no auditado: `pct * 0.999^(1-risk-aversion)`;
  - se trunca a 1.
- Luego se actualizan los libros vivos (`income-reported = pct × income`).
- Al final del tick se redraw `income ~ log-normal(16, 7)`.
- `fraud-detect-hist` es una ventana deslizante de tamaño `period-frauds`.

### 4.9 Orden del tick (`go`)

1. Condición de parada (`ticks = max-nr-simulated-steps`).
2. Registro de `PIAR_ticks` y `RA_ticks`.
3. Detección de pseudo estado estacionario (`SS_PIAR`, `SS_RA`).
4. Checkpoint `PIAR_10000`, `PRA_10000` en tick 10000.
5. `seed-fraud?` (off en el experimento).
6. Captura de `income-history` y `audited-periods` (incluye período actual).
7. `make-audit`.
8. Acumulados desde tick 25000 (`acum_prom_PIAR_ags`, `acum_prom_RA_ags`, `acum_delta_inc_real_inc_report`).
9. Ajuste de eficiencia de auditores.
10. Actualización de `risk-aversion`, `pct-income-report` y libros vivos.
11. Redraw de `income`.
12. `tick`.

### 4.10 Métricas

- `PIAR_ticks`: serie temporal de `mean [pct-income-report]`.
- `RA_ticks`: serie temporal de `mean [risk-aversion]`.
- `PIAR_10000`, `PRA_10000`: checkpoint tick 10000.
- `acum_frauds_detected`, `acum_frauds_perpretated` (nombre con typo en el modelo), `acum_frauds_perpretated_all_ags`.
- `SS_PIAR`, `SS_RA`: ticks de pseudo estado estacionario.
- `count tax-payers with [sum fraud-detect-hist > 0] / count tax-payers`: fracción con detección en la ventana.
- `mean [fiscal-risk-score]`.

---

## 5. Diseño experimental definitivo

### 5.1 Diseño factorial

- **8 tasas:** 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04.
- **3 estrategias:** random, strategic, income-level.
- **2 PF:** 1, 5.
- **N:** 30 para strategic y random; 15 para income-level (control negativo); 5 para controles per-step.
- **Horizonte:** 50.000 ticks; 100.000 en celdas conflictivas.
- **Pinneados:** `institutional-memory=1`, `audit-noise=0`, switches visuales en false.
- **Métricas:** valor final y ventana 30k–50k. Se reportan ambas.

### 5.2 Tandas del harness

| Experimento | XML | Runs por invocación | Invocaciones | Total | Notas |
|---|---|---|---|---|---|
| strategic per-step 50k | `strategic_50k_perstep.xml` | 80 (8 tasas × 2 PF × 5 reps) | 6 | 480 (N=30) | per-step; ~5,2 GB |
| random final 50k | `random_50k_final.xml` | 160 (8 × 2 × 10) | 3 | 480 (N=30) | solo valor final |
| income-level final 50k | `income_50k_final.xml` | 80 (8 × 2 × 5) | 3 | 240 (N=15) | control negativo |
| controles per-step 50k | `controles_50k_perstep.xml` | 32 (8 × 2 × 2 estrategias × 1) | 5 | 160 (N=5) | random + income per-step |
| conflictivos 100k | `conflictivos_100k.xml` | 50 (5 tasas × 2 PF × 5) | 6 | 300 (N=30) | strategic, 0.005–0.025 |

**Total:** 1.660 runs (1.360 a 50k + 300 a 100k).

### 5.3 Regla pre-registrada para 100k

Se corre 100k solo en celdas conflictivas: **no convergencia** o **fracción en techo entre 0.10 y 0.90**. Las celdas 100k cubren tasas 0.005–0.025, strategic, PF1 y PF5, N=30.

### 5.4 Reps por invocación vs N final

Los XML tienen `repetitions` menores que el N final; el supervisor llama varias veces al mismo XML y el merge acumula. Por eso:

- strategic: 5 reps × 6 invocaciones = 30;
- random: 10 × 3 = 30;
- income: 5 × 3 = 15;
- controles: 1 × 5 = 5;
- conflictivos: 5 × 6 = 30.

### 5.5 Tamaño y datos

- strategic per-step ≈ 5,2 GB (215 B/fila medidos).
- controles per-step ≈ 2,4 GB.
- Los datos crudos (`data/raw/`, `data/merged/`) **no van a git**; `data/slim/` (cada 100 ticks) y los finales sí se versionan.
- Backups: `tar czf ~/respaldo_raw_$(date +%F).tgz server_runs/data/raw`.

---

## 6. Calibración a Chile

### 6.1 Fuente

`Recursos/JUSTIFICACION_calibracion_chile.md` (nota técnica ex-ante, 2026-09-24) y `Recursos/SII_PGCT_2026.pdf`.

### 6.2 Números ancla

- Universo vigente: **6.048.466** contribuyentes.
- Auditorías puras 2025: **5.891** → **0,097%** anual.
- Auditorías + revisiones de cumplimiento: **20.382** → **0,34%** anual.
- Contribuyentes con acciones de control Renta/IVA: **340.546** → **5,63%** (definición laxa, incluye preventivos/masivos).
- 67% de las horas de fiscalización al 2,8% de contribuyentes; 81% de la recaudación.
- Dotación SII: **4.913**; fiscalizadores: **2.103** (1.774 tributarios + 329 tasadores).
- Carga: ~2,80 auditorías/fiscalizador-año; ~122,7 h/auditoría (cota gruesa).
- Tasa de ocupación informal: **26,5%** (INE, enero–marzo 2026); 2.498.665 personas.
- Evasión IVA: **18,2%** (SII 2023).
- Tasa de impuesto: **27%** (Primera Categoría); sensibilidad 19% (IVA).
- Sanción: `penalty-rate=1.5`, sensibilidad {1.0, 1.5, 2.5}; Código Tributario arts. 53, 97, 200–201.
- Prescripción: 3 años general, 6 años calificados → ancla legal de `k=3`/`k=7` en el viejo enfoque; ahora `k=1` pinneado.

### 6.3 Comparación con el modelo

- Modelo viejo: `actual-audit-rate=0.20` = 20% por tick, ~60–200× la cobertura SII real.
- Modelo nuevo: 0.5%–4% por tick; sigue siendo una **estilización al alza** (1 tick ≠ 1 año), pero devuelve headroom y se acerca al orden de magnitud.
- Centro interpretativo: 2%–3%; no es una estimación de la cobertura chilena, es un régimen de observabilidad.

### 6.4 Caveats de calibración

- 500 agentes vs 6 millones: escala estilizada, no representativa.
- 1 tick ≠ 1 año; la prescripción 3/6 años solo se mapea bajo anualización.
- `penalty-rate` colapsa reajuste + interés + multa en un escalar.
- `audit-noise` (legado) mapea decaimiento empírico de DeBacker et al. (2018) y Beer et al. (2020), pero queda en 0.
- Parámetros conductuales (`initial-Risk-aversion`, `learning-rate`, `treshold-influence-income`) se heredan de Canessa, no de Chile.
- El SII no publica microdatos de asignación; el 67%/2,8% es agregado.

---

## 7. Resultados y hallazgos establecidos

### 7.1 Hallazgos del `CONTEXTO.md`

1. **El “umbral 0.04” del barrido a 10k era transitorio.** A 50k, `strategic PF1` domina en todo el rango (p<0.0001).
2. **La zona crítica es ~0.02.** `strategic PF5` colapsa uniformemente en 0.015 (PIR 0.23–0.34), es indeterminado/bimodal en 0.02 (GMM 0.45/0.90) y satura en techo desde 0.025. `random` es determinista en todas las celdas.
3. **El fenómeno es del targeting, no de PF5.** PF1 muestra lo mismo desplazado (disperso en 0.015, escape raro en 0.02).
4. **Los libros congelados eran load-bearing.** Con libros vivos los niveles suben, las varianzas colapsan, el escape PF1 desaparece y PF5 se vuelve bimodal genuino.
5. **No hay contagio vecinal de evasión.** Solo se propaga la disuasión. La “velocidad de expansión del fraude” no es medible; la de la auditoría sí.
6. **Justificación sustantiva:** el SII es strategic (67% de horas al 2,8% de contribuyentes) pero opera a cobertura 0.1–0.3%, bajo el umbral del modelo. Ley 21.713 aporta horizonte 3 años, denunciante anónimo y fiscalización de grupos.

### 7.2 Confirmatorio N=30 (600 runs, 50k, FIXBOOKS)

Archivo: `Resultados_experimentos/Exp_confirmacion/ANALISIS_CONFIRMACION.md`.

Diseño: 5 tasas {0.015, 0.02, 0.025, 0.03, 0.035} × {random, strategic} × PF {1,5} × 30 reps, 50k ticks, 600 runs, 5h25 en 9 threads.

Resultados:

- **0.015:** strategic PF5 colapso uniforme (0.23–0.34); PF1 dispersa techo-dominante.
- **0.02:** strategic PF5 dispersión total 0.28–0.99 con valle ~0.65–0.78; GMM de 2 componentes con medias **0.45 y 0.90**; Levene sd 0.245 vs controles 0.004–0.017 (p<0.0001). PF1 techo + escape raro (3%).
- **≥0.025:** techo en todo strategic; escapes únicos ocasionales.
- **Curva P(techo):** strategic PF5 traza sigmoide 0 → 0.27 → 1.0; strategic PF1 0.63 → 1.0; random plana en 0 (PF1) y 1 (PF5).
- **Dip test:** frágil; nominal en PF5 0.02 (p=0.045) pero Holm (0.025) no rechaza; en celdas techo salta por outliers. El veredicto afirmativo viene de GMM + Levene + distribuciones, no del dip.
- **Logística destino ~ PIAR_10000:** solo ajustable en PF5 0.02 (coef +0.24, acc 0.73) y PF1 0.015 (+0.28, acc 0.63); lock-in temprano débil a N=30.
- **Veredicto:** “biestabilidad localizada y afirmada”, con el matiz de que el instrumento principal (dip) es el más débil y los fuertes son GMM + Levene + distribuciones.

### 7.3 Qué significa “GMM 0.45/0.90; Levene”

- **GMM:** Gaussian Mixture Model. Se ajustaron 1 vs 2 componentes gaussianos a los 30 valores finales de PIR de `strategic PF5` en 0.02; el BIC eligió 2 componentes con medias 0.45 y 0.90 → dos cuencas separadas, no una sola nube.
- **Levene:** test de igualdad de varianzas. La dispersión de esa celda (sd ≈ 0.245) es mucho mayor que la de los controles en la misma tasa; la heterogeneidad no es ruido menor.
- Juntos sostienen “indeterminación/bimodalidad”; no prueban un mecanismo de dos estados estables.

### 7.4 Qué está pendiente

- Analizar las 8 tasas del experimento definitivo.
- Verificar si la bimodalidad se sostiene con N=30 en todas las celdas.
- Evaluar 100k en las celdas conflictivas.
- Comparar valor final vs ventana 30k–50k.
- Robustez de parámetros (penalty, tax rate, learning rate).
- Posible estrategia híbrida random + riesgo (no está en el experimento actual; sería extensión).
- Redactar Resultados y Discusión.

---

## 8. El cambio de enfoque: qué sale, qué queda, qué se reescribe

### 8.1 Viejo enfoque

- Título y relato: memoria institucional × memoria social × estrategia.
- Hipótesis H1–H5 sobre profundidad `k` y ruido `audit-noise`.
- `k ∈ {1,5,10,15}` (luego {1,3,5,7,15}) y `noise ∈ {0,0.1,0.3,0.5}`.
- Estado del Arte con una sección fuerte sobre back-auditing y memoria institucional.

### 8.2 Nuevo enfoque

- Relato: cobertura × focalización × memoria social.
- `k=1`, `noise=0` pinneados.
- La memoria institucional pasa a “condición de borde / línea futura”.
- El fenómeno central es la zona crítica de cobertura y la interacción con targeting y PF.

### 8.3 Por qué cambió

- Los resultados no respaldaron H1 (más `k` → más cumplimiento); en el base calibrado, `k` no era load-bearing.
- `audit-noise` estaba en 0, así que H2 no era testeable.
- El resultado robusto y publicable es la interacción cobertura × targeting × PF.
- Un relato más simple es más defendible y más fácil de calibrar a Chile.

### 8.4 Qué se conserva

- Modelo base Canessa y FIXBOOKS.
- Libros vivos.
- Memoria social PF=1/5 y vecindad Moore.
- Tres estrategias de selección.
- Harness `server_runs/` y pipeline de análisis.
- Calibración a Chile.
- Diseño factorial, N=30, 50k/100k, pre-registro, tests.

### 8.5 Qué se reescribe

- **Título:** el actual menciona memoria institucional; debe cambiar.
- **Problema:** hoy gira en torno a memoria institucional; debe reorientarse a cobertura/targeting/memoria social.
- **Estado del Arte:** hoy tiene una sección fuerte de memoria institucional; debe reestructurarse.
- **Hipótesis:** H1–H5 actuales son sobre `k`/`noise`; deben reemplazarse.
- **Metodología, Resultados, Conclusiones:** no existen; hay que escribirlas.
- **Keywords:** actualizar.

### 8.6 Nuevo índice propuesto para el Estado del Arte

1. **Cumplimiento tributario: teoría y evidencia.** Allingham–Sandmo, Yitzhaki, Slemrod, Alm, Kleven, Pomeranz, Naritomi.
2. **Fiscalización y targeting.** Hashimzade et al., Bachas et al., SII/PGCT, Ley 21.713.
3. **Memoria social, aprendizaje y normas.** Canessa, Alm et al., Andrei, Noguera, Di Mauro, Chica.
4. **ABM de evasión y validación.** Hokamp, Bloomquist, Hokamp et al. (2018), Railsback & Grimm, Grimm et al. (2020), Windrum et al.
5. **Vacío y contribución.** Interacción cobertura × targeting × memoria social; memoria institucional como frontera.

### 8.7 Nuevas hipótesis propuestas (a pre-registrar antes de ver resultados definitivos)

- **H1 (cobertura):** existe un efecto principal de la cobertura sobre el cumplimiento; a mayor cobertura, mayor PIR, con rendimientos decrecientes.
- **H2 (targeting × cobertura):** la ventaja del targeting estratégico depende de un piso de cobertura; bajo el piso, random o un híbrido pueden dominar; sobre el piso, strategic domina.
- **H3 (memoria social):** PF modula el régimen; PF1 converge a un atractor y PF5 produce bimodalidad/indeterminación en la zona crítica.
- **H4 (income-level):** la focalización por nivel de ingreso queda dominada en todo el rango.
- **H5 (biestabilidad):** en la zona crítica aparece bimodalidad genuina (dos cuencas), no solo dispersión o transitorios lentos.
- **H6 (opcional, extensión):** un híbrido random + top-up por riesgo domina a strategic puro a baja cobertura.

Estas hipótesis son **propuestas**, no resultados. Deben congelarse antes de mirar los CSV definitivos.

---

## 9. Metodología y estrategia de validación

### 9.1 Propósito del modelo

No es predicción. Es **explicación de un mecanismo** y **exploración teórica**: mostrar bajo qué condiciones un mecanismo produce un régimen. La validación es “adecuación para propósito” (Edmonds et al. 2019; Parker 2009), no verdad.

### 9.2 Cadena de validación

1. Supuestos explícitos y justificados.
2. Código reproducible y verificado (réplica del base).
3. Calibración ex-ante a datos independientes (SII/PGCT).
4. Diseño factorial pre-registrado.
5. Robustez (semillas, N, métricas, tests, parámetros).
6. Triangulación con evidencia de campo (Kleven, Pomeranz, Naritomi, Bachas, Alm et al.).
7. Límites declarados.

### 9.3 Herramientas metodológicas

- **ODD/ODD+D** para describir el modelo (Grimm et al. 2020; Müller et al. 2013).
- **Pattern-oriented modeling** para validar contra múltiples patrones (Grimm et al. 2005).
- **Sensitivity analysis** (Thiele et al. 2014).
- **Output analysis** (Lee et al. 2015): réplicas, intervalos, series, varianza.
- **Pre-registro** de hipótesis, N, tests y reglas de decisión.
- **Reporte de resultados nulos y tests frágiles**.

### 9.4 Plan estadístico

- ANOVA factorial / modelos lineales para efectos principales e interacciones.
- Wilcoxon/Mann–Whitney para comparaciones por celda.
- Tamaños de efecto e intervalos, no solo p-valores.
- Holm para multiplicidad.
- Dip test para unimodalidad (con caveats).
- GMM/BIC para número de componentes.
- Levene para igualdad de varianzas.
- Logística para lock-in temprano (PIAR_10000 → destino).
- Reportar valor final y ventana 30k–50k.

### 9.5 Matriz claim–evidencia–límite

| Afirmación | Evidencia | Límite |
|---|---|---|
| El modelo reproduce el base | Réplica bit-a-bit de CHANGES vs Original; diff de código; md5 | FIXBOOKS no es equivalente; libros vivos cambian la dinámica |
| Existe una zona crítica de cobertura | N=30, 50k; colapso 0.015; bimodalidad 0.02; techo ≥0.025; GMM; Levene | El umbral es del modelo, no de Chile; 1 tick ≠ 1 año; cobertura estilizada |
| El fenómeno es del targeting | PF1 muestra el patrón desplazado; income-level dominado | `strategic` es un score oráculo estilizado, no el algoritmo del SII |
| La memoria social modula | PF1 un atractor; PF5 bimodal en 0.02 | PF es memoria gruesa (1/5); no mide memoria real |
| Los libros vivos son load-bearing | Suben niveles, colapsan varianzas, eliminan escape PF1 | Corrección contable, no validación empírica |
| Implicancia: piso de cobertura | Modelo + Hashimzade 2016 + Bachas 2025 + SII | No fija el número; no dice “auditen al azar”; requiere validación externa |

### 9.6 Límites que siempre hay que declarar

- Reglas conductuales estilizadas.
- No distingue ingreso auto-reportado vs información de terceros.
- 1 tick ≠ 1 año.
- No hay imitación de red en el base (solo señales de auditoría en la vecindad).
- `strategic` usa variables verdaderas (oráculo).
- Cobertura 2% es estilización al alza.
- Validez externa requiere validación de campo/piloto.
- El umbral exacto no es una estimación de política.

---

## 10. Infraestructura, comandos y rutas

### 10.1 NetLogo

- Instalado en `/home/mts/local/netlogo` (v6.4.0, Java 17 propio).
- Wrappers en `~/.local/bin`: `netlogo`, `netlogo-headless`. Requiere `~/.local/bin` en `PATH`.

```bash
netlogo ABM_TESIS_FIXBOOKS.nlogo

netlogo-headless \
  --model ABM_TESIS_FIXBOOKS.nlogo \
  --setup-file server_runs/xml/smoke.xml \
  --experiment smoke \
  --table salida.csv
```

### 10.2 Harness `server_runs/`

| Archivo | Función |
|---|---|
| `make_xmls.py` | Genera los 5 XML + smoke + perstep_test |
| `check_env.sh` | Núcleos, RAM, disco, java/netlogo/python |
| `setup_servidor.sh` | Instala Java portátil, NetLogo, venv |
| `smoke_test.sh` | 2 runs × 200 ticks; valida pipeline y push |
| `supervisor.sh` | Tanda → merge → downsample → status → commit → push; reanudable; lock; gate de carga |
| `run_batch.sh` | Ejecuta un XML con `nice 19`, `ionice -c3`, `--threads 8` |
| `merge_batches.py` | Merge streaming; renumeración por run |
| `downsample.py` | Slim cada 100 ticks |
| `status.py` | Actualiza `STATUS.md` |
| `README_SERVIDOR.md` | Guía operativa completa |

### 10.3 Flujo en el servidor

```bash
git clone git@github.com:MateoTaito/tesis.git
cd tesis
git checkout -b server_exp_runs
bash server_runs/check_env.sh
bash server_runs/setup_servidor.sh
bash server_runs/smoke_test.sh        # NO continuar si falla
tmux new -s tesis
bash server_runs/supervisor.sh
# Ctrl-B D para salir sin matar
```

- `@reboot` en crontab para sobrevivir cortes.
- `THREADS=8`, `nice 19`, `ionice -c3`, gate de carga (`MAX_LOAD_FRACTION=0.6`).
- No lanzar en esta máquina ni duplicar.

### 10.4 Análisis

- venv: `Resultados_experimentos/venv/` (`pandas`, `matplotlib`, `seaborn`, `numpy`).
- Scripts:
  - `plot_interaction_analysis.py`
  - `plot_interaction_analysis_3runs.py`
  - `plot_full_inst_mem.py`
  - `plot_postfix.py`
  - `Exp_confirmacion/analyze_confirmacion.py`
- CSV de BehaviorSpace: 6 filas de metadata; datos desde la fila 7.

```bash
cd Resultados_experimentos
source venv/bin/activate
python3 plot_interaction_analysis.py
```

### 10.5 Git y datos

- Datos crudos (`server_runs/data/raw/`, `data/merged/`) **no** se versionan.
- `data/slim/` (cada 100 ticks) y finales sí.
- `logs/` y `.supervisor.lock` ignorados.
- No subir PDFs con copyright al repo.

---

## 11. Documentos y archivos clave

| Archivo | Contenido |
|---|---|
| `CONTEXTO.md` | Traspaso de sesión: decisiones, estado, próximos pasos |
| `AGENTS.md` | Instrucciones para agentes: modelos, entorno, reglas |
| `README.md` | Descripción del proyecto, estado, hallazgos, estructura |
| `Notas/00_indice.md` | Índice de notas |
| `Notas/01_ambiente.md` | Entorno y arreglos |
| `Notas/02_interfaz_y_switches.md` | UI y switches |
| `Notas/03_parametros.md` | Parámetros |
| `Notas/04_contagio_y_velocidades.md` | Contagio y crítica a “velocidades” |
| `Notas/05_cambio_de_fase.md` | Historia de experimentos de fase |
| `Notas/06_justificacion_sustantiva.md` | SII, Ley 21.713, literatura |
| `Notas/07_guia_literatura_y_defensa.md` | Guía completa de literatura, acceso y defensa |
| `Resultados_experimentos/Exp_phase_transition/ANALISIS_PHASE50k.md` | N=10 |
| `Resultados_experimentos/Exp_trajectories/ANALISIS_TRAJECTORIES.md` | Trayectorias |
| `Resultados_experimentos/Exp_fixbooks/ANALISIS_FIXBOOKS.md` | Libros vivos |
| `Resultados_experimentos/Exp_confirmacion/ANALISIS_CONFIRMACION.md` | N=30 confirmatorio |
| `Recursos/JUSTIFICACION_calibracion_chile.md` | Calibración a Chile |
| `Recursos/SII_PGCT_2026.pdf` | PGCT 2026 |
| `Docu/` | Especificación del modelo y ODD |
| `Entregas taller/Escrito_final/EntregaFinal/` | Tesis LaTeX (`main.tex`, capítulos) |
| `Papers/` | 15 PDFs de literatura |
| `server_runs/README_SERVIDOR.md` | Guía del harness |
| `server_runs/STATUS.md` | Estado local (puede estar desactualizado) |

---

## 12. Literatura: núcleo, segunda capa, plan y acceso

### 12.1 Núcleo de defensa (★★★)

| Referencia | Qué aporta |
|---|---|
| **Canessa, Peña & Quezada (2025)**, *Tax Compliance Agent-Based Models* (manuscrito) | Modelo base: reglas, métricas, ANOVAs, límites. Dominar código y paper |
| **Epstein (2006)**, *Generative Social Science* | Explicar = generar el patrón macro desde reglas micro; base epistemológica |
| **Railsback & Grimm (2019)**, *Agent-Based and Individual-Based Modeling* | Manual de diseño, ODD, POM, calibración, sensibilidad, NetLogo |
| **Grimm et al. (2020)**, ODD update, *JASSS* 23(2):7 | Estándar de descripción; “purpose and patterns” |
| **Windrum, Fagiolo & Moneta (2007)**, *JASSS* 10(2):8 | Taxonomía de validación de ABM; problemas no resueltos |
| **Edmonds et al. (2019)**, *JASSS* 22(3):6 | Propósitos de modelación y criterios de validez dependientes del propósito |
| **Allingham & Sandmo (1972)**, *JPubE* | Modelo canónico de evasión bajo incertidumbre |
| **Slemrod (2019)**, *JEL* 57(4):904–954 | Síntesis moderna de compliance y enforcement |
| **Kleven et al. (2011)**, *Econometrica* 79(3):651–692 | Experimento de campo; información de terceros; límite de lo modelable |
| **Hashimzade, Myles & Rablen (2016)**, *JEBO* 124:130–145 | ABM de targeting predictivo; precedente central |
| **Bachas et al. (2025)**, “Algorithms and Bureaucrats” | Targeting ingenuo vs expertos; análogo real |
| **Alm (2012)**, *ITAX* 19(1):54–77 | Teoría + experimentos + campo |
| **Scheffer et al. (2009)**, *Nature* 461:53–59 | Transiciones críticas y estados alternativos |

### 12.2 Segunda capa (para escribir)

**ABM y método:** Epstein & Axtell (1996); Bonabeau (2002); Gilbert & Troitzsch (2005); Grimm et al. (2005); Müller et al. (2013); Thiele, Kurth & Grimm (2014), *JASSS* 17(3):11; Lee et al. (2015), *JASSS* 18(4):4.

**Teoría y evidencia fiscal:** Yitzhaki (1974); Andreoni, Erard & Feinstein (1998); Slemrod (2007); Alm (2019); Kirchler, Hoelzl & Wahl (2008); Luttmer & Singhal (2014); Pomeranz (2015), *AER* 105(8):2539–2569 (Chile); Naritomi (2019), *AER* 109(9):3031–3072.

**ABM de evasión:** Hokamp & Pickhardt (2010); Hokamp (2014); Andrei, Comer & Koehler (2014); Noguera et al. (2014); Di Mauro, Pluchino & Biondo (2019); Bloomquist (2011); Bloomquist & Koehler (2015); Hokamp, Gulyás, Koehler & Wijesinghe (eds., 2018); Hokamp (2024).

**Modelar personas:** Simon (1955); Kahneman & Tversky (1979); Gigerenzer & Selten (2002); Fehr & Schmidt (1999); Ostrom (1998); Ajzen (1991); Bandura (1977); Kirchler (2007); Schlüter et al. (2017); Groeneveld et al. (2017); Müller-Hansen et al. (2017).

**Estadística y biestabilidad:** Hartigan & Hartigan (1985); McLachlan & Peel (2000); Gelman (2005); Dakos et al. (2012); Cumming (2014).

**Filosofía de simulación (opcional):** Grüne-Yanoff & Weirich (2010); Winsberg (2010); Oreskes et al. (1994); Parker (2009).

### 12.3 Lo que ya está en `Papers/`

| PDF | Para qué |
|---|---|
| `(291225) Paper_Tax Compliance...Canessa...pdf` | Modelo base ★★★ |
| `hashimzade2016.pdf` | Targeting predictivo ★★★ |
| `alm2017.pdf` | Peer effects ★★★ |
| `andrei2014.pdf` | Redes ★★ |
| `hokamp2014.pdf` | Back auditing ★★ |
| `hokamp2010.pdf` | Heterogeneidad e imitación ★★ |
| `hashimzade2014.pdf` | Estrategias de auditoría ★★ |
| `hashimzade2016_2.pdf` | Risk-based audits ★★ |
| `debacker2018.pdf` | Decaimiento del efecto auditoría ★★ |
| `beer2020.pdf` | Audits deter/provoke ★★ |
| `dimauro2019.pdf` | Contagio y umbral ★★ |
| `garciaalvarado2019.pdf` | Redes ★ |
| `chica2021.pdf` | Juego evolutivo ★ |
| `Arslan2013.pdf` | Vecindad ★ |
| `bloomquist2010.pdf` | Coordinación evolutiva ★ |
| `Revision_Literatura_Memoria_ABM_Tax_Evasion.md` | Mapa bibliográfico; su sección de gaps es del marco viejo; verificar SSRN 2025–2026 |

El PDF `Efecto de la vecindad...GARCH...` no es de este tema.

### 12.4 Plan de lectura de 6 semanas

| Semana | Lectura | Producto |
|---|---|---|
| 1 | Epstein 2006; Railsback & Grimm 2019 (primera mitad); Edmonds et al. 2019 | 1 página: qué tipo de modelo es y para qué es adecuado |
| 2 | Windrum et al. 2007; Grimm et al. 2020; Müller et al. 2013; Thiele et al. 2014; Lee et al. 2015 | Borrador de Metodología/validación |
| 3 | Allingham & Sandmo 1972; Yitzhaki 1974; Slemrod 2019; Alm 2012 | Sección de teoría del Estado del Arte |
| 4 | Kleven et al. 2011; Pomeranz 2015; Naritomi 2019; Kirchler et al. 2008; Alm 2019 | Sección de evidencia empírica |
| 5 | Hashimzade et al. 2016; Bachas et al. 2025; Hokamp 2014; Andrei et al. 2014; Di Mauro et al. 2019 | Sección de ABM/targeting y discusión |
| 6 | Scheffer et al. 2009; Hartigan & Hartigan 1985; McLachlan & Peel 2000; Gelman 2005 | Esqueleto de Resultados/Discusión y slides |

### 12.5 Dónde conseguir la literatura

**Orden de búsqueda:**

1. `Papers/` del repo.
2. Revistas open access (JASSS, PLOS).
3. Working papers (NBER, RePEc/IDEAS, SSRN, World Bank).
4. Página del autor / repositorio institucional.
5. Biblioteca UAI: ScienceDirect, Wiley, Springer, JSTOR, Taylor & Francis; VPN; préstamo interbibliotecario; solicitud de compra.
6. Correo al autor.

**Acceso por semana:**

| Semana | Lectura | Dónde |
|---|---|---|
| 1 | Epstein 2006 | Libro (Princeton UP); biblioteca UAI o compra; Google Books preview |
| 1 | Railsback & Grimm 2019 | Libro (Princeton UP); biblioteca UAI o compra; companion `railsback-grimm-abm-book.com` |
| 1 | Edmonds et al. 2019 | JASSS OA: `jasss.org/22/3/6.html` |
| 2 | Windrum et al. 2007 | JASSS OA: `jasss.org/10/2/8.html` |
| 2 | Grimm et al. 2020 | JASSS OA: `jasss.org/23/2/7.html` + Supplement S1 |
| 2 | Müller et al. 2013 | Elsevier; biblioteca UAI; copia en ETH Zürich (`Müller 2013 ODD+D ethz pdf`) |
| 2 | Thiele et al. 2014 | JASSS OA: `jasss.org/17/3/11.html` |
| 2 | Lee et al. 2015 | JASSS OA: `jasss.org/18/4/4.html` |
| 3 | Allingham & Sandmo 1972 | Elsevier; biblioteca UAI; buscar PDF de curso |
| 3 | Yitzhaki 1974 | Elsevier; biblioteca UAI |
| 3 | Slemrod 2019 | NBER w24799: `nber.org/papers/w24799`; AEA paywall |
| 3 | Alm 2012 | Tulane WP: `repec.tulane.edu/RePEc/pdf/tul1213.pdf`; ITAX paywall |
| 4 | Kleven et al. 2011 | PDF de Saez (Berkeley); Econometrica paywall |
| 4 | Pomeranz 2015 | NBER w19199: `nber.org/papers/w19199`; AER paywall |
| 4 | Naritomi 2019 | `joananaritomi.com/research/`; LSE Research Online; AER paywall |
| 4 | Kirchler et al. 2008 | Elsevier; biblioteca UAI |
| 4 | Alm 2019 | Wiley; biblioteca UAI; buscar Tulane WP |
| 5 | Hashimzade et al. 2016 | `Papers/hashimzade2016.pdf` |
| 5 | Bachas et al. 2025 | World Bank Open Knowledge Repository, CEPR DP20608, SSRN, páginas de autores |
| 5 | Hokamp 2014 | `Papers/hokamp2014.pdf` |
| 5 | Andrei et al. 2014 | `Papers/andrei2014.pdf` |
| 5 | Di Mauro et al. 2019 | `Papers/dimauro2019.pdf` |
| 6 | Scheffer et al. 2009 | Nature paywall; biblioteca UAI; página de Scheffer/Wageningen; Google Scholar |
| 6 | Hartigan & Hartigan 1985 | Project Euclid/JSTOR; biblioteca UAI |
| 6 | McLachlan & Peel 2000 | Libro Wiley; biblioteca UAI o compra |
| 6 | Gelman 2005 | Página de Gelman (Columbia); Project Euclid; biblioteca |

**Primeras 48 horas:**

1. Descargar los 5 JASSS y los 4 PDFs gratis (Slemrod, Kleven, Pomeranz, Alm 2012).
2. Copiar a `Lecturas/` los PDFs locales; no re-subirlos a git si no son OA.
3. Pedir a la biblioteca UAI los 3 libros y los paywalled de semanas 3–4.
4. Crear colección Zotero “Tesis” con subcarpetas por semana; renombrar `AutorAño_TituloCorto.pdf`.
5. Empezar por Edmonds et al. 2019 y Windrum et al. 2007.

**No usar Sci-Hub ni sitios piratas.** Casi todo tiene versión legal: OA, working paper, repositorio institucional o biblioteca.

---

## 13. Defensa: historia, preguntas y límites

### 13.1 Historia de 5 minutos

1. **Puzzle:** el SII focaliza estratégicamente, pero su cobertura efectiva es ínfima (0,1–0,3%).
2. **Pregunta:** ¿paga focalizar bajo cobertura escasa?
3. **Modelo:** Canessa + cobertura × estrategia × memoria social, con libros vivos y calibración a Chile.
4. **Resultado:** zona crítica ~0.02; colapso en 0.015; bimodalidad/indeterminación en 0.02; techo desde 0.025; random monótono; PF modula.
5. **Evidencia:** réplica del base, N=30, GMM/dip/Levene, triangulación con evidencia de campo.
6. **Implicancia:** piso de cobertura antes de sofisticar targeting; considerar híbridos; no “randomizar por moda”.
7. **Límites:** el umbral es del modelo, no de Chile; validez externa requiere piloto/validación.

### 13.2 Preguntas probables

1. **¿Por qué ABM y no regresión/experimento?** Mecanismo dinámico con feedback, heterogeneidad y regímenes emergentes; el ABM aísla el mecanismo. Los experimentos de campo complementan.
2. **¿Cómo sabes que el modelo es correcto?** No afirmo verdad; afirmo adecuación para propósito. La evidencia es la cadena: réplica, calibración, robustez, patrones, triangulación, transparencia.
3. **¿Por qué creer el umbral ~0.02?** No crean el número exacto; crean el cambio cualitativo de régimen y sus condiciones de borde. El umbral es del modelo.
4. **¿Qué evidencia empírica respalda el mecanismo?** Kleven 2011, Pomeranz 2015, Naritomi 2019, Bachas 2025, Alm et al. 2017, SII/PGCT 2026. Consistencia, no test.
5. **¿Está calibrado a Chile?** Parcialmente: cobertura, sanciones, tasa, horizonte institucional; parámetros conductuales heredados. Chile estilizado, no pronóstico.
6. **¿No es artefacto de parámetros?** N=30, múltiples tasas, PF1/PF5, ambas métricas, varios tests, reglas pre-registradas; reportamos tests frágiles.
7. **¿Cómo evitas p-hacking?** Pre-registro, reporte de todas las celdas, Holm, declaración de fragilidad, no extender N sin declarar.
8. **¿Qué pasa con la memoria institucional?** Fue el foco original; no era load-bearing en el base calibrado; queda pinneada y como línea futura.
9. **¿Qué implicancias de política?** Piso de cobertura, híbridos, calidad de datos; dirección, no prescripción exacta.
10. **¿Limitaciones?** Reglas estilizadas; no distingue auto-reportado vs terceros; tick ≠ año; sin imitación de red; score oráculo; validez externa pendiente.

### 13.3 Qué no afirmar

- “El umbral de Chile es 2%.”
- “El SII debería auditar al azar.”
- “El modelo predice la recaudación.”
- “La memoria institucional no importa en la realidad.”
- “El modelo prueba causalidad empírica.”
- “Los resultados definitivos ya están.”

---

## 14. Próximos pasos ordenados

1. **Monitorear** el experimento remoto; no duplicar; no tocar la interfaz del harness mientras corre.
2. **Congelar un pre-registro** ahora: hipótesis direccionales, outcomes primarios/secundarios, tests, N, exclusiones, qué cuenta como apoyo/refutación.
3. **Reescribir título, Problema, Estado del Arte e Hipótesis** con el Enfoque A.
4. **Escribir Metodología** ya: ODD, calibración, pre-registro, análisis, validación, límites.
5. **Preparar el pipeline de análisis** para cuando lleguen los CSV: merge/slim/status, verificación de runs, fase completa, ambas métricas, GMM/dip/Levene, 100k, sensibilidad, plots.
6. **Escribir Resultados y Discusión** con la matriz claim–evidencia–límite.
7. **Preparar defensa**: 10 papers núcleo, historia de 5 minutos, mock defense, slides.
8. **Paper** formato Canessa, después de la tesis.
9. **Deck final** con resultados definitivos.

---

## 15. Reglas de trabajo para la IA

1. **Español** en documentos; inglés solo si se apunta a revista.
2. **No inventar resultados.** Distinguir establecido / provisional / hipótesis / decisión.
3. **No modificar `ABM_Original.nlogo`.**
4. **No lanzar el supervisor en esta máquina ni duplicar corridas.**
5. **No romper** `supervisor.sh`, `run_batch.sh`, tags ni formato de `STATUS.md`.
6. **Declarar toda extensión secuencial de N** (N=10 y N=30 ya analizados).
7. **Pre-registrar reglas de decisión** antes de mirar resultados.
8. **Reportar resultados nulos o incómodos** (dip test incluido).
9. **Citar con autor–año** y verificar referencias; no inventar DOI/URL.
10. **Mantener la disciplina claim–evidencia–límite** en cada afirmación.
11. **Preguntar antes de cambiar** el diseño experimental, el modelo o la narrativa.
12. **Usar rutas y líneas** (`archivo:línea`) cuando se refiera a código.
13. **No subir PDFs con copyright** al repo.
14. **No declarar el umbral como estimación de política**; es una condición del modelo.

---

## 16. Glosario

- **ABM:** modelo basado en agentes.
- **PIAR / PIR:** porcentaje de ingreso realmente reportado (`pct-income-report`, media).
- **RA / MRA:** aversión al riesgo (media).
- **PF (`period-frauds`):** ventana de memoria social; 1 o 5.
- **`institutional-memory` (k):** profundidad de revisión retrospectiva del auditor; pinneada en 1.
- **`audit-noise`:** degradación de detección en períodos lejanos; pinneada en 0.
- **Cobertura (`actual-audit-rate`):** fracción del universo auditada por tick.
- **Targeting:** estrategia de selección (`random`, `income-level`, `strategic`).
- **`strategic`:** score `(1-pir)×income×(1-ra)`, top N; oráculo estilizado.
- **`income-level`:** selecciona ingreso reportado ≥ mediana; completa al azar.
- **Libros vivos:** `income-reported = pct-income-report × income` cada tick.
- **Biestabilidad:** dos cuencas/atractores; en el modelo, PF5 0.02 con GMM 0.45/0.90.
- **Techo:** PIR ≈ 1; saturación.
- **Colapso:** PIR bajo y estable (0.23–0.34 en 0.015).
- **Dip test:** test de unimodalidad; frágil.
- **GMM:** Gaussian Mixture Model; número de componentes por BIC.
- **Levene:** test de igualdad de varianzas.
- **Holm:** corrección de multiplicidad.
- **ODD/ODD+D:** protocolo de descripción de ABM.
- **POM:** pattern-oriented modeling.
- **Adecuación para propósito:** criterio de validez según el uso del modelo.

---

## 17. Snapshot de datos clave

| Dato | Valor |
|---|---|
| Fecha del brief | 28 nov 2026 |
| Modelo canónico | `ABM_TESIS_FIXBOOKS.nlogo` |
| md5 | `eaab6fc316d5d61ffb2801b622e800be` |
| Rama de experimentos | `server_exp_runs` |
| Último commit remoto observado | `c58aa1b server runs: inicio` |
| Último `STATUS.md` remoto observado | 2026-11-27 15:02:16, EN CURSO, 0 runs fusionados |
| Diseño | 8 tasas × 3 estrategias × 2 PF |
| N | 30 strategic/random; 15 income; 5 controles |
| Total runs | 1.660 (1.360 a 50k + 300 a 100k) |
| Tasas | 0.005–0.04 |
| PF | 1, 5 |
| Pinneados | `k=1`, `noise=0` |
| Modelo base | `ABM_Original.nlogo` (no tocar) |
| Equivalencia | CHANGES vs Original bit-a-bit; FIXBOOKS no |
| Zona crítica | ~0.02 |
| GMM PF5 0.02 | 0.45 / 0.90 |
| Levene PF5 0.02 | sd 0.245 vs 0.004–0.017 |
| Tesis actual | Problema, EstadoArte, Hipotesis (viejos); Metodología/Resultados/Conclusiones ausentes |
| Guía de literatura | `Notas/07_guia_literatura_y_defensa.md` |
| Repo | `git@github.com:MateoTaito/tesis.git` |
