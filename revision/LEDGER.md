# LEDGER — verificación de citas

Generado por `revision/build_ledger.py`. **Las columnas `pdf_local`, `estado` y `nota` se preservan al regenerar**: este archivo es donde vive el trabajo de verificación, no un artefacto desechable.

## Estados

- `PENDIENTE` — sin revisar.
- `VERIFICADA` — se leyó la fuente y sostiene exactamente lo que el texto le atribuye.
- `PARCIAL` — la fuente existe y trata el tema, pero no dice literalmente lo atribuido (matizar el texto).
- `NO_ENCONTRADA` — no hay PDF local ni se pudo obtener. El texto debe quedar marcado como no verificado.
- `CITA_DUDOSA` — la fuente contradice o no respalda la afirmación. Requiere corrección del texto.

## Convención de `nota`

Citar **página o sección exacta** donde está la afirmación (`p. 12`, `§3.2`, `Tabla 4`). Sin página, la verificación no cuenta como `VERIFICADA`.

## Resumen

- Citas en el .bib: **50**
- Con PDF local: **17**
- Verificadas: **10**
- En el .bib pero nunca citadas: **0**
- Citadas en el texto pero ausentes del .bib: **0**

## Tabla

| cita | anio | capitulos | pdf_local | estado | nota |
|---|---|---|---|---|---|
| allingham1972 | 1972 | EstadoArte, Introduccion, Problema | — | VERIFICADA | Introducción, l. 33 de la versión recibida: [copia de la edición publicada, UC Berkeley](https://eml.berkeley.edu/~saez/course/Allingham%26SandmoJPubE%281972%29.pdf), pp. 324–325, §2, ec. (1). Un contribuyente elige cuánto declarar maximizando la utilidad esperada, ponderada por la probabilidad de cada resultado. |
| alm2012 | 2012 | EstadoArte, Introduccion | Papers/alm2012.pdf | VERIFICADA | Revisión previa, Introducción l. 4 original: el [documento de trabajo de Tulane 1213](https://repec.tulane.edu/RePEc/pdf/tul1213.pdf), §3.1.2, pp. 12–14 impresas, respalda el papel de las probabilidades subjetivas y las normas sociales. La atribución conjunta mezclaba ese argumento con la información de que dispone la administración; se desagregó. Se cotejó la identidad de la obra en el DOI de Springer; no se comprobó la paginación editorial del pasaje. En la versión recibida (l. 4) se verificó la atribución ya acotada: probabilidades subjetivas en p. 12 y normas sociales en pp. 13–14; el localizador identifica el documento de trabajo. |
| alm2017 | 2017 | EstadoArte, Introduccion, Problema | Papers/alm2017.pdf | PARCIAL | auto: título literal. Revisión previa, Introducción l. 10 original: pp. 588 y 590 (tratamientos), pp. 609–610 (persistencia del comportamiento y §V): en laboratorio, la información facilitada sobre los pares afecta la presentación de declaraciones y el ingreso declarado; la dirección depende de cómo se informa. La persistencia de la conducta no equivale a probar un efecto de la duración de la señal ni observación espontánea. Se acotó al resultado experimental. Versión recibida, l. 64: «cómo se presenta» resulta impreciso; pp. 588, 590 y 610 respaldan una diferencia según qué se informa (presentación de declaraciones o auditorías y sanciones de otros), sin aislar un efecto del formato de presentación. |
| andrei2014 | 2014 | Conclusiones, EstadoArte, Introduccion, Problema | Papers/andrei2014.pdf | VERIFICADA | auto: DOI coincide. Revisión previa, Introducción l. 10 original: pp. 125–126, §3.3, modelan agentes imitadores que observan las decisiones de sus vecinos, además de reglas de aprehensión. El artículo no es evidencia de conversaciones reales ni contrasta la persistencia de la información; se identifica como simulación y se describe su mecanismo de imitación. Versión recibida, l. 64: pp. 125–126 respaldan la atribución ya acotada a la imitación simulada. |
| antunes2006 | 2006 | EstadoArte | — | PENDIENTE | — |
| bachas2025 | 2025 | Conclusiones, EstadoArte, Introduccion, Metodologia, Problema | — | PARCIAL | Revisión previa, Introducción l. 8 original: [CEPR DP20608](https://www.annebrockmeyer.com/uploads/1/2/1/4/121485108/senegal_cepr_dp.pdf), pp. 2–3, 16–17 (§§4.1–4.2) y 30 (§8). En Senegal, las auditorías completas elegidas por el algoritmo se ejecutaron menos y, cuando detectaron evasión, arrojaron montos menores; entre las ejecutadas no hubo una diferencia clara en la probabilidad de detección. Experiencia, complejidad y datos limitados son explicaciones compatibles, no efectos identificados por separado. Se explicitó la métrica. Versión recibida, l. 62: pp. 16–17, tabla 4, cols. 1, 4 y 7: los montos incluyen multas y el análisis de esos montos está condicionado a ejecución y detección positiva; §4.2 advierte selección no aleatoria. |
| beer2020 | 2020 | EstadoArte, Problema | Papers/beer2020.pdf | PENDIENTE | auto: DOI coincide |
| benjamini1995 | 1995 | Metodologia | — | PENDIENTE | — |
| bloomquist2011 | 2011 | EstadoArte | Papers/bloomquist2010.pdf | PENDIENTE | auto: DOI coincide |
| brown1974 | 1974 | Metodologia | — | PENDIENTE | — |
| canessa2025 | 2025 | EstadoArte, Hipotesis, Introduccion, Metodologia, Problema | Papers/(291225) Paper_Tax Compliance Agent-Based Models. Canessa, Peña Quezada.docx.pdf | PARCIAL | auto: título literal. Revisión previa, Introducción ll. 10 y 12 originales: manuscrito, §4, pp. 7–8: cruza tres estrategias y dos niveles de PF con tasa nominal fija de 0,20. Es el diseño del modelo que se extiende; se acotó a este antecedente la afirmación sobre cobertura fija. Versión recibida, l. 68: §5.2, pp. 11–12 y fig. X2, confirma 0,9865 frente a 0,8908 con PF1 y 0,9962 frente a 0,9928 con PF5 (diferencia 0,0034; p = 0,063 en su prueba t). Faltaba indicar que son promedios simulados de la ventana 25.000–30.000 (§4, p. 8); la explicación por mayor exposición vecinal a detecciones corresponde al mecanismo interpretado por los autores (§5.1, pp. 9–10). |
| chica2021 | 2021 | EstadoArte | Papers/chica2021.pdf | PENDIENTE | auto: DOI coincide |
| cliff1993 | 1993 | Metodologia | — | PENDIENTE | — |
| cumming2014 | 2014 | Metodologia | — | PENDIENTE | — |
| debacker2018 | 2018 | EstadoArte, Problema | Papers/debacker2018.pdf | PENDIENTE | auto: título literal |
| dimauro2019 | 2019 | Conclusiones, EstadoArte, Introduccion | Papers/dimauro2019.pdf | VERIFICADA | auto: DOI coincide. Revisión previa, Introducción l. 10 original (CITA_DUDOSA): §3, pp. 8–10 del artículo 103, figs. 10e–f y 11e–f, varía explícitamente la probabilidad de auditoría con distintas composiciones iniciales; el mecanismo social es de imitación, no una ventana de resultados de auditoría. Se corrige la generalización sobre cobertura fija o sin variación sistemática. Versión recibida, l. 66: se verificó el enunciado corregido en §3, pp. 8–9, figs. 10e–f y 11e–f. |
| edmonds2019 | 2019 | EstadoArte, Metodologia | — | PENDIENTE | — |
| epstein2006 | 2006 | Introduccion, Problema | Papers/Generative Social Science_ Studies in Agent-Based Computational Modeling.pdf | VERIFICADA | Introducción, l. 58 de la versión recibida: cap. 1, pp. 7–9 impresas (PDF 30–32), «The Generativist’s Experiment» y «Explanation and Generative Sufficiency». Generar un patrón a partir de reglas da una explicación candidata; para sostenerla empíricamente se requieren comprobaciones adicionales. La aplicación del esquema al modelo tributario es elaboración propia. |
| garcia2019 | 2019 | EstadoArte, Problema | Papers/garciaalvarado2019.pdf | PENDIENTE | auto: DOI coincide |
| gelman2005 | 2005 | Metodologia | — | PENDIENTE | — |
| greenlaw2022 | 2022 | Introduccion | — | PARCIAL | Introducción, l. 4 de la versión recibida: [PDF de OpenStax, 3.ª ed.](https://assets.openstax.org/oscms-prodcms/media/documents/principles-economics-3e_-_WEB.pdf), §30.1, p. 724, y §30.2, pp. 727–729: el caso de EE. UU. ilustra la relación entre los impuestos y el financiamiento de servicios, con ejemplos de gravámenes sobre ingresos, compras y propiedad. Los §§1.3–1.4 tratan modelos y sistemas económicos y no localizan esa atribución; se sustituyeron por las páginas pertinentes. |
| grimm2020 | 2020 | EstadoArte, Metodologia, ODD | — | PENDIENTE | — |
| hartigan1985 | 1985 | EstadoArte, Metodologia | — | PENDIENTE | — |
| hashimzade2015 | 2015 | EstadoArte | Papers/hashimzade2014.pdf | PENDIENTE | auto: DOI coincide |
| hashimzade2016 | 2016 | Conclusiones, EstadoArte, Introduccion, Problema | Papers/hashimzade2016.pdf | VERIFICADA | auto: DOI coincide. Revisión previa, Introducción l. 8 original: versión en prensa, pp. 1–2 (§1) y 14 (§6). Las reglas predictivas elevan la recaudación frente a la auditoría aleatoria en el modelo, que incluye creencias subjetivas formadas en interacción social. Esto no identifica por separado el efecto de cambiar la regla de actualización de creencias o la calidad del puntaje. Se delimitó el resultado a recaudación en esa simulación. Versión recibida, l. 62: la atribución acotada se verifica en p. 1 de la versión en prensa, resumen. |
| hashimzade2016risk | 2016 | EstadoArte | Papers/hashimzade2016_2.pdf | PENDIENTE | auto: DOI coincide |
| hashimzade2018auditorias | 2018 | Introduccion | Papers/Agent-based Modeling of Tax Evasion_ Theoretical Aspects and Computat.pdf | VERIFICADA | Introducción, l. 33 de la versión recibida: p. 92, §4.1; p. 93, §4.2.1.1 «Purpose» (PDF 117–118). El modelo del capítulo permite comparar alternativas de auditoría por recaudación y tasas de cumplimiento. |
| hokamp2010 | 2010 | EstadoArte, Introduccion, Problema | Papers/hokamp2010.pdf | VERIFICADA | auto: DOI coincide. Revisión previa, Introducción l. 10 original (CITA_DUDOSA): p. 544, tabla 1; p. 546, §3.2; p. 547, §4.1. La probabilidad de auditoría cambia siguiendo un calendario de políticas que modifica un parámetro por vez; los imitadores observan la declaración del período precedente, no una ventana de auditorías de los pares. Se corrigió la atribución sobre cobertura. Versión recibida, l. 66: pp. 544, 546–547 respaldan la atribución corregida de variación de la probabilidad en un modelo con influencia social. |
| hokamp2014 | 2014 | Conclusiones, EstadoArte | Papers/hokamp2014.pdf | PENDIENTE | auto: DOI coincide |
| hokamp2018introduccion | 2018 | Introduccion | Papers/Agent-based Modeling of Tax Evasion_ Theoretical Aspects and Computat.pdf | VERIFICADA | Introducción, ll. 4 y 33 de la versión recibida: p. 4, §1.2, definición de evasión y ejemplos; pp. 5–6 y 10–11, §§1.3–1.4, utilidad esperada en el modelo clásico y posibilidad de representar heterogeneidad e interacción en un ABM; p. 18, §1.6, revisa antecedentes de 2000, 2003 y 2004 (PDF 29, 30–31, 35–36 y 43). |
| holm1979 | 1979 | Metodologia | — | PENDIENTE | — |
| ine2026ene | 2026 | Problema | — | PENDIENTE | — |
| kaplan1958 | 1958 | Metodologia | — | PENDIENTE | — |
| kass1995 | 1995 | Metodologia | — | PENDIENTE | — |
| kleven2011 | 2011 | Conclusiones, EstadoArte, Problema | — | PENDIENTE | — |
| lee2015 | 2015 | EstadoArte, Metodologia | — | PENDIENTE | — |
| levene1960 | 1960 | Metodologia | — | PENDIENTE | — |
| ley2024cumplimiento | 2024 | Conclusiones, EstadoArte | — | PENDIENTE | — |
| mclachlan2000 | 2000 | EstadoArte, Metodologia | — | PENDIENTE | — |
| naritomi2019 | 2019 | EstadoArte, Metodologia | — | PENDIENTE | — |
| noguera2014 | 2014 | EstadoArte, Introduccion, Problema | — | VERIFICADA | Revisión previa, Introducción l. 10 original (CITA_DUDOSA): el manuscrito reproducido en la [tesis doctoral de Llàcer](https://www.tdx.cat/bitstream/handle/10803/276162/ale1de1.pdf), sección «A simple virtual experiment with SIMULFIS», pp. 103 y 105 impresas de la tesis (PDF 105 y 107, tabla 2), cruza sistemáticamente tasas de auditoría y multas y varía la intensidad de influencia social. Se corrigió la atribución de cobertura fija o no sistemática. Identidad cotejada por DOI; localizadores de la versión consultada. Versión recibida, l. 66: el enunciado corregido coincide con el diseño en p. 103 y la tabla 2 en p. 105. Se localizó la ficha en Cairn; no se obtuvo allí un PDF legible. |
| pomeranz2015 | 2015 | Conclusiones, EstadoArte, Metodologia, Problema | — | PENDIENTE | — |
| railsback2019 | 2019 | Problema | — | PENDIENTE | — |
| scheffer2009 | 2009 | EstadoArte | — | PENDIENTE | — |
| schwarz1978 | 1978 | EstadoArte, Metodologia | — | PENDIENTE | — |
| shapiro1965 | 1965 | Metodologia | — | PENDIENTE | — |
| sii2026pgct | 2026 | Conclusiones, EstadoArte, Introduccion, Metodologia, Problema | Recursos/SII_PGCT_2026.pdf | PARCIAL | Revisión previa, Introducción l. 6 original (dos citas): p. 21, «Principales Resultados Estrategia de Control y Fiscalización 2025», tabla y párrafo inferior. Confirma ambos recuentos y su denominador, así como 67 %, 2,8 % y 81 % (recaudación a noviembre de 2025). Los cocientes son acciones por contribuyente y, por tanto, una cota superior de la fracción de contribuyentes distintos auditados, no una tasa exacta. Se corrigieron el período, la unidad y el calificativo. Versión recibida, l. 31 (dos citas): los totales y los porcentajes del párrafo inferior se verificaron; «fiscalización de alcance acotado» se limitó a las dos categorías de acción contadas. La tabla superior informa otras acciones de control. |
| slemrod2019 | 2019 | EstadoArte, Introduccion | Papers/Slemrod2019.pdf | PARCIAL | Revisión previa, Introducción l. 4 original: resumen editorial de la [AEA](https://www.aeaweb.org/articles?id=10.1257%2Fjel.20181437) (artículo desde p. 904): revisa auditorías, reporte de información y reglas de remisión. En el [documento de trabajo NBER 24799](https://www.nber.org/system/files/working_papers/w24799/w24799.pdf), §1.1, pp. 4–6, explica el costo fiscal de la evasión y plantea el problema de asignación de auditorías. Se acotó la atribución al alcance del resumen editorial; no se usó la paginación NBER como paginación de revista. Versión recibida, l. 4: el PDF local es el NBER 24799, p. 4 (reporte de terceros), p. 11, §1.3 (cotejo de ingresos informados por el empleador y el trabajador). Describe el cruce a nivel de la administración; no exige que ocurra dentro de una auditoría. El costo fiscal se localizó en pp. 4–5 de ese mismo documento. |
| windrum2007 | 2007 | EstadoArte, Metodologia | — | PENDIENTE | — |
| yitzhaki1974 | 1974 | EstadoArte, Problema | — | PENDIENTE | — |
