# Pendientes de la tesis — estado al 4 de diciembre de 2026

Este documento resume lo que falta para cerrar la tesis, considerando que el escrito
fue generado con IA y **todavía no ha sido revisado línea por línea** por el autor.
No es una lista de “escribir de cero”: los experimentos están completos, el análisis
definitivo está hecho y la tesis v2 ya tiene 7 capítulos, apéndices, 46 referencias y
un PDF de 53 páginas.

**Estado actual**

- Experimento definitivo: 1.660 corridas (1.360 a 50k + 300 a 100k), servidor `DONE`.
- Análisis definitivo: `Resultados_experimentos/Exp_definitivo/ANALISIS_DEFINITIVO.md`
  y `analizar_definitivo.py`.
- Tesis v2: `Entregas taller/Escrito_final/EntregaFinal_v2/`.
- H3 ya fue cambiada de hipótesis secundaria a **observación exploratoria** en
  Hipótesis, Metodología, Resultados y Conclusiones.
- PDF v2 recompilado con `biber` (53 páginas) el 4 de diciembre de 2026.
- 46 claves de cita en el texto; 46 entradas en `citas.bib`; no hay claves huérfanas.

---

## 0. Lo que haría hoy mismo (2–3 horas)

- [ ] **Commitear la tesis v2.** El directorio `EntregaFinal_v2/` estaba untracked.
  Asegurarse de que el commit incluya `.tex`, `.bib`, figuras, clase y PDF.
- [ ] **Respaldar los datos crudos.** `server_runs/data/raw/` pesa ~16 GB y
  `server_runs/data/merged/` ~14 GB; no están en git. Copiar a disco externo/nube.
  El repo solo versiona `slim/` y los valores finales.
- [ ] **Instalar `biber` o compilar en Overleaf.** En esta máquina `biber` está en
  `~/.TinyTeX/bin/x86_64-linux/biber`, no en el `PATH` por defecto. Compilar con:
  `PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH" latexmk -pdf main.tex`.
- [ ] **Leer el PDF una vez sin editar**, con lápiz rojo: marcar cada frase que no se
  pueda defender o explicar sin leer. Ese es el mapa real de lo que falta.

---

## 1. Auditoría del texto generado con IA (la tarea más importante)

El riesgo principal no es que falte una sección: es que el texto sea **plausible pero
no propio**. Antes de entregar hay que poder defender cada afirmación, cada número y
cada cita.

- [ ] **Leer los 7 capítulos completos** y reescribir en la voz del autor. Si una
  frase no se puede explicar en la defensa, no debe quedar.
- [ ] **Verificar cada número** contra `Resultados_experimentos/Exp_definitivo/`:
  `resumen_fase.csv`, `contrastes.csv`, `anova.csv`, `anova_diagnosticos.csv`,
  `anova_robustez.csv`, `bimodalidad.csv`, `colapso_resumen.csv`,
  `comparacion_50_100.csv`, `transiciones_50_100.csv`.
- [ ] **Verificar cada cita** contra el PDF o DOI. Las claves existen, pero eso no
  garantiza que la afirmación atribuida sea correcta. Revisar con lupa:
  - `alm2017`: ¿realmente sostiene lo que se le atribuye sobre información de
    auditorías/sanciones de vecinos, o solo sobre cumplimiento de vecinos?
  - `andrei2014`: ¿habla de “efectos paradójicos” de auditar hubs?
  - `bachas2025`: magnitudes y alcance del experimento de Senegal.
  - `hashimzade2015`: elección ocupacional y auditoría fija por ocupación.
  - `debacker2018`, `beer2020`: persistencia/decaimiento del efecto de auditoría.
  - `sii2026pgct`, `ine2026ene`, `ley2024cumplimiento`: URLs, fechas y cifras.
