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

- Citas en el .bib: **47**
- Con PDF local: **14**
- Verificadas: **0**
- En el .bib pero nunca citadas: **0**
- Citadas en el texto pero ausentes del .bib: **0**

## Tabla

| cita | anio | capitulos | pdf_local | estado | nota |
|---|---|---|---|---|---|
| allingham1972 | 1972 | EstadoArte, Problema | — | PENDIENTE | — |
| alm2012 | 2012 | EstadoArte, Introduccion | — | PENDIENTE | — |
| alm2017 | 2017 | EstadoArte, Introduccion, Problema | Papers/alm2017.pdf | PENDIENTE | auto: título literal |
| andrei2014 | 2014 | Conclusiones, EstadoArte, Introduccion, Problema | Papers/andrei2014.pdf | PENDIENTE | auto: DOI coincide |
| antunes2006 | 2006 | EstadoArte | — | PENDIENTE | — |
| bachas2025 | 2025 | Conclusiones, EstadoArte, Introduccion, Metodologia, Problema | — | PENDIENTE | — |
| beer2020 | 2020 | EstadoArte, Problema | Papers/beer2020.pdf | PENDIENTE | auto: DOI coincide |
| benjamini1995 | 1995 | Metodologia | — | PENDIENTE | — |
| bloomquist2011 | 2011 | EstadoArte | Papers/bloomquist2010.pdf | PENDIENTE | auto: DOI coincide |
| brown1974 | 1974 | Metodologia | — | PENDIENTE | — |
| canessa2025 | 2025 | EstadoArte, Hipotesis, Introduccion, Metodologia, Problema | Papers/(291225) Paper_Tax Compliance Agent-Based Models. Canessa, Peña Quezada.docx.pdf | PENDIENTE | auto: título literal |
| chica2021 | 2021 | EstadoArte | Papers/chica2021.pdf | PENDIENTE | auto: DOI coincide |
| cliff1993 | 1993 | Metodologia | — | PENDIENTE | — |
| cumming2014 | 2014 | Metodologia | — | PENDIENTE | — |
| debacker2018 | 2018 | EstadoArte, Problema | Papers/debacker2018.pdf | PENDIENTE | auto: título literal |
| dimauro2019 | 2019 | Conclusiones, EstadoArte, Introduccion | Papers/dimauro2019.pdf | PENDIENTE | auto: DOI coincide |
| edmonds2019 | 2019 | EstadoArte, Metodologia | — | PENDIENTE | — |
| epstein2006 | 2006 | Problema | — | PENDIENTE | — |
| garcia2019 | 2019 | EstadoArte, Problema | Papers/garciaalvarado2019.pdf | PENDIENTE | auto: DOI coincide |
| gelman2005 | 2005 | Metodologia | — | PENDIENTE | — |
| grimm2020 | 2020 | EstadoArte, Metodologia, ODD | — | PENDIENTE | — |
| hartigan1985 | 1985 | EstadoArte, Metodologia | — | PENDIENTE | — |
| hashimzade2015 | 2015 | EstadoArte | Papers/hashimzade2014.pdf | PENDIENTE | auto: DOI coincide |
| hashimzade2016 | 2016 | Conclusiones, EstadoArte, Introduccion, Problema | Papers/hashimzade2016.pdf | PENDIENTE | auto: DOI coincide |
| hashimzade2016risk | 2016 | EstadoArte | Papers/hashimzade2016_2.pdf | PENDIENTE | auto: DOI coincide |
| hokamp2010 | 2010 | EstadoArte, Introduccion, Problema | Papers/hokamp2010.pdf | PENDIENTE | auto: DOI coincide |
| hokamp2014 | 2014 | Conclusiones, EstadoArte | Papers/hokamp2014.pdf | PENDIENTE | auto: DOI coincide |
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
| noguera2014 | 2014 | EstadoArte, Introduccion, Problema | — | PENDIENTE | — |
| pomeranz2015 | 2015 | Conclusiones, EstadoArte, Metodologia, Problema | — | PENDIENTE | — |
| railsback2019 | 2019 | Problema | — | PENDIENTE | — |
| scheffer2009 | 2009 | EstadoArte | — | PENDIENTE | — |
| schwarz1978 | 1978 | EstadoArte, Metodologia | — | PENDIENTE | — |
| shapiro1965 | 1965 | Metodologia | — | PENDIENTE | — |
| sii2026pgct | 2026 | Conclusiones, EstadoArte, Introduccion, Metodologia, Problema | — | PENDIENTE | — |
| slemrod2019 | 2019 | EstadoArte, Introduccion | — | PENDIENTE | — |
| windrum2007 | 2007 | EstadoArte, Metodologia | — | PENDIENTE | — |
| yitzhaki1974 | 1974 | EstadoArte, Problema | — | PENDIENTE | — |
