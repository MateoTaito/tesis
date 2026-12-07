# RÚBRICA DE REVISIÓN — Escrito final V2

Define qué significa **"review positiva"**. Una sección pasa solo si los ocho
criterios quedan en `PASA`, con evidencia citada (frase del texto + línea o
página de la fuente). Sin evidencia, el criterio no puede marcarse `PASA`.

Este archivo se escribe **antes** de mirar resultados y no se ajusta a mitad de
camino para que la sección "pase". Si un criterio resulta mal planteado, se
anota el cambio en `## Enmiendas` al final, con fecha.

## Reglas de la revisión

1. **No inventar fuentes ni páginas.** Si no se pudo leer la fuente: `NO_ENCONTRADA`
   y se declara en el informe. Una cita sin verificar se reporta, no se "arregla"
   cambiando el texto para que suene plausible.
2. **Cambios quirúrgicos.** Se preserva la voz y el registro del autor. No se
   reescriben secciones completas por preferencia estilística. Cada edición debe
   poder justificarse con un criterio de esta rúbrica.
3. **Máximo 2 pasadas por sección.** Pasada 1: diagnóstico completo + arreglos.
   Pasada 2: solo los ítems que quedaron en `FALLA`. Si tras la pasada 2 sigue
   fallando, se marca `BLOQUEADA` y se escala; no se itera indefinidamente.
4. **Una sección a la vez.** No se tocan archivos de otras secciones.
5. **El ledger manda.** Toda cita usada en la sección debe tener estado distinto
   de `PENDIENTE` en `revision/LEDGER.md` antes de declarar la sección como
   `PASA`.
6. **Se reporta lo incómodo.** Resultados nulos, afirmaciones que la fuente
   contradice y frases que el autor debería decidir se listan como
   `PARA DECISIÓN DEL AUTOR`, no se resuelven por cuenta propia.

## Criterios

### C1 — Redacción y ortografía
- **Exigencia:** sin faltas, sin errores de concordancia, sin anglicismos
  innecesarios, sin comillas o guiones inconsistentes. Español académico de
  Chile; cifras y unidades con formato uniforme.
- **Evidencia:** lista de las correcciones aplicadas (original → corregido).
- **Falla si:** queda cualquier error detectable en una lectura completa.

### C2 — Flujo y composición de párrafos
- **Exigencia:** cada párrafo sostiene **una** idea, abierta por una oración
  temática y cerrada con una transición o consecuencia. Sin párrafos de una
  sola oración salvo énfasis deliberado. Sin párrafos de más de ~10 líneas sin
  división lógica.
- **Evidencia:** para cada párrafo problemático, qué idea contiene y cómo se
  recompuso.
- **Falla si:** hay dos ideas mezcladas, o una idea partida en dos párrafos sin
  necesidad, o el orden interno no es el argumentativo.

### C3 — Coherencia y cohesión
- **Exigencia:** terminología estable en todo el capítulo y consistente con el
  resto de la tesis (p. ej. *focalización*, *cobertura*, *memoria social*,
  *libros vivos* siempre con el mismo sentido). Referentes explícitos: ningún
  "esto", "dicho efecto" o "aquello" sin antecedente claro e inmediato.
- **Evidencia:** tabla de términos con su definición y los lugares donde se usa
  con otro sentido.
- **Falla si:** un mismo concepto aparece con dos nombres, o un referente
  necesita releer el párrafo anterior.

### C4 — Aporte del párrafo (nada sobrante, nada faltante)
- **Exigencia:** cada párrafo aporta al argumento de la sección; nada es
  decorativo ni repetido. Y ningún paso del argumento queda sin escribir
  (saltos lógicos).
- **Evidencia:** por cada párrafo eliminado o recortado, qué información
  duplicaba; por cada párrafo agregado, qué hueco lógico cubre.
- **Falla si:** hay repetición de una idea ya dicha, o el lector debe inferir un
  paso que el texto no da.

### C5 — Veracidad y respaldo
- **Exigencia:** toda afirmación atribuida a una fuente dice lo que la fuente
  dice, con página. Toda cifra tiene origen declarado. Toda cita del .bib está
  usada y toda cita del texto existe en el .bib.
- **Evidencia:** fila del `LEDGER.md` por cita + página/sercción exacta. Las
  citas `PARCIAL` o `CITA_DUDOSA` deben aparecer listadas con la corrección
  propuesta.