- [ ] **Verificar el modelo contra el código** `ABM_TESIS_FIXBOOKS.nlogo`. Hay al
  menos cuatro puntos que corregir o justificar:
  1. **PF no son “períodos” calendario.** El código agrega `fraud-detect-hist`
     cuando hay auditoría/detección, no cada tick. PF=5 son **cinco señales de
     auditoría recordadas**; a tasa 0,02 pueden durar ~250 ticks. La tesis dice
     “períodos” en varios lugares. Corregir en Problema, Estado del Arte, Hipótesis,
     Metodología y Conclusiones.
  2. **La ecuación de influencia dice `/8`**, pero el código divide por
     `nr-neighbs` (número de vecinos). En el interior de la grilla coincide; en los
     bordes no. Decir “número de vecinos” o “8 en el interior”.
  3. **El historial `fraud-detect-hist` es del contribuyente auditado**, no de las
     detecciones que él observa; los vecinos lo leen. La tesis dice “detecciones
     observadas en su vecindad”; aclarar que cada uno mantiene sus propias
     detecciones y los vecinos las observan con probabilidad 0,7.
  4. **Falta la parametrización del ingreso.** El código usa `log-normal-x 16 7`
     (media 16, mediana 7). La tesis solo dice “parametrizada como en el modelo
     base”; agregar los parámetros.
- [ ] **Revisar “aprenden por refuerzo”.** El modelo no es Q-learning ni
  reinforcement learning estándar: es una regla multiplicativa más influencia
  social. Si el paper base usa “refuerzo”, mantenerlo con una nota; si no, usar
  “aprendizaje adaptativo” o “actualización conductual”.
- [ ] **Pasar un chequeo de plagio/similitud** (Turnitin/iThenticate) y revisar la
  política de uso de IA de la UAI. Si el texto fue 100% IA, no entregarlo sin
  reescribir; declarar el uso si corresponde. Una cita inventada o mal atribuida es
  más grave que un detector de IA.

---

## 2. Correcciones concretas ya detectadas

- [ ] **H3 en Introducción y Resumen.** La tesis ya trata H3 como exploratoria en
  Hipótesis/Resultados/Conclusiones, pero la Introducción dice “el trabajo muestra
  que la biestabilidad… no es un par de equilibrios estables” y el Resumen dice “El
  sistema no muestra una biestabilidad estable”. Suavizar a “no encontramos
  evidencia de…” y mencionar que es una observación exploratoria.
- [ ] **“Random es determinista en todas las celdas”.** Tiene DE ≤ 0,015; no es
  determinista. Decir “varianza muy baja” o “casi determinista en el rango
  estudiado”.
- [ ] **“Solo PF1 0,005 colapsa”.** Con 0/30 en las demás celdas, el límite superior
  del 95% es ~11,6%. Decir “no se observó colapso; el límite superior es ~12%”, no
  “ninguna otra colapsa” como si fuera imposible.
- [ ] **“El ANOVA explica el 81,4% de la varianza”.** Es una descomposición
  dependiente de la grilla; decir “en esta grilla, el 81,4% de la varianza de las
  corridas se asocia a la tasa”. No es una proporción causal poblacional.
- [ ] **“El aporte principal es empírico y conceptual”.** Es un experimento
  computacional; “empírico” puede confundir. Usar “computacional y conceptual” o
  “experimental y conceptual”.
- [ ] **Afirmaciones de novedad.** “Esta tesis llena ese espacio”, “el punto ciego de
  la literatura”, “no ha mapeado de forma conjunta” son fuertes. Verificar que sean
  defendibles y suavizar a “contribuye a…”, “no encontramos estudios que…”.
- [ ] **Cifras SII/INE/Ley.** Verificar 5.891 auditorías, 14.491 revisiones,
  6.048.466 contribuyentes, 0,097%/0,34%, 67% de horas, 2,8% de contribuyentes, 81%
  de recaudación; 26,5% de informalidad y 2,4 millones; Ley 21.713 (fecha, 3
  años/6 años, denunciante, grupos). Agregar página/sección de la fuente cuando sea
  posible.
