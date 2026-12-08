# Análisis del experimento definitivo

**Modelo:** `ABM_TESIS_FIXBOOKS.nlogo` (libros vivos; `institutional-memory=1`, `audit-noise=0` pinneados).
**Rama:** `personal_pc_def_exp_results`.
**Datos:** `server_runs/data/slim/` (submuestreo cada 100 ticks; finales para random/income).
**Script reproducible:** `Resultados_experimentos/Exp_definitivo/analizar_definitivo.py`.
**Fecha del análisis:** 30 de noviembre de 2026.
**Actualizado:** 8 de diciembre de 2026 (decisiones de presentación del deck).

> Este informe respeta el análisis pre-registrado. Las decisiones ambiguas se resolvieron de la forma más conservadora y se documentan en la sección de métodos y caveats. No se re-ejecutó NetLogo ni se modificó ningún `.nlogo`, XML o dato.

---

## 1. Resumen ejecutivo

1. **La interacción estrategia × memoria social es cualitativa, no un ajuste fino.** Con PF1 (memoria corta), la estrategia estratégica es la mejor en **todas** las tasas: a 0.015 pasa de 0.170 (aleatoria) a 0.929 (estratégica), y a 0.020 de 0.218 a 0.995 (50k). Con PF5 (memoria larga), la estratégica es **la peor** en cobertura baja: a 0.010 rinde 0.216 frente a 0.861 de la aleatoria (diferencia −0.645; Cliff's δ = −1.00); a 0.015, 0.276 frente a 0.958 (−0.682). La ventaja se invierte alrededor de 0.025–0.030.

2. **La zona crítica de PF5 se confirma en 0.015–0.020, pero no como biestabilidad estable.** A 50k, PF5 en 0.015 está en una trampa baja (media 0.276; 96.7% de los runs con PIR < 0.35). En 0.020 la media es 0.537 en el batch de 50k y la distribución es un **continuo amplio** (0.258–0.986), no una bimodalidad limpia: el GMM de 1 componente tiene mejor BIC (ΔBIC = −3.2) y el dip test no rechaza (p = 0.93). En el batch de 100k, la media pareada sube 0.685→0.950 y aparece una mezcla 20/80 entre una componente lenta (0.758) y el techo (0.999); es una mezcla de **tiempos de escape**, no de trampa baja vs. techo. El corte independiente de 50k daba 0.537.

3. **PF1 está desplazado a coberturas más bajas y su mezcla también es transitoria.** A 50k, PF1 en 0.015 se separa en 0.839 (44%) y 0.998 (56%) (ΔBIC = +103), pero el dip test es borderline (p = 0.040) y no sobrevive Holm (p = 0.279). A 100k, 97% de los runs están en el techo. En 0.010, PF1 sigue subiendo: 0.324→0.576 en el batch pareado de 100k (el corte independiente de 50k daba 0.304); los 30 runs se mueven más de 0.05 entre 50k y 100k.

4. **El colapso pre-registrado (PIR < 0.15 sostenido 2.000 ticks) solo identifica PF1 en 0.005.** Colapsan 24/30 runs a 50k (80%; mediana 23.150 ticks; KM 23.800) y 29/30 a 100k (96.7%; mediana 21.900; KM 22.000). Ninguna otra celda estratégica colapsa con esa definición. La trampa de PF5 en 0.005–0.015 queda en PIR 0.16–0.28, **por encima del umbral**, y debe reportarse como “baja conformidad”, no como colapso.

5. **Random es determinista en todas las celdas** (DE ≤ 0.015; en la mayoría ≤ 0.01), y su ranking también depende de PF: con PF5 y cobertura baja es mucho mejor que la estratégica; con PF1 es peor que la estratégica. Income-level queda intermedio en PF5 y es el peor en cobertura alta (0.780 en 0.040, frente a 0.998 de strategic/random).

6. **La heterocedasticidad y la no normalidad invalidan la inferencia clásica.** El ANOVA de dos vías da η² = 0.814 (rate), 0.041 (PF) y 0.115 (interacción) a 50k, pero los residuos tienen curtosis 19.96, Shapiro p < 1e-31 y Levene p = 2.7e-40 (razón de DE máxima/mínima = 128). Los F/p son descriptivos; los tamaños de efecto y los contrastes por celda son la evidencia principal. La interacción es más grande que el efecto principal de PF.

7. **Las correlaciones globales son engañosas (paradoja de Simpson).** PIR vs. tasa de detección: ρ = +0.726 global, pero −0.186 controlando tasa y negativa en casi todas las tasas altas. PIR vs. cobertura de señales: ρ = +0.204 global, pero −0.570 en PF1 y +0.880 en PF5. PIR(10k) vs. PIR final: ρ = +0.839 global, +0.324 controlando tasa; el “lock-in temprano” es fuerte solo en celdas ya comprometidas, no en la transición.

8. **Conclusión sustantiva:** el experimento no respalda una biestabilidad estable entre trampa baja y techo. Respalda una **trampa baja** (PF5 ≤ 0.015; PF1 0.005–0.010), una **transición con escapes heterogéneos** (PF5 0.020; PF1 0.015) y un **techo** (PF5 ≥ 0.025; PF1 ≥ 0.020), con una reversión del ranking de estrategias según PF y cobertura. La aparente “biestabilidad” observada a un horizonte dado es, en estos datos, una mezcla transitoria entre conformidad parcial y total, o entre escape lento y techo. No se declara bimodalidad.

### 1.1 Decisiones de presentación (deck)

La presentación prioriza la comparación de estrategias y los tres regímenes; no todos los análisis del informe se presentan como hallazgos. Las decisiones son:

1. **Hallazgo principal:** reversión cualitativa del ranking strategic vs. random según PF y cobertura. “Trampa”, “transición” y “techo” son una descripción de regímenes, no dos equilibrios estables.
2. **Bimodalidad (H3):** se mantiene como **análisis exploratorio**, no como hallazgo. El deck conserva GMM/BIC como detalle exploratorio y **no muestra las láminas de dip/Holm**; no se declara bimodalidad. El análisis completo queda en la sección 7 y en la tesis. Razón: N=30, 10 comparaciones, 5 tasas a 100k; el diseño no tiene potencia para una conclusión de mezcla.
3. **Colapso:** se mantiene **0,15** como colapso profundo pre-registrado. **0,35** se reporta como baja conformidad, no como colapso. El deck muestra una sensibilidad a 0,35: con ese umbral, una celda que termina en techo (PF1 0.015) “colapsa” por un dip temprano (8/30 a 50k; 11/30 a 100k; mediana ~5.000 ticks), así que el primer cruce no distingue trampa de dip. Si se usa 0,35, exigir estado final <0,35 o no recuperación.
4. **Estadísticos de las tarjetas:** se priorizan mediana/IQR, composición de estados, P(techo) y persistencia; no se usan medias de celdas elegidas a mano como resumen del régimen. La comparación 50k→100k usa solo las corridas de 100k (pareadas); no se mezclan los batches independientes de 50k y 100k.
5. **Gráficos:** se eliminan las líneas de umbral 0,15/0,90, la línea horizontal 0,5 del KM y la vertical 30k en las trayectorias. No se dibujan corridas individuales, salvo la lámina explicativa de las 30 corridas de PF5 0.020. Las figuras del deck son variantes de las canónicas (sección 14.1): fase con líneas continuas, trayectorias media+IQR, trayectorias 100k, colapso 0,35, horizonte solo panel (b) y correlaciones recortadas con eje X completo.
6. **Inferencia:** los F/p del ANOVA son descriptivos; la evidencia son tamaños de efecto, Cliff’s δ, contrastes por celda y transiciones. Las correlaciones son descriptivas, no causales. No se extrapola a Chile.
7. **Lo que no se declara:** biestabilidad estable, bimodalidad robusta, causalidad de las correlaciones, generalización poblacional ni superioridad universal de strategic.
8. **Hallazgos 5 y 6 (ANOVA y correlaciones/Simpson):** quedan en **work in progress** en el deck, detrás de una portada WIP. El contenido no se presenta hasta revisar los cambios pendientes; el análisis completo sigue en las secciones 10–11.

---

## 2. Diseño, datos e integridad

### 2.1 Diseño efectivo

| Fuente | Estrategia | Tasas | PF | N/celda | Horizonte | Resolución |
|---|---|---|---|---|---|---|
| `strategic_50k` | strategic | 8 (0.005–0.040) | 1, 5 | 30 | 50.000 | cada 100 ticks |
| `conflictivos_100k` | strategic | 5 (0.005–0.025) | 1, 5 | 30 | 100.000 | cada 100 ticks |
| `random_50k` | random | 8 | 1, 5 | 30 | 50.000 | solo final |
| `income_50k` | income-level | 8 | 1, 5 | 15 | 50.000 | solo final |
| `controles_50k` | random + income | 8 | 1, 5 | 5 | 50.000 | cada 100 ticks |

Total: 480 + 300 + 480 + 240 + 160 = **1.660 runs**. Parámetros fijos verificados en todos los archivos: 500 contribuyentes, 20 auditores, `tax-rate=0.27`, `penalty-rate=1.5`, `learning-rate=0.05`, `initial-Risk-aversion=0.5`, `threshold=1.65`, `institutional-memory=1`, `audit-noise=0`, switches visuales OFF.

### 2.2 Chequeos de integridad

Todos los chequeos de `integridad.csv` pasaron (`ok=True`):

- **N/celda:** 30/30/15/5/30 exactos; 16 celdas en 50k y 10 en 100k.
- **Duplicados:** 0 en la clave compuesta `(batch, run, rate, pf, strategy, step)`.
- **Filas/run:** 501 (50k), 1.001 (100k), 1 (final-only); step final presente en todos.
- **PIR:** sin NaN, en [0,1]; mínimo 0.1101 (50k) y 0.0457 (100k).
- **Parámetros fijos:** un único valor por columna en cada archivo.
- **Controles N=5 vs final N=30/15:** diferencia máxima de medias = 0.0102 (consistente).

### 2.3 Anomalías y decisiones de datos

1. **`[run number]` está renumerado por celda** por `merge_batches.py` (1–N dentro de cada celda), no es un ID global. Usar `[run number]` solo colisiona runs de celdas distintas. En este análisis el ID es `batch | run | rate | pf | strategy`. Ésta es la anomalía más importante; un análisis que agrupe solo por `[run number]` mezclaría celdas.
2. **Columna `batch`:** se usa solo para construir el ID; se excluye de todos los `groupby` por celda.
3. **`PIAR_10000` tiene un rezago de una fila:** vale 0 en `step=10000` y recién en `step=10100` toma el PIR de 10000. Para el lock-in se usó el PIR observado en `step=10000`, no la columna `PIAR_10000`.
4. **50k y 100k son corridas independientes:** no comparten ningún PIR inicial (0 coincidencias en 480 vs 300 valores). La comparación 50k vs 100k entre archivos es entre runs; la comparación pareada solo es posible **dentro** de las corridas de 100k (snapshot a 50k vs 100k).
5. **Asimetría de resolución:** strategic y controles tienen series cada 100 ticks; random/income solo tienen el valor final (N=30/15). La ventana 30k–50k para random/income solo está disponible en los controles N=5; se reporta como chequeo, no como curva principal.
6. **`SS_PIAR` no es una métrica de estado estacionario válida:** toma valores 0–22.361 (tipo tick), no PIR. No se usó, tal como estaba pre-registrado.
7. **Resolución del colapso:** el detector se aplica sobre la grilla de 100 ticks. Exigir 21 muestras consecutivas < 0.15 es conservador: no genera falsos positivos, pero puede retrasar hasta 100 ticks el primer tick reportado.

---

## 3. Métodos y definiciones

- **PIR:** `mean [pct-income-report] of tax-payers` (0 = evasión total; 1 = cumplimiento total).
- **PIR final:** valor en el último tick (50.000 o 100.000).
- **Ventana:** media de los PIR entre 30.000–50.000 (50k) o 80.000–100.000 (100k).
- **IC95%:** media ± t_{0.975,n−1} · DE/√n.
- **Colapso:** primer tick con PIR < 0.15 en 21 muestras consecutivas (2.000 ticks), sobre la grilla de 100 ticks. Si no ocurre, el run queda censurado al horizonte. Se reporta fracción, cuantiles entre eventos y mediana Kaplan–Meier.
- **Bimodalidad:** dip test de Hartigan (`diptest`) y GMM 1 vs 2 componentes (`sklearn`, covarianza full, 50 inicializaciones, BIC). Holm se aplica **solo a las celdas de baja cobertura** (rate ≤ 0.025; m = 10 por horizonte). ΔBIC = BIC(1) − BIC(2); positivo favorece 2 componentes.
- **Artefactos de techo:** se marca `flag_techo` si mediana > 0.95 y rango < 0.03 (toda la distribución en 3 puntos porcentuales); `flag_outlier` si la componente minoritaria del GMM pesa < 10%; `flag_outlier_techo` si la mediana > 0.90, el rango < 0.10 y la componente minoritaria < 10%. Estas banderas no reemplazan el test: identifican casos donde el dip rechaza por micro-gaps o por un valor aislado.
- **Contrastes:** Welch y Mann–Whitney (dos colas) por celda strategic vs. random; Cohen's d pooled y Cliff's δ = 2U/(n₁n₂) − 1. BH sobre 16 celdas. Con varianzas casi nulas (random), d explota; Cliff's δ y la diferencia de medias son las medidas interpretables.
- **ANOVA:** dos vías rate × PF, celdas balanceadas (N=30), SS tipo I = tipo III por ortogonalidad. Diagnóstico: Shapiro–Wilk, skew, curtosis, Levene (median), razón de DE máxima/mínima. Se agregan Kruskal–Wallis (rate) y Mann–Whitney (PF) como robustez descriptiva.
- **Correlaciones:** Pearson y Spearman globales; Spearman parcial controlando rate (residuos de rangos); Spearman por PF, por tasa y por celda. No se aplicó corrección de múltiples comparaciones a las correlaciones (exploratorias).
- **Software:** Python 3.14, pandas 3.0.6, numpy 2.5.4, scipy 1.18.1, scikit-learn 1.9.1, diptest, matplotlib/seaborn. Figuras a 250 dpi.

---

## 4. Curva de fase

![Curva de fase](fig1_curva_fase.png)

**Tabla 4.1. PIR final a 50.000 ticks (media; DE entre paréntesis).** Strategic y random N=30; income-level N=15.

| audit-rate | strategic PF1 | strategic PF5 | random PF1 | random PF5 | income PF1 | income PF5 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.005 | 0.135 (0.017) | 0.189 (0.007) | 0.073 (0.002) | 0.718 (0.013) | 0.058 (0.003) | 0.526 (0.006) |
| 0.010 | 0.304 (0.068) | 0.216 (0.007) | 0.108 (0.003) | 0.861 (0.014) | 0.111 (0.005) | 0.611 (0.006) |
| 0.015 | 0.929 (0.104) | 0.276 (0.043) | 0.170 (0.006) | 0.958 (0.005) | 0.222 (0.010) | 0.673 (0.004) |
| 0.020 | 0.995 (0.010) | 0.537 (0.197) | 0.218 (0.008) | 0.981 (0.004) | 0.292 (0.012) | 0.701 (0.007) |
| 0.025 | 0.998 (0.002) | 0.976 (0.073) | 0.288 (0.010) | 0.992 (0.003) | 0.360 (0.011) | 0.729 (0.007) |
| 0.030 | 0.998 (0.002) | 0.998 (0.002) | 0.328 (0.008) | 0.997 (0.002) | 0.397 (0.010) | 0.746 (0.008) |
| 0.035 | 0.998 (0.002) | 0.999 (0.002) | 0.381 (0.008) | 0.997 (0.002) | 0.433 (0.009) | 0.772 (0.006) |
| 0.040 | 0.998 (0.002) | 0.998 (0.002) | 0.417 (0.009) | 0.998 (0.002) | 0.447 (0.010) | 0.780 (0.009) |

**Tabla 4.2. PIR final a 100.000 ticks (strategic, N=30).**

| audit-rate | PF1 | PF5 |
|---:|---:|---:|
| 0.005 | 0.110 (0.032) | 0.166 (0.005) |
| 0.010 | 0.576 (0.175) | 0.186 (0.007) |
| 0.015 | 0.992 (0.026) | 0.267 (0.138) |
| 0.020 | 0.998 (0.001) | 0.950 (0.135) |
| 0.025 | 0.998 (0.002) | 0.999 (0.002) |

![Trayectorias](fig3_trayectorias.png)

La evolución temporal (fig3) muestra que las celdas de techo se saturan temprano, mientras que PF5 0.015–0.020 y PF1 0.010–0.015 siguen separándose hasta bien entrada la corrida. En PF1 0.015 se ve la transición desde ~0.37 en 10k hasta ~0.93 en 50k; en PF5 0.020, la mediana se mantiene alrededor de 0.3–0.5 y solo algunos runs escapan antes de 50k.

**Lectura.**

- **PF1:** la estratégica domina a la aleatoria en todo el rango. La brecha es máxima en 0.015–0.020 (+0.759 y +0.777) y se mantiene enorme hasta 0.040 (+0.581). Random PF1 no alcanza el techo ni siquiera en 0.040 (0.417); income-level PF1 es aún menor (0.447 en 0.040).
- **PF5:** el orden se invierte. En 0.005–0.020, random > income > strategic; la estratégica está 0.44–0.68 por debajo de random. En 0.025 la diferencia se reduce a −0.017 (no sustantiva), y desde 0.030 strategic ≈ random > income.
- **Cruce PF1/PF5 dentro de strategic:** en 0.005, PF5 (0.189) > PF1 (0.135); en 0.010 ya se cruzan (PF1 0.304 > PF5 0.216); en 0.015–0.020 PF1 está en techo y PF5 en trampa/transición. El mínimo de PF1 está en 0.005 (0.135); el de PF5 en 0.005–0.010 (0.189–0.216).
- **Techo:** strategic PF5 lo alcanza en 0.025 (0.976; 93.3% de runs > 0.90), no en 0.020 (0.537; 10% > 0.90). Strategic PF1 lo alcanza en 0.020 (0.995; 100%), con 0.015 aún en transición (73.3% > 0.90; mezcla sugestiva, no confirmada). Random PF5 lo alcanza en 0.020 (0.981), random PF1 no lo alcanza en el rango estudiado.
- **100k:** PF1 0.010 sube a 0.576 pero sigue lejos del techo; PF5 0.015 sigue en 0.267 (trampa); PF5 0.020 salta a 0.950 (90% > 0.90). El umbral efectivo de PF5 se angosta entre 0.015 y 0.020 al pasar de 50k a 100k.

**Tabla 4.3. PIR a 10.000 vs 50.000 ticks (strategic, medias).** Muestra por qué el “umbral 0.04” a 10k era transitorio.

| audit-rate | PF1 10k | PF5 10k | PF1 50k | PF5 50k |
|---:|---:|---:|---:|---:|
| 0.005 | 0.22 | 0.27 | 0.135 | 0.189 |
| 0.010 | 0.26 | 0.30 | 0.304 | 0.216 |
| 0.015 | 0.37 | 0.35 | 0.929 | 0.276 |
| 0.020 | 0.46 | 0.38 | 0.995 | 0.537 |
| 0.025 | 0.60 | 0.48 | 0.998 | 0.976 |
| 0.030 | 0.70 | 0.58 | 0.998 | 0.998 |
| 0.035 | 0.87 | 0.78 | 0.998 | 0.999 |
| 0.040 | 0.96 | 0.86 | 0.998 | 0.998 |

---

## 5. Valor final vs. ventana 30k–50k

![Ventana vs final](fig2_ventana_vs_final.png)

**Tabla 5.1. Strategic: PIR final vs. media de la ventana 30k–50k (media; DE).**

| rate | PF1 final | PF1 ventana | PF5 final | PF5 ventana |
|---:|---:|---:|---:|---:|
| 0.005 | 0.135 (0.017) | 0.141 (0.016) | 0.189 (0.007) | 0.198 (0.007) |
| 0.010 | 0.304 (0.068) | 0.279 (0.052) | 0.216 (0.007) | 0.227 (0.008) |
| 0.015 | 0.929 (0.104) | 0.782 (0.107) | 0.276 (0.043) | 0.281 (0.030) |
| 0.020 | 0.995 (0.010) | 0.979 (0.046) | 0.537 (0.197) | 0.454 (0.144) |
| 0.025 | 0.998 (0.002) | 0.998 (0.002) | 0.976 (0.073) | 0.935 (0.121) |
| 0.030 | 0.998 (0.002) | 0.998 (0.002) | 0.998 (0.002) | 0.995 (0.007) |
| 0.035 | 0.998 (0.002) | 0.998 (0.002) | 0.999 (0.002) | 0.999 (0.002) |
| 0.040 | 0.998 (0.002) | 0.998 (0.002) | 0.998 (0.002) | 0.998 (0.002) |

- Las mayores brechas ventana−final están en **PF1 0.015** (−0.147) y **PF5 0.020** (−0.083), exactamente las celdas transicionales: el snapshot final sobreestima el estado “estacionario” porque los runs siguen subiendo durante la ventana.
- En PF5 0.025 la brecha es −0.041: todavía hay runs que escapan dentro de la ventana.
- En las celdas comprometidas (PF1 ≥ 0.020; PF5 ≥ 0.030) la diferencia es ≤ 0.005.
- **Controles per-step N=5:** la diferencia máxima entre media de ventana y final es 0.0102; random/income son esencialmente estacionarios. Esto valida usar el valor final para random/income, pero **no** para strategic en transición.

**Decisión conservadora:** la curva principal usa el valor final (N=30/15). La ventana se reporta como diagnóstico de estacionariedad; en celdas transicionales el valor final debe interpretarse como “PIR al horizonte”, no como equilibrio.

---

## 6. Colapso

![Colapso](fig5_colapso.png)

**Tabla 6.1. Colapso pre-registrado (PIR < 0.15 sostenido 2.000 ticks).**

| Horizonte | rate | PF | n | Eventos | Fracción | Mediana (IQR) ticks | Mediana KM | Censurados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 50k | 0.005 | 1 | 30 | 24 | 0.800 | 23.150 (21.575–24.975) | 23.800 | 6 |
| 100k | 0.005 | 1 | 30 | 29 | 0.967 | 21.900 (19.900–27.800) | 22.000 | 1 |
| 50k | todas las demás | 1/5 | 30 | 0 | 0.000 | — | — | 30 |
| 100k | todas las demás | 1/5 | 30 | 0 | 0.000 | — | — | 30 |

**Hallazgos.**

- El colapso < 0.15 es un fenómeno de **PF1 con cobertura mínima (0.005)**. A 50k colapsan 24/30 (80%); a 100k 29/30 (96.7%). Los tiempos son relativamente tempranos: mediana ~22.000–23.000 ticks, con cola hasta 41.200 (50k) y 50.800 (100k).
- **Ninguna celda PF5 colapsa con esta definición**, aunque varias están en evasión casi total. PF5 0.005 tiene PIR 0.166–0.189 y PF5 0.010 0.186–0.216; PF5 0.015 0.267–0.276. Son **trampas bajas**, no colapsos < 0.15. Reportar solo el colapso < 0.15 subestimaría el fracaso de PF5.
- **Fracción final de “baja conformidad” (PIR final < 0.35)** a 50k: strategic PF1 0.005 = 1.00; PF5 0.005 = 1.00; PF5 0.010 = 1.00; PF5 0.015 = 0.967; PF1 0.010 = 0.767; PF5 0.020 = 0.133. A 100k: PF1 0.005 = 1.00; PF5 0.005/0.010 = 1.00; PF5 0.015 = 0.900; PF1 0.010 = 0.100. Esta métrica captura la trampa que el umbral 0.15 deja afuera.
- La definición pre-registrada se mantiene como primaria; la fracción final < 0.35 es **descriptiva** y no reemplaza el colapso. La sensibilidad al umbral 0.35 se documenta en 6.1–6.2.

### 6.1 Qué cuenta como colapso y dónde poner el umbral

El umbral no es una constante del modelo: es una decisión sustantiva. El 0,15 pre-registrado busca **colapso profundo** (casi evasión total) y solo identifica PF1 0.005. El 0,35 coincide con la frontera superior de la banda baja usada en las tablas de estados; si se aplica el mismo detector de primer cruce sostenido, etiqueta como “colapso” a celdas que después se recuperan.

La diferencia clave es **primer cruce vs. estado final**. El detector busca el primer tick con 21 muestras consecutivas por debajo del umbral. Una celda puede cruzar 0,35 al inicio —el PIR arranca en 0,5 y puede caer— y luego subir al techo. Por eso “0,35 sostenido” no es equivalente a “baja conformidad final”.

Recomendación:

- **0,15:** colapso profundo; definición primaria pre-registrada.
- **0,35:** baja conformidad; reportar como estado, no como colapso.
- Si se usa 0,35 como umbral de fallo, exigir **PIR < 0,35 al final** (o no recuperación después del cruce), no solo el primer cruce.

### 6.2 Sensibilidad: el mismo detector con umbral 0,35

![Colapso con umbral 0.35](fig5_colapso_035.png)

**Tabla 6.2. Colapso con umbral 0.35 (PIR < 0.35 sostenido 2.000 ticks; strategic, N=30).** Se muestran las celdas que ilustran la diferencia; el resto está en la figura.

| Horizonte | Celda | Eventos | Fracción | Mediana (ticks) | Estado final (PIR) |
|---|---:|---:|---:|---:|---|
| 50k | PF1 0.015 | 8/30 | 0.267 | 5.300 | 0.929; 0/30 final <0.35 (techo) |
| 50k | PF5 0.015 | 29/30 | 0.967 | 9.100 | 0.276; 96.7% final <0.35 (trampa) |
| 50k | PF1 0.010 | 30/30 | 1.000 | 3.100 | 0.304; 76.7% final <0.35 (transición/bajo) |
| 50k | PF5 0.020 | 10/30 | 0.333 | 17.350 | 0.537; 13.3% final <0.35 (transición) |
| 100k | PF1 0.015 | 11/30 | 0.367 | 5.200 | 0.992; 0/30 final <0.35 (techo) |
| 100k | PF5 0.015 | 30/30 | 1.000 | 8.650 | 0.267; 90% final <0.35 (trampa) |
| 100k | PF1 0.010 | 30/30 | 1.000 | 2.900 | 0.576; 10% final <0.35 (transición) |
| 100k | PF5 0.020 | 4/30 | 0.133 | 16.600 | 0.950; 3/30 en el medio, 27/30 >0.90 |

**Lectura.**

- Con 0,35, casi todas las celdas de baja cobertura cruzan en los **primeros 10.000 ticks** (medianas 2.900–17.350), mucho antes que el colapso profundo a 0,15 (medianas 21.900–23.200). El evento es un dip temprano, no una trampa.
- **PF1 0.015** es el caso crítico: 8/30 a 50k y 11/30 a 100k “colapsan” a 0,35, con mediana ~5.000 ticks, pero **0/30 terminan bajo 0,35** y 29/30 terminan sobre 0,90 a 100k. Es un falso positivo del primer cruce.
- **PF1 0.010** también cruza 30/30, con mediana ~3.000, pero a 100k solo 10% queda bajo 0,35: es una transición, no una trampa.
- **PF5 0.015** sí es una trampa: 29/30 y 30/30 cruzan, y 96.7%/90% siguen bajo 0,35 al final.
- **PF5 0.020** cruza 10/30 a 50k y 4/30 a 100k; es una transición con escapes, no un colapso.

**Decisión de presentación:** el deck muestra esta sensibilidad como advertencia metodológica (láminas 15–16) y mantiene 0,15 como colapso primario; 0,35 se reporta como baja conformidad. La figura de sensibilidad (`fig5_colapso_035.png`) usa PF1 0.015 en los paneles (b)/(c) justamente porque es el falso positivo más claro.

---

## 7. Bimodalidad

> **Estado en la presentación (deck):** la bimodalidad se trata como **análisis exploratorio (H3)**. El deck conserva GMM/BIC como detalle, omite las láminas de dip/Holm y **no declara bimodalidad**. Esta sección conserva el análisis completo para trazabilidad; la conclusión de presentación es “no se declara; queda como brecha”.

![GMM](fig6_gmm_criticas.png)

**Tabla 7.1. Celdas críticas (strategic; lectura exploratoria).** dip p bruto y Holm (m=10, rate ≤ 0.025); ΔBIC positivo favorece 2 componentes; μ y w son las medias y pesos GMM ordenados.

| Horizonte | rate | PF | Media (DE) | dip p | Holm p | ΔBIC | μ baja / alta | w baja / alta | Lectura |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 50k | 0.015 | 1 | 0.929 (0.104) | 0.040 | 0.279 | +103 | 0.839 / 0.998 | 0.44 / 0.56 | Mezcla GMM fuerte; dip borderline, no sobrevive Holm |
| 50k | 0.015 | 5 | 0.276 (0.043) | 0.865 | 1.000 | +26 | 0.269 / 0.471 | 0.97 / 0.03 | Trampa baja + 1 outlier; no bimodal |
| 50k | 0.020 | 5 | 0.537 (0.197) | 0.932 | 1.000 | −3.2 | 0.427 / 0.738 | 0.65 / 0.35 | **Unimodal amplio** (0.258–0.986); no bimodal |
| 50k | 0.025 | 5 | 0.976 (0.073) | 0.0001 | 0.0009 | +141 | 0.867 / 0.998 | 0.17 / 0.83 | Bimodalidad consistente; 5/30 bajo 0.98 |
| 50k | 0.020 | 1 | 0.995 (0.010) | 1.4e−5 | 0.0001 | +87 | 0.945 / 0.997 | 0.03 / 0.97 | **Outlier aislado en techo**; no sustantiva |
| 50k | 0.025 | 1 | 0.998 (0.002) | 1.2e−5 | 0.0001 | −8.9 | 0.996 / 0.998 | 0.26 / 0.74 | **Artefacto de techo** (rango 0.006) |
| 50k | 0.030 | 1 | 0.998 (0.002) | <1e−15 | — | −10.2 | 0.997 / 0.998 | 0.58 / 0.42 | **Artefacto de techo** (rango 0.004) |
| 100k | 0.010 | 1 | 0.576 (0.175) | 0.264 | 1.000 | +3.6 | 0.397 / 0.711 | 0.43 / 0.57 | Unimodal amplio; aún en tránsito |
| 100k | 0.015 | 1 | 0.992 (0.026) | 0.0003 | 0.0019 | +128 | 0.851 / 0.997 | 0.03 / 0.97 | **Outlier** (1 run bajo); no bimodal |
| 100k | 0.015 | 5 | 0.267 (0.138) | 0.399 | 1.000 | +52 | 0.243 / 0.951 | 0.97 / 0.03 | Trampa baja + 1 escape; no bimodal |
| 100k | 0.020 | 5 | 0.950 (0.135) | 7e−5 | 0.0006 | +178 | 0.758 / 0.999 | 0.20 / 0.80 | Mezcla consistente, pero **escape lento vs techo** |
| 100k | 0.025 | 5 | 0.999 (0.002) | 8e−5 | 0.0006 | −9.5 | 0.998 / 0.999 | 0.22 / 0.78 | **Artefacto de techo** |

**Lectura honesta.**

- **Si se aplican todos los filtros** (dip Holm + ΔBIC > 10 + separación > 1.2), solo **PF5 0.025 a 50k** (0.867/0.998; 17/83) y **PF5 0.020 a 100k** (0.758/0.999; 20/80) pasan. En ambos casos la componente “baja” es **conformidad parcial**, no la trampa baja de ~0.25. Son mezclas de tiempos de escape. **No se declara bimodalidad robusta** con N=30 (ver 1.1).
- **PF5 0.020 a 50k no es bimodal.** El GMM de 2 componentes prefiere 1 (ΔBIC = −3.2) y el dip p = 0.93. La distribución es un continuo 0.258–0.986 con 3 valores altos aislados (0.945, 0.966, 0.986). El GMM 2 que se obtiene (0.427/0.738) parte el continuo, no separa trampa vs techo. Esto **no reproduce** el GMM 0.45/0.90 reportado previamente.
- **PF1 0.015 a 50k** tiene GMM 2 fuerte (0.839/0.998; ΔBIC +103), pero dip p = 0.040 y Holm = 0.279. La evidencia es **sugestiva, no concluyente** con N=30.
- **El umbral 0.90 es descriptivo y no coincide con la separación GMM.** En PF1 0.015, 73.3% de los runs superan 0.90, pero el GMM asigna 44% a la componente baja centrada en 0.839, que incluye valores 0.919–0.962. Por eso la tabla 4.1 dice “73.3% >0.90” y la tabla 7.1 dice “44/56”: no son contradictorios, miden particiones distintas.
- **Los rechazos del dip en celdas techo son artefactos.** Ejemplos: PF1 0.030 (rango 0.995–0.999; dip p < 1e−15; ΔBIC −10.2), PF5 0.030 (rango 0.992–1.000; dip p < 1e−15; ΔBIC −3.7), PF1 0.025 (rango 0.993–0.999). El dip es sensible a micro-gaps de una variable acotada; no debe leerse como bimodalidad sustantiva. PF1 0.020 es un caso intermedio: dip rechaza, pero 29/30 están en 0.993–0.999 y un solo run en 0.945; la componente minoritaria pesa 3%.
- **No hay evidencia de coexistencia estable trampa baja ↔ techo.** La celda que más se acerca es PF5 0.015 a 100k: 27/30 en trampa baja, 2 en estado medio, 1 escape al techo. Es una trampa con escape raro, no una bimodalidad 50/50.

### 7.1 La distribución completa de PF5 0.020 a 50k

![30 corridas PF5 0.020](fig_pf5_0020_50k_runs.png)

**30 corridas de PF5 0.020.** Cada línea es una corrida; el punto final se colorea por estado (bajo <0.35, medio 0.35–0.90, techo >0.90). Línea gruesa = mediana; punteada = media; banda = IQR. La media 0.537 queda por encima de la mediana 0.492 porque 3 corridas terminan sobre 0.90; 4 quedan bajo 0.35. La celda es un continuo: el 0.537 no describe a un run típico. Es la figura usada en el deck (lámina 11).

![Distribuciones](fig4_distribuciones_anova.png)

---

## 8. 50k vs 100k: persistencia, techo y movimiento

![50k vs 100k](fig7_50k_vs_100k.png)

**Tabla 8.1. Mismas celdas strategic (50k y 100k son corridas independientes; N=30).**

| rate | PF | PIR 50k (batch 50k) | PIR 100k (batch 100k) | Techo 50k | Techo 100k | Transición dentro de 100k (50k→100k) |
|---:|---:|---:|---:|---:|---:|---|
| 0.005 | 1 | 0.135 | 0.110 | 0.000 | 0.000 | 30 bajo→bajo |
| 0.005 | 5 | 0.189 | 0.166 | 0.000 | 0.000 | 30 bajo→bajo |
| 0.010 | 1 | 0.304 | 0.576 | 0.000 | 0.000 | 3 bajo→bajo; 16 bajo→medio; 11 medio→medio |
| 0.010 | 5 | 0.216 | 0.186 | 0.000 | 0.000 | 30 bajo→bajo |
| 0.015 | 1 | 0.929 | 0.992 | 0.733 | 0.967 | 1 medio→medio; 8 medio→techo; 21 techo→techo |
| 0.015 | 5 | 0.276 | 0.267 | 0.000 | 0.033 | 27 bajo→bajo; 2 bajo→medio; 1 medio→techo |
| 0.020 | 1 | 0.995 | 0.998 | 1.000 | 1.000 | 30 techo→techo |
| 0.020 | 5 | 0.537 | 0.950 | 0.100 | 0.900 | 3 bajo→medio; 18 medio→techo; 9 techo→techo |
| 0.025 | 1 | 0.998 | 0.998 | 1.000 | 1.000 | 30 techo→techo |
| 0.025 | 5 | 0.976 | 0.999 | 0.933 | 1.000 | 30 techo→techo |

> **No restar las dos primeras columnas:** `PIR 50k` viene del batch independiente de 50k y `PIR 100k` del batch de 100k. La columna de transición usa el tick 50k del propio batch de 100k; es la única comparación pareada. Los valores pareados del batch de 100k son 0.324→0.576 (PF1 0.010), 0.257→0.267 (PF5 0.015) y 0.685→0.950 (PF5 0.020).

**Movimiento (dentro de las corridas de 100k):**

| rate | PF | \|ΔPIR\| 0–50k | \|ΔPIR\| 50–100k | Fracción con \|Δ\| > 0.05 | DE intra 80–100k (mediana) |
|---:|---:|---:|---:|---:|---:|
| 0.010 | 1 | 0.171 | 0.251 | 1.00 | 0.0395 |
| 0.015 | 1 | 0.405 | 0.089 | 0.33 | 0.0000 |
| 0.015 | 5 | 0.244 | 0.046 | 0.10 | 0.0024 |
| 0.020 | 5 | 0.253 | 0.266 | 0.83 | 0.0004 |
| 0.025 | 5 | 0.496 | 0.001 | 0.00 | 0.0000 |

![Trayectorias 100k](fig3_trayectorias_100k.png)

**Trayectorias strategic a 100k.** (cinco tasas conflictivas), media de 30 corridas e IQR por tasa. Es la figura usada en el deck (lámina 10); complementa la comparación pareada de `fig7_50k_vs_100k.png`, no la reemplaza.

**Interpretación.**

- **PF5 0.020 sigue moviéndose:** 25/30 runs (83%) cambian más de 0.05 entre 50k y 100k; 18 pasan de “medio” a techo, 9 ya estaban en techo y 3 pasan de bajo a medio. En el batch de 100k, la media pareada sube 0.685→0.950; el corte independiente de 50k daba 0.537. A 80k–100k la mayoría ya está estable (DE intra mediana 0.0004), pero 3 runs siguen en 0.41–0.72. Es una **convergencia lenta**, no una coexistencia estable.
- **PF5 0.015 está atrapado:** 27/30 siguen bajo (<0.35), 2 pasan a medio, 1 escapa al techo (0.951). La media pareada del batch de 100k no cambia (0.257→0.267); el corte independiente de 50k daba 0.276. Es la trampa baja más clara.
- **PF1 0.010 sigue subiendo:** los 30 runs se mueven >0.05 entre 50k y 100k (media pareada 0.324→0.576; el corte independiente de 50k daba 0.304); 3 siguen bajo, 27 en medio, ninguno en techo. La DE intra 80–100k es 0.0395, la más alta de la tabla: el horizonte de 100k todavía no alcanza.
- **PF1 0.015 converge:** 29/30 ya están en techo a 100k; la aparente bimodalidad de 50k se resuelve hacia arriba.
- **PF5 0.025 converge:** 93% en techo a 50k; 100% a 100k.

**Conclusión:** la aparente bimodalidad de 50k en PF1 0.015 y PF5 0.025 **no persiste** como tal a 100k: se resuelve en techo. La mezcla de PF5 0.020 a 100k persiste, pero es escape lento vs techo, no trampa vs techo. No se declara bimodalidad y no hay evidencia de biestabilidad estable en el rango estudiado.

---

## 9. Contrastes strategic vs random

**Tabla 9.1. Celdas seleccionadas (50k, N=30 por grupo).** Diferencia = strategic − random; Cliff's δ = +1 implica que todos los runs strategic superan a todos los random; −1 lo inverso. Welch p con BH (16 celdas); Levene (median) para varianzas.

| rate | PF | Strategic | Random | Diferencia | Cliff δ | Welch p (BH) | Levene p |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.005 | 1 | 0.135 | 0.073 | +0.061 | +1.00 | <1e−17 | 2.1e−8 |
| 0.005 | 5 | 0.189 | 0.718 | −0.529 | −1.00 | <1e−64 | 3.3e−4 |
| 0.010 | 1 | 0.304 | 0.108 | +0.196 | +1.00 | 1.4e−15 | 5.5e−9 |
| 0.010 | 5 | 0.216 | 0.861 | −0.645 | −1.00 | <1e−69 | 6.1e−3 |
| 0.015 | 1 | 0.929 | 0.170 | +0.759 | +1.00 | <1e−26 | 1.1e−3 |
| 0.015 | 5 | 0.276 | 0.958 | −0.682 | −1.00 | <1e−36 | 2.2e−3 |
| 0.020 | 1 | 0.995 | 0.218 | +0.777 | +1.00 | 1.9e−93 | 0.135 |
| 0.020 | 5 | 0.537 | 0.981 | −0.444 | −0.94 | <1e−12 | 3.4e−7 |
| 0.025 | 1 | 0.998 | 0.288 | +0.710 | +1.00 | <1e−57 | 8.7e−8 |
| 0.025 | 5 | 0.976 | 0.992 | −0.017 | +0.61 | 0.221 | 0.114 |
| 0.030 | 5 | 0.998 | 0.997 | +0.001 | +0.44 | 0.005 | 0.262 |
| 0.040 | 1 | 0.998 | 0.417 | +0.581 | +1.00 | 1.1e−57 | 6.4e−7 |
| 0.040 | 5 | 0.998 | 0.998 | 0.000 | +0.29 | 0.312 | 0.851 |

**Lectura.**

> **Advertencia inferencial.** Con mezclas, techos y varianzas desiguales, el contraste de medias (Welch) y el rank-sum (Wilcoxon) se reportan como **descriptivos**, no como pruebas de una diferencia poblacional. Wilcoxon detecta dominancia estocástica, no una diferencia de medianas, cuando las formas distribucionales difieren; por eso se acompaña de Cliff's δ.

- En PF1, la separación es completa (Cliff = +1) en todas las tasas: no hay solapamiento entre strategic y random. La ventaja es máxima en 0.015–0.020.
- En PF5, la separación también es completa pero **en contra** de strategic en 0.005–0.015 (Cliff = −1). En 0.020 es −0.94. En 0.025 el Cliff cambia a +0.61, pero la diferencia de medias es −0.017 y Welch p = 0.221: la “ventaja” es de forma/techo, no de nivel. En 0.030–0.040 las diferencias son ≤0.001 y no tienen relevancia práctica, aunque algunas p sean <0.05 por la varianza casi nula.
- **Cohen's d no es interpretable** en varias celdas: la razón de DE strategic/random llega a 44 (0.020 PF5) y 21 (0.010 PF1); con DE random ~0.002–0.01, d explota. Se reporta en `contrastes.csv` solo como referencia; la evidencia es Cliff's δ + diferencia de medias.
- **Levene** confirma heterocedasticidad fuerte en las celdas de transición (PF5 0.020 p = 3.4e−7; PF1 0.015 p = 0.001). En techo, Levene puede ser significativo por diferencias de 0.001–0.01, sin relevancia sustantiva.
- **Levene contra income-level (N=15):** también rechaza en PF5 0.020 (p = 2.6e−4) y PF1 0.015 (p = 0.027), pero **no** en PF5 0.025 (p = 0.34) pese a que la DE strategic (0.073) es ~10 veces la de income (0.0067). Es un caso de baja potencia con 5 outliers: el test no debe usarse como prueba de igualdad de varianzas cuando hay mezclas y N desigual.

---

## 10. ANOVA de dos vías (strategic)

**Tabla 10.1. ANOVA rate × PF.**

| Horizonte | Efecto | gl | SS | F | p | η² | η² parcial | ω² |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 50k | rate | 7 | 50.550 | 1862.8 | ~0 | 0.814 | 0.966 | 0.814 |
| 50k | PF | 1 | 2.550 | 657.8 | 5.4e−91 | 0.041 | 0.586 | 0.041 |
| 50k | rate×PF | 7 | 7.167 | 264.1 | 2.0e−157 | 0.115 | 0.799 | 0.115 |
| 100k | rate | 4 | 33.477 | 1201.7 | ~0 | 0.732 | 0.943 | 0.731 |
| 100k | PF | 1 | 3.673 | 527.4 | ~0 | 0.080 | 0.645 | 0.080 |
| 100k | rate×PF | 4 | 6.579 | 236.2 | ~0 | 0.144 | 0.765 | 0.143 |

**Diagnóstico (50k):** Shapiro–Wilk W = 0.588 (p = 3.7e−32); skew = 1.02; curtosis = 19.96; Levene entre 16 celdas W = 19.39 (p = 2.75e−40); DE mínima 0.0015, máxima 0.197 (razón 128). **100k:** W = 0.626, skew = 0.56, curtosis = 23.96, Levene p ≈ 0, razón de DE 124.

**Robustez descriptiva:** Kruskal–Wallis para rate: H = 346.1 (p = 8.6e−71) a 50k; H = 236.0 (p = 6.8e−50) a 100k. Mann–Whitney PF1 vs PF5 **sin bloquear por rate**: p = 0.137 (50k) y p = 0.049 (100k). Es decir, la distribución marginal de PF1 y PF5 es parecida porque sus perfiles por tasa se compensan; el efecto de PF solo aparece al condicionar por rate (o en la interacción).

**Advertencia.** El diseño es una grilla fija de parámetros, no una muestra aleatoria de una población; los F/p suponen normalidad y homocedasticidad, que fallan severamente. Los F/p se reportan como descripción del tamaño de señal, no como inferencia. La interacción η² = 0.115 (50k) es casi tres veces el efecto principal de PF (0.041); el modelado aditivo sería inadecuado. La curtosis 20 y la razón de DE 128 implican que los intervalos de confianza clásicos y los p-valores no son confiables; por eso el análisis principal es por celda con contrastes no paramétricos y tamaños de efecto.

---

## 11. Correlaciones

![Correlaciones](fig8_correlaciones.png)

**Tabla 11.1. Spearman con PIR final (strategic, 50k, N=480 runs).** “Parcial rate” = Spearman de rangos controlando audit-rate.

| Variable | Global ρ | Parcial rate ρ | PF1 ρ | PF5 ρ | Pearson global |
|---|---:|---:|---:|---:|---:|
| Cobertura de señales | +0.204 | +0.242 | −0.570 | +0.880 | +0.674 |
| PRA final | +0.610 | +0.431 | −0.088 | +0.969 | +0.694 |
| Tasa de detección (por 1.000 contribuyente-ticks) | +0.726 | −0.186 | +0.758 | +0.807 | +0.777 |
| PIR(10k) | +0.839 | +0.324 | +0.811 | +0.927 | +0.767 |
| Fiscal-risk-score (exploratorio) | −0.913 | −0.812 | −0.940 | −0.932 | −0.782 |

**Tabla 11.2. Spearman PIR vs. variable dentro de cada tasa (50k).**

| rate | Señales | PRA | Detección |
|---:|---:|---:|---:|
| 0.005 | −0.81 | −0.67 | +0.02 |
| 0.010 | +0.61 | +0.86 | +0.16 |
| 0.015 | +0.93 | +0.97 | −0.39 |
| 0.020 | +0.92 | +0.74 | −0.20 |
| 0.025 | +0.19 | +0.48 | −0.29 |
| 0.030 | +0.18 | +0.61 | −0.50 |
| 0.035 | −0.08 | +0.70 | −0.56 |
| 0.040 | −0.11 | +0.62 | −0.53 |

**Lectura.**

- **Detección:** la correlación global +0.726 es un **artefacto de volumen**: más cobertura → más detecciones y más cumplimiento. Dentro de una tasa, más evasión produce más detecciones; la correlación parcial es −0.186 y es negativa en todas las tasas ≥0.015. No se puede leer “más detección causa más cumplimiento” a partir de la correlación global.
- **Cobertura de señales:** el signo se invierte entre PF1 (−0.570) y PF5 (+0.880). En PF1, los runs con más cobertura de señales son los de menor PIR (más evasión detectada); en PF5, los de mayor PIR tienen más cobertura porque el sistema salió de la trampa. La asociación global +0.204 es una mezcla de ambos regímenes.
- **PRA:** casi nula en PF1 (−0.088) y casi perfecta en PF5 (+0.969). PRA está cerca del techo (0.9–1.0) y es endógena; su correlación no identifica un mecanismo causal.
- **Lock-in temprano:** global +0.839, pero parcial rate +0.324. Dentro de celda las correlaciones son positivas (0.28–0.89), pero en las celdas de transición el PIR(10k) no predice el destino: PF1 0.015 pasa de 0.37 (10k) a 0.93 (50k); PF5 0.020 pasa de 0.38 a 0.54 (50k) y 0.95 (100k). El “lock-in” es fuerte solo en celdas ya comprometidas (trampa baja o techo), no en la transición.
- **Fiscal-risk-score:** ρ = −0.913 global y −0.812 parcial; es un indicador endógeno de presión/prioridad, no una variable exógena. Se reporta como exploratorio, no como mecanismo causal.

---

## 12. Qué se confirma, qué no, qué es nuevo

### 12.1 Se confirma

1. **Zona crítica de strategic PF5 en 0.015–0.020.** A 50k, 0.015 es trampa baja (0.276; 96.7% < 0.35) y 0.020 es transición (0.537); el techo empieza en 0.025 (0.976; 93.3% > 0.90). En el batch de 100k, 0.015 sigue en 0.267 y 0.020 sube 0.685→0.950 (pareado).
2. **Random es determinista en todas las celdas.** DE ≤ 0.015; en la mayoría ≤ 0.01. No hay bimodalidad ni colapso estocástico en random (al menos en el rango y N estudiados).
3. **PF1 muestra el fenómeno desplazado.** La transición de PF1 está en 0.010–0.015: a 50k, 0.015 es una mezcla sugestiva (0.839/0.998), no una bimodalidad confirmada; a 100k, 97% en techo. En 0.010, PF1 sigue subiendo: 0.324→0.576 en el batch pareado de 100k (el corte independiente de 50k daba 0.304).
4. **El “umbral 0.04” a 10k era transitorio.** A 10k, solo 0.040 PF1 está cerca del techo (0.96); a 50k, el techo de PF1 se extendió a 0.020 y el de PF5 a 0.025. La curva de fase depende fuertemente del horizonte.
5. **PF1 0.015 muestra una mezcla GMM fuerte** (ΔBIC +103), pero el dip no sobrevive Holm; se reporta como **exploratoria**, no como bimodalidad confirmada. La mezcla es entre conformidad parcial (~0.84) y techo (~1.00), no entre trampa baja y techo.

### 12.2 No se confirma

1. **“PF5 0.020 es bimodal a 50k con GMM 0.45/0.90”.** No se reproduce. A 50k, PF5 0.020 es un continuo amplio (0.258–0.986), GMM 1 prefiere 1 componente (ΔBIC −3.2) y dip p = 0.93. Los 3 valores altos (0.945–0.986) son outliers, no una segunda moda. A 100k aparece una mezcla 0.758/0.999 (20/80), pero es escape lento vs techo, no trampa vs techo.
2. **“PF1 tiene un escape raro en 0.020”.** A 50k, PF1 0.020 tiene 30/30 runs ≥ 0.945 (media 0.995; mínimo 0.945); no hay escape raro. A 100k, 30/30 ≥ 0.994. El escape raro de este experimento es PF5 0.015 a 100k (1/30 a 0.951).
3. **“Biestabilidad estable trampa baja ↔ techo”.** No hay evidencia. Las mezclas consistentes son 0.867/0.998 (PF5 0.025, 50k) y 0.758/0.999 (PF5 0.020, 100k); la primera se resuelve a techo a 100k y la segunda tiene una componente “baja” que ya está en 0.76, no en 0.25. La trampa baja de PF5 0.015 es unimodal con un escape raro.
4. **“La estrategia estratégica es siempre superior”.** Falso con PF5 y cobertura baja: a 0.010, strategic 0.216 vs random 0.861 (Δ −0.645, Cliff −1.00); a 0.015, 0.276 vs 0.958 (Δ −0.682). La ventaja se invierte alrededor de 0.025–0.030.

### 12.3 Nuevo

1. **Reversión cualitativa del ranking de estrategias por PF × cobertura.** Con PF1: strategic > random > income en todo el rango. Con PF5 y cobertura ≤0.020: random > income > strategic. Con PF5 y cobertura ≥0.030: strategic ≈ random > income. No es un cambio de magnitud: es un cambio de signo y de orden.
2. **Tamaño del fracaso de strategic PF5:** −0.53 a −0.68 de PIR frente a random en 0.005–0.015, con separación completa (Cliff −1). En 0.020, −0.44 (Cliff −0.94). Es el hallazgo más fuerte del experimento.
3. **Mecanismo correlacional: la cobertura de señales se angosta en strategic PF5.** En las celdas de trampa, la fracción de contribuyentes alguna vez señalados es ~0.68–0.74, frente a ~0.97–0.98 en random PF5 y ~0.98–0.99 en strategic PF1. El fiscal-risk-score medio es 1.31 y 1.16 en 0.005–0.010 y 0.85 en 0.015, frente a ~0.0–0.3 en las demás. Consistente con un targeting que se concentra en un subconjunto y deja fuera a una fracción grande; es descriptivo, no causal.
4. **Horizonte: 50k no es estado estacionario en las celdas de transición.** En el batch pareado de 100k, PF1 0.010 sube 0.324→0.576 (30/30 se mueven >0.05) y PF5 0.020 sube 0.685→0.950 (25/30 se mueven >0.05). Los cortes independientes de 50k daban 0.304 y 0.537. Reportar solo 50k sobreestima la trampa de PF5 0.020 y subestima el avance de PF1 0.010.
5. **El colapso <0.15 no captura la trampa de PF5.** PF5 0.005–0.015 está en 0.16–0.28, por encima del umbral; la definición de colapso solo detecta PF1 0.005. Se reporta en paralelo la **fracción final <0.35** como baja conformidad; el 0.35 sostenido se usa solo como sensibilidad (sección 6.2), no como colapso. Las componentes GMM quedan como análisis exploratorio.
6. **La inferencia clásica es engañosa:** la interacción η² = 0.115 supera al efecto principal de PF (0.041); el Mann–Whitney marginal PF1 vs PF5 no es significativo (p = 0.137) mientras la interacción es enorme; la heterocedasticidad (razón de DE 128) y la curtosis 20 invalidan F/p. Los contrastes por celda y Cliff's δ son la evidencia robusta.
7. **Paradoja de Simpson en las correlaciones:** detección +0.726 global vs −0.186 parcial; señales +0.204 global vs −0.570 (PF1)/+0.880 (PF5). Cualquier conclusión mecanística basada en correlaciones globales sería incorrecta.

---

## 13. Caveats y límites

1. **N=30 por celda es modesto para bimodalidad.** El dip test y el GMM tienen baja potencia/estabilidad con N=30; una componente minoritaria de 3–5 runs puede deberse a un outlier. Se marcaron esos casos, pero no se puede descartar que una N mayor revele una mezcla real. Por eso la bimodalidad no se declara en el deck y queda como brecha.
2. **El GMM 2 puede ajustar outliers y colas, no solo modas.** En celdas techo, el BIC prefiere 2 componentes por la varianza casi nula, no por bimodalidad. Se usó la regla de rango/techo y peso minoritario, pero es una decisión metodológica; los resultados crudos están en `bimodalidad.csv`.
3. **No hay random/income a 100k.** La comparación de estrategias a 100k no es posible; solo se compara strategic 50k vs 100k y se usa random 50k como referencia.
4. **50k y 100k son independientes.** La comparación entre horizontes es entre runs; solo la transición 50k→100k dentro de las corridas de 100k es pareada.
5. **Resolver 100 ticks para el colapso** implica una incertidumbre de hasta 100 ticks en el primer tick; el detector es conservador (no anticipa). No se usó el merged de resolución completa.
6. **PIR es una media agregada de 500 agentes.** No se analiza heterogeneidad individual (distribución de `pct-income-report`, quiénes quedan fuera de la cobertura). La conclusión sobre “cobertura de señales” es agregada.
7. **`fiscal-risk-score`, PRA y cobertura de señales son endógenos.** Sus correlaciones describen el estado del sistema, no efectos causales.
8. **La grilla de parámetros es finita.** No se puede localizar el umbral con precisión mayor que el espaciado (0.005); el cruce PF5 está entre 0.015 y 0.020 a 100k, y entre 0.020 y 0.025 a 50k.
9. **No se aplicó corrección de múltiples comparaciones a las correlaciones** (exploratorias). Los contrastes strategic vs random usan BH; los dip usan Holm. Los p del ANOVA son descriptivos.
10. **No se testea formalmente “no biestabilidad”.** Se concluye “no hay evidencia de biestabilidad estable” a partir de GMM/transiciones y de la persistencia a 100k; el dip se reporta solo como análisis exploratorio. No se “demuestra ausencia”.
11. **`SS_PIAR` no es confiable** y no se usó; cualquier análisis previo que lo haya usado como detector de estado estacionario debe revisarse.
12. **Los datos de 50k strategic tienen un mínimo de PIR 0.110**, por lo que el colapso <0.15 es poco frecuente; no debe confundirse “no colapsa” con “cumple”.

---

## 14. Archivos generados

| Archivo | Contenido |
|---|---|
| `analizar_definitivo.py` | Script reproducible completo (carga, validación, tablas, tests, figuras). |
| `integridad.csv` | 44 chequeos de integridad (todos ok). |
| `resumen_fase.csv` | Tabla tidy de fase: final/ventana, N, media, DE, IC95, mediana, min/max, fracciones bajo/medio/techo. |
| `estados_finales.csv` | Subconjunto de estados finales. |
| `colapso_resumen.csv` | Fracción, tiempos, KM y censura por celda/horizonte. |
| `colapso_por_run.csv` | Tiempo de colapso o censura por run. |
| `bimodalidad.csv` | Dip, Holm, GMM 1/2, BIC, medias/pesos, separación, banderas e interpretación por celda. |
| `contrastes.csv` | Welch, Mann–Whitney, Cohen d, Cliff δ, Levene y BH por celda strategic vs random. |
| `anova.csv` | ANOVA rate × PF por horizonte. |
| `anova_diagnosticos.csv` | Shapiro, skew, curtosis, Levene, razón de DE, MSE. |
| `anova_robustez.csv` | Kruskal–Wallis (rate) y Mann–Whitney (PF). |
| `correlaciones.csv` | Pearson/Spearman global, parcial rate, por PF, por tasa y por celda. |
| `comparacion_50_100.csv` | Comparación independiente 50k vs 100k por celda. |
| `pares_50k_100k.csv` | PIR a 50k y 100k de las mismas corridas de 100k, con estado y Δ. |
| `transiciones_50_100.csv` | Conteos de transición bajo/medio/techo dentro de 100k. |
| `movimiento_50_100.csv` | \|Δ\| 0–50k vs 50–100k, fracción >0.05, DE intra 80–100k. |
| `hallazgos_clave.json` | Resumen legible por máquina de los hallazgos principales. |
| `fig1_curva_fase.png` | Curva de fase 50k (PF1/PF5; 3 estrategias). |
| `fig2_ventana_vs_final.png` | Ventana 30k–50k vs final; sesgo del snapshot. |
| `fig3_trayectorias.png` | Trayectorias strategic 50k por tasa; mediana, IQR y 6 runs/celda (canónica). |
| `fig3_trayectorias_100k.png` | Trayectorias strategic 100k (cinco tasas); media e IQR; versión del deck. |
| `fig4_distribuciones_anova.png` | Distribución por run + QQ/residuos del ANOVA. |
| `fig5_colapso.png` | Fracción de colapso, KM y tiempos (canónica; incluye línea horizontal 0.5). |
| `fig5_colapso_035.png` | Sensibilidad del colapso a umbral 0.35; KM/tiempos de PF1 0.015. |
| `fig6_gmm_criticas.png` | ECDF + GMM en 8 celdas críticas. |
| `fig_pf5_0020_50k_runs.png` | Las 30 corridas de PF5 0.020 a 50k; mediana, media, IQR y estado final. |
| `fig7_50k_vs_100k.png` | Trayectoria pareada, Δ, techo y movimiento. |
| `fig8_correlaciones.png` | Scatters, heatmap global/parcial/PF y correlación intra-tasa. |

### 14.1 Figuras canónicas y figuras del deck

Las figuras del deck son variantes de las canónicas; no cambian los datos, solo el encuadre o el estadístico graficado. Viven en el repo `diapo_creator`, bajo `avance_tesis_definitivo/assets/`.

| Tema | Canónica (este informe) | Deck | Cambio |
|---|---|---|---|
| Curva de fase | `fig1_curva_fase.png` | `fig1_curva_fase_v2.png` | Líneas continuas para todas las estrategias; sin umbrales 0.15/0.90. |
| Trayectorias 50k | `fig3_trayectorias.png` | `fig3_trayectorias_v2.png` | Media + IQR; sin corridas individuales; líneas continuas. |
| Trayectorias 100k | — | `fig3_trayectorias_100k.png` | Nueva: cinco tasas conflictivas, media + IQR. |
| Colapso | `fig5_colapso.png` | `fig5_colapso.png` | Sin la línea horizontal 0.5; el resto igual. |
| Colapso 0.35 | — | `fig5_colapso_035.png` | Nueva sensibilidad: mismo detector con umbral 0.35; paneles (b)/(c) para PF1 0.015. |
| Horizonte | `fig7_50k_vs_100k.png` | `fig7_50k_vs_100k.png` | Solo panel (b): cambio PIR(100k) − PIR(50k); se eliminan (a), (c) y (d). |
| Correlaciones | `fig8_correlaciones.png` | `fig8_key.png` | Recorte de (e)/(f) con eje X completo: columnas del heatmap y tasas 0.005–0.040. |
| PF5 0.020 | — | `fig_pf5_0020_50k_runs.png` | Nueva: 30 corridas, media/mediana/IQR y estado final. |

**Criterio de las figuras del deck:** no se dibujan umbrales ni líneas de referencia que no estén explicados; no se muestran corridas individuales salvo la lámina de PF5 0.020; cuando una figura tiene varios paneles redundantes, se conserva solo el que sostiene la tarjeta. La figura de colapso 0.35 se usa para mostrar que el primer cruce no distingue una trampa de un dip; no reemplaza al colapso 0.15.

**Reproducir:**

```bash
cd /home/mts/Proyectos/Tesis/tesis
Resultados_experimentos/venv/bin/python Resultados_experimentos/Exp_definitivo/analizar_definitivo.py
```

El script no escribe fuera de `Resultados_experimentos/Exp_definitivo/` y no toca `server_runs/data/`. Reproduce las figuras canónicas y el análisis primario con umbral 0,15. Las variantes de presentación (0,35; 30 corridas; trayectorias 100k; recortes) se generaron a partir de los mismos CSV y están documentadas en 14.1.