- **Falla si:** queda alguna cita `PENDIENTE` en la sección, o alguna
  afirmación atribuida sin página verificable.

### C6 — Comprensión autónoma
- **Exigencia:** un lector del área (economía/complejidad) entiende la sección
  sin abrir el código, sin el capítulo siguiente y sin conocer la tesis previa.
  Todo concepto técnico se define la primera vez que aparece.
- **Evidencia:** lista de conceptos que se definieron o se remitieron a otra
  sección, y verificación de que la remisión existe.
- **Falla si:** hay un término técnico sin definición, o una referencia a "como
  se vio antes" que no apunta a un lugar concreto.

### C7 — Estructura y formato
- **Exigencia:** la organización interna es lógica y reconocible; el formato es
  consistente con `MastersDoctoralThesis.cls` y con el uso de la tesis de
  referencia (`Papers/TesisAlvaroParker.pdf`). Diferencias de formato se aceptan
  si son separaciones lógicas, no caprichos.
- **Evidencia:** comparación explícita con la tesis de referencia: qué hace
  igual, qué distinto y por qué se acepta.
- **Falla si:** hay secciones sin jerarquía, títulos que no describen su
  contenido, o formato inconsistente dentro del mismo capítulo.

### C8 — Consistencia numérica y con el modelo
- **Exigencia:** N, ticks, tasas, porcentajes y nombres de escenarios coinciden
  con `server_runs/`, `Resultados_experimentos/` y el diseño declarado en
  Metodología. Un mismo número no puede aparecer con dos valores.
- **Evidencia:** tabla `cifra | dónde aparece | fuente que la respalda`.
- **Falla si:** hay una cifra sin fuente, o dos cifras contradictorias para el
  mismo objeto.

## Enfoque por sección

| Sección | Foco principal | Criterios críticos |
|---|---|---|
| Introduccion | motivación → vacío → pregunta → aporte en ese orden; nada de resultados adelantados sin aviso | C2, C4, C6 |
| Problema | el problema es uno y está formulado como pregunta; la justificación no se confunde con la motivación | C1, C3, C4 |
| EstadoArte | cada bloque termina en "qué falta", y ese faltante es exactamente lo que la tesis hace | C5, C4, C3 |
| Hipotesis | hipótesis falsables, con dirección y con el mecanismo explícito; mapeo hipótesis → predicción observable | C6, C8, C2 |
| Metodologia | replicable: parámetros, N, semillas, métricas y reglas de decisión; sin ambigüedad de "se corrieron varios escenarios" | C8, C5, C6 |
| Resultados | cada figura/tabla se interpreta, no solo se describe; distingue resultado de especulación | C5, C8, C4 |
| Conclusiones | responde la pregunta inicial; no introduce resultados nuevos; limita explícitamente | C3, C4, C6 |
| ODD | completo según Grim et al. (2020); sin campos vacíos ni "N/A" injustificados | C6, C7, C5 |
| AppendixTemplate | útil o eliminable; si es plantilla vacía, se recomienda quitarla | C4, C7 |

## Formato del informe

Cada sección produce `revision/secciones/<Seccion>.md`:

```md
# <Seccion> — revisión

## Resultado
RESULTADO: PASA | NO PASA (Cx, Cy) | BLOQUEADA

## Diagnóstico
| criterio | estado | evidencia |
|---|---|---|
| C1 | PASA/FALLA | ... |

## Citas de la sección
| cita | estado ledger | página | qué dice la fuente |
|---|---|---|---|

## Cambios aplicados
| línea | antes | después | criterio |
|---|---|---|---|

## Para decisión del autor
- ...

## Pendiente de verificación externa
- ...
```

La sección solo se declara `PASA` si C1–C8 están en `PASA`, no quedan citas
`PENDIENTE` y no hay ítems en "Para decisión del autor" que afecten el
argumento (los estilísticos pueden quedar abiertos).

## Enmiendas

**2026-12-07 — Alcance de C3 entre capítulos.** El autor asume la alineación
terminológica de la «cobertura» del SII en `Problema`, `EstadoArte`,
`Metodologia`, `Conclusiones` e `Hipotesis`. Cada sección se evalúa por su
consistencia interna y por el uso explícito de la nomenclatura; si el revisor
detecta una discrepancia con otro capítulo, la registra en «Para decisión del
autor» y **no** la usa para bloquear la sección. Razón: las secciones se revisan
por separado y la armonización se hará en una pasada final a cargo del autor.