- [ ] **Captions de figuras.** `fig_supuestos` tiene paneles rotulados (c)/(d) pero
  la caption dice (a)/(b). `fig_correlaciones` tiene paneles (e)/(f) pero la caption
  dice (a)/(b). Corregir la caption o reetiquetar la imagen.
- [ ] **Apéndice “tablas completas”.** El apéndice solo tiene PIR y bimodalidad. Si
  la frase “tablas completas” se queda, agregar la tabla completa de contrastes (16
  celdas), diagnósticos/robustez ANOVA, colapso, transiciones y correlaciones; si no,
  cambiar la frase.
- [ ] **Portada y metadatos.** Confirmar los cuatro “profesores guía”, el nombre
  exacto del grado, la facultad, la fecha y el logo. `\examiner{}` está vacío;
  completar si el formato lo pide.
- [ ] **Consistencia de formato.** Decimales con coma, miles con punto, “N=30” vs
  “N = 30”, “PF1” vs “PF 1”, “50k” vs “50.000”. Unificar.

---

## 3. Añadidos que elevarían la tesis (no bloqueantes, pero muy útiles)

- [ ] **Sección de precisión/potencia.** No un power post-hoc, sino MDE y precisión:
  - H1: MDE 0,008–0,104 vs diferencias observadas 0,44–0,78; N=30 es suficiente.
  - ANOVA: MDE η² parcial ≈0,03; los efectos observados son 0,59–0,97.
  - H3: N=30 es insuficiente para mezclas sutiles; el dip tiene poca potencia. Esto
    justifica que sea exploratoria.
  - IC exactos de Clopper–Pearson para fracciones: 0/30 → 0–11,6%; 1/30 →
    0,1–17,2%; 24/30 → 61,4–92,3%.
- [ ] **Apéndice ODD.** La Metodología dice que el modelo se documenta con ODD, pero
  el apéndice no lo incluye. Agregar una versión condensada (purpose, entities,
  process, scheduling, design concepts, details) o un enlace claro al documento en
  `Docu/`.
- [ ] **Apéndice de reproducibilidad.** URL del repo, commit/tag, instrucciones para
  correr `analizar_definitivo.py`, diccionario de datos, versión de NetLogo/Python, y
  licencia/DOI. Hoy la Metodología dice “disponible en el repositorio”, pero no da el
  enlace.
- [ ] **Tabla de validación del modelo.** Semillas 42/7/100, 1.000 ticks, md5,
  comparación `CHANGES` vs `Original`; y la advertencia de que `FIXBOOKS` no es bit
  a bit equivalente. La Metodología lo afirma; falta la evidencia.
- [ ] **Script de figuras de la tesis.** Las figuras de la v2 no parecen generadas
  por `analizar_definitivo.py` (los paneles (c)/(d)/(e)/(f) sugieren recortes de otra
  figura). Documentar el script/notebook que produce exactamente las figuras de la
  tesis.
- [ ] **Robustez adicional (opcional):** efecto de lote, umbral alternativo
  0,95/0,30, submuestreo N=10/15/20/25, y comparación ventana vs final. Ya hay parte
  en el informe; llevarla al apéndice.
- [ ] **Ampliar el Estado del Arte.** Tiene ~2.000 palabras y 46 referencias; para un
  magíster puede ser corto. No agregar citas porque sí: agregar **síntesis crítica**
  y una tabla de “estudio–método–hallazgo–límite–cómo lo uso”. La pauta del curso
  sugiere ~30 referencias para 10 páginas; la tesis es más larga, pero el capítulo de
  estado del arte es el más delgado.
- [ ] **Figura conceptual propia.** La pauta del Escrito Final pide 1 figura de
  elaboración propia. Ya existe el esquema TikZ del modelo en Metodología; si el
  comité espera una figura en Intro/Estado del Arte, agregar un marco conceptual
  (cobertura × focalización × memoria → regímenes).

---

## 4. Formato, entrega y defensa

- [ ] **Revisar la pauta del programa**, no solo la del curso. La guía en
  `Entregas taller` es de MCI513, plazo julio 2026, ~10 páginas y 30 referencias. La
  v2 es una tesis completa de 53 páginas. Si esa entrega del curso sigue pendiente,
  hace falta una **versión corta aparte**; si ya pasó, usar la guía solo como
  checklist.
- [ ] **Compilar con `biber`** y revisar: TOC, listas de figuras/tablas,
  bibliografía, referencias cruzadas, overfull boxes (el log tiene varios), y que el
  PDF final incluya los cambios de H3.
- [ ] **Revisar el abstract en inglés**; suena a traducción directa. Que alguien lo
  edite o reescribirlo.
- [ ] **Preparar la defensa.** Usar `Notas/07_guia_literatura_y_defensa.md`: 10
  preguntas probables, la matriz “afirmación–evidencia–límite” y el relato de 5
  minutos. Hacer un mock defense con alguien que ataque el modelo.
- [ ] **Preparar slides.** No hay presentación final en el repo, solo la guía. Si la
  defensa es de 5 minutos, 6 láminas; si es de tesis completa, 15–20 con la historia:
  puzzle → pregunta → modelo → resultados → evidencia → límites → política.
- [ ] **Archivar el repo.** Merge de `personal_pc_def_exp_results` a `main`, tag
  `v1.0-thesis`, push, y idealmente Zenodo/DOI para que la tesis pueda citar código y
  datos.

---

## 5. Lo que NO haría ahora

- **No agregar corridas a 100k** para “salvar” H3. Es un problema de planteamiento
  (mezcla transitoria vs biestabilidad), no solo de N. H3 puede quedar como
  observación exploratoria y línea futura.
- **No meter un ANOVA de tres vías ómnibus** con las 1.660 corridas. El diseño es
  incompleto/desbalanceado y los supuestos fallan. El ANOVA descriptivo del bloque
  estratégica 50k está bien donde está.
- **No reescribir todo desde cero.** La estructura y los resultados están; el
  trabajo es auditar, corregir y apropiarse del texto.

---

## 6. Orden sugerido

1. **Hoy:** commit, backup, compilar, leer el PDF una vez.
2. **Después:** corregir la descripción del modelo (PF, influencia, ingreso,
   “refuerzo”) y alinear H3 en Intro/Resumen.
3. **Luego:** verificar citas/cifras y captions de figuras.
4. **Después:** agregar precisión/IC, ODD, reproducibilidad y tablas completas.
5. **Al final:** formato, defensa y archivo.

---

## 7. Archivos clave

| Archivo | Para qué |
|---|---|
| `Entregas taller/Escrito_final/EntregaFinal_v2/Chapters/` | Capítulos de la tesis |
| `Entregas taller/Escrito_final/EntregaFinal_v2/Appendices/AppendixTemplate.tex` | Apéndices |
| `Entregas taller/Escrito_final/EntregaFinal_v2/main.tex` | Portada, resumen, metadatos |
| `Entregas taller/Escrito_final/EntregaFinal_v2/citas.bib` | Bibliografía |
| `Resultados_experimentos/Exp_definitivo/ANALISIS_DEFINITIVO.md` | Informe de análisis |
| `Resultados_experimentos/Exp_definitivo/analizar_definitivo.py` | Script reproducible |
| `server_runs/STATUS.md` | Estado de las corridas |
| `server_runs/data/slim/` | Datos versionados cada 100 ticks |
| `ABM_TESIS_FIXBOOKS.nlogo` | Modelo canónico |
| `Notas/07_guia_literatura_y_defensa.md` | Preguntas y guion de defensa |
| `Docu/Especificación ABM_ Tax-Evation_1_2_con_memoria_institucional.md` | Especificación del modelo |

---

*Recordatorio: la tesis ya tiene lo más difícil —el experimento, el análisis y una
historia sustantiva fuerte (H1)—. Lo que falta es que el texto sea propio, exacto y
defendible.*
