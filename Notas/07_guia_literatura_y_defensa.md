# Guía de literatura y defensa — cobertura × focalización × memoria social

> Nota de trabajo (28 nov 2026). Resume la conversación sobre fundamentos, literatura y defensa.
> No es texto de tesis.

Voy a separar dos cosas: **(1)** por qué se siente “en el aire” y qué lo ancla, y **(2)** qué leer, en qué orden y para qué. Al final te dejo preguntas probables de defensa y un plan de 6 semanas.

---

## 1. No estás en el aire: estás cambiando de marco

Tu inseguridad no viene de que el trabajo sea débil. Viene de que el relato viejo (memoria institucional) ya no calza y el nuevo (cobertura × focalización × memoria social) todavía no está escrito. Eso se siente exactamente como estar en el aire.

La salida no es “encontrar la respuesta correcta”. En un ABM no existe un test único que clausure la discusión, como sí ocurre con una regresión bien identificada o un RCT. La corrección de un ABM es **multidimensional**:

1. **Supuestos explícitos y justificados** (no ad hoc).
2. **Código reproducible y verificado** (tu réplica bit-a-bit del modelo base).
3. **Calibración ex-ante a datos independientes** (SII/PGCT, tasas, sanciones, cobertura).
4. **Diseño experimental pre-registrado** (tasas, N, tests, reglas de decisión).
5. **Robustez** (semillas, N=30, ambas métricas, tests alternativos).
6. **Triangulación con evidencia externa** (Kleven, Pomeranz, Bachas, Alm et al.).
7. **Límites declarados** (qué no puede afirmar el modelo).

Tu tesis ya tiene casi todas esas piezas. Lo que falta es **escribir la cadena**, no inventar una pieza nueva.

La idea que te va a dar piso es esta: **un ABM no se valida preguntando “¿es verdadero?”, sino “¿es adecuado para este propósito, y qué evidencia sostiene esa adecuación?”** (Edmonds et al. 2019; Parker 2009). Tu propósito no es predecir la recaudación de Chile. Es mostrar bajo qué condiciones un mecanismo —cobertura escasa + targeting + memoria social— genera colapso, techo o biestabilidad. Eso es un resultado **condicional y generativo**, no una profecía. Y es perfectamente defendible si lo declaras así.

Frase para la defensa: *“El modelo no predice Chile; muestra qué condiciones producen qué régimen. La evidencia de campo dice si esas condiciones son plausibles.”*

### La matriz que te va a dar piso

| Afirmación | Evidencia que ya tienes | Límite que debes declarar |
|---|---|---|
| **1. El modelo reproduce el base** | Réplica bit-a-bit de `CHANGES` vs `Original` (seeds 42/7/100, 1000 ticks); diff de código; md5 | `FIXBOOKS` no es equivalente: los libros vivos cambian la dinámica. Es una decisión de modelación, no una validación empírica |
| **2. Existe una zona crítica de cobertura** | N=30, 50k ticks; colapso en 0.015; indeterminación/bimodalidad en 0.02; techo desde 0.025; GMM 0.45/0.90; Levene | El umbral exacto es del modelo, no de Chile; 1 tick ≠ 1 año; la cobertura 2% es estilización al alza |
| **3. El fenómeno es del targeting, no de PF5** | PF1 muestra el mismo patrón desplazado; `income-level` dominado; comparación de estrategias | `strategic` es un score estilizado/oráculo, no el algoritmo real del SII; la conclusión es sobre *targeting ingenuo bajo cobertura escasa* |
| **4. La memoria social modula el régimen** | PF1 converge a un atractor; PF5 bimodal/indeterminado en 0.02; distribuciones y GMM | PF es una memoria gruesa (1/5); no mide memoria real; la interacción es condicional al modelo |
| **5. Los libros vivos son load-bearing** | Suben niveles, colapsan varianzas, eliminan el escape PF1 y hacen PF5 bimodal genuino | Es una corrección de consistencia contable, no una validación; cambia el nivel y la interpretación |
| **6. Implicancia: piso de cobertura antes de sofisticar targeting** | Modelo + Hashimzade et al. 2016 + Bachas et al. 2025 + datos SII | No fija el número; no dice “auditen al azar”; sugiere piso/híbrido; requiere validación externa/piloto |

Esta matriz es, literalmente, tu “piso firme”. Si la tienes escrita y actualizada, cada cosa que digas en la defensa tendrá un respaldo y un límite.

---

## 2. Literatura: ruta por pregunta

### A. Núcleo de defensa (leer y saber explicar)

| Prioridad | Referencia | Qué te da |
|---|---|---|
| ★★★ | **Canessa, Peña & Quezada (2025)**, *Tax Compliance Agent-Based Models* (manuscrito, repo) | El modelo base: reglas, métricas, ANOVAs y límites. Es lo primero que debes dominar, incluyendo el código |
| ★★★ | **Epstein (2006)**, *Generative Social Science* | La base epistemológica del ABM: explicar es “generar” el patrón macro desde reglas micro. Te da el lenguaje para defender el modelo como explicación, no como predicción |
| ★★★ | **Railsback & Grimm (2019)**, *Agent-Based and Individual-Based Modeling* | El manual práctico: diseño, ODD, pattern-oriented modeling, calibración, sensibilidad, NetLogo. Úsalo como checklist del capítulo de metodología |
| ★★★ | **Grimm et al. (2020)**, “The ODD Protocol… Second Update”, *JASSS* 23(2):7 | El estándar para describir el modelo; añade “purpose and patterns”. Tu capítulo de metodología debería seguir esta estructura |
| ★★★ | **Windrum, Fagiolo & Moneta (2007)**, “Empirical Validation of Agent-Based Models”, *JASSS* 10(2):8 | La taxonomía clásica de validación (calibración indirecta, Werker-Brenner, history-friendly) y los problemas no resueltos. Te ayuda a elegir y defender tu estrategia |
| ★★★ | **Edmonds et al. (2019)**, “Different Modelling Purposes”, *JASSS* 22(3):6 | Distingue propósitos (predicción, explicación, ilustración, analogía, aprendizaje social) y muestra que el criterio de validez depende del propósito. Responde directamente a tu angustia |
| ★★★ | **Allingham & Sandmo (1972)**, “Income Tax Evasion: A Theoretical Analysis”, *JPubE* | El modelo canónico de elección evasiva bajo incertidumbre. Debes saber sus supuestos y por qué tu ABM se aparta de ellos |
| ★★★ | **Slemrod (2019)**, “Tax Compliance and Enforcement”, *JEL* 57(4):904–954 | La síntesis moderna del campo: teoría, evidencia, información de terceros, auditorías, políticas. Es el mejor mapa para el estado del arte |
| ★★★ | **Kleven et al. (2011)**, “Unwilling or Unable to Cheat?”, *Econometrica* 79(3):651–692 | Experimento de campo en Dinamarca: la evasión se concentra en ingreso auto-reportado; la información de terceros hace difícil evadir. Ancla empírica y límite de lo que modelas |
| ★★★ | **Hashimzade, Myles & Rablen (2016)**, “Predictive Analytics and the Targeting of Audits”, *JEBO* 124:130–145 | El ABM más cercano a tu nuevo foco: targeting predictivo vs aleatorio. Central para la discusión cobertura × focalización |
| ★★★ | **Bachas, Brockmeyer, Ferreira & Sarr (2025)**, “Algorithms and Bureaucrats: Evidence from Tax Audit Selection in Senegal” | Evidencia de campo de que un score de riesgo ingenuo puede rendir peor que inspectores expertos. Es el análogo real de tu resultado “targeting ingenuo falla a baja cobertura” |
| ★★☆ | **Alm (2012)**, “Measuring, Explaining, and Controlling Tax Evasion”, *ITAX* 19(1):54–77 | Síntesis de teoría, experimentos y estudios de campo. Buena para ordenar el estado del arte |
| ★★☆ | **Scheffer et al. (2009)**, “Early-Warning Signals for Critical Transitions”, *Nature* 461:53–59 | El vocabulario conceptual de estados alternativos, transiciones críticas y biestabilidad. Te ayuda a interpretar la zona 0.015–0.025 |

Si solo tienes tiempo para 10, prioriza las ★★★.

### B. Para escribir los capítulos (segunda capa)

**ABM y método**
- **Epstein & Axtell (1996)**, *Growing Artificial Societies*: el origen de la “generative social science”; útil para el marco introductorio.
- **Bonabeau (2002)**, “Agent-based modeling: Methods and techniques for simulating human systems”, *PNAS*: manifiesto corto y persuasivo de por qué ABM.
- **Gilbert & Troitzsch (2005)**, *Simulation for the Social Scientist*: panorama de simulación en ciencias sociales; bueno para posicionar el método.
- **Grimm et al. (2005)**, “Pattern-Oriented Modeling of Agent-Based Complex Systems”, *Science* 310:987–991: validar contra múltiples patrones, no contra una sola salida.
- **Müller et al. (2013)**, “ODD+D”: extiende ODD para documentar decisiones humanas, teoría de fondo y aprendizaje. Clave para justificar tus reglas conductuales.
- **Thiele, Kurth & Grimm (2014)**, “Facilitating Parameter Estimation and Sensitivity Analysis of Agent-Based Models”, *JASSS* 17(3):12: recetario de sensibilidad en NetLogo/R.
- **Lee et al. (2015)**, “The Complexities of Agent-Based Modeling Output Analysis”, *JASSS* 18(4):4: cómo analizar salidas estocásticas, réplicas, intervalos y series; útil para defender N=30 y la ventana 30k–50k.

**Teoría y evidencia fiscal**
- **Yitzhaki (1974)**, “A Note on Income Tax Evasion”, *JPubE*: muestra que, con multas proporcionales, subir la tasa puede aumentar el cumplimiento; un clásico sobre la sensibilidad de las predicciones teóricas.
- **Andreoni, Erard & Feinstein (1998)**, “Tax Compliance”, *JEL* 36(2):818–860: survey canónico.
- **Slemrod (2007)**, “Cheating Ourselves: The Economics of Tax Evasion”, *JEP* 21(1):25–48: review accesible; información de terceros y enforcement.
- **Alm (2019)**, “What Motivates Tax Compliance?”, *JES* 33(2):353–388: determinantes psicológicos, sociales e institucionales.
- **Kirchler, Hoelzl & Wahl (2008)**, “Enforced versus Voluntary Tax Compliance: The Slippery Slope Framework”, *JOEP* 29(2):210–225: poder vs confianza; útil para discutir cumplimiento forzado vs voluntario.
- **Luttmer & Singhal (2014)**, “Tax Morale”, *JEP* 28(4):149–168: qué es la moral tributaria y cómo se mide.
- **Pomeranz (2015)**, “No Taxation without Information”, *AER* 105(8):2539–2569: experimento de campo en Chile sobre IVA; información, auditorías y auto-enforcement. **Muy relevante para tu caso chileno**.
- **Naritomi (2019)**, “Consumers as Tax Auditors”, *AER* 109(9):3031–3072: monitoreo social/consumidores; útil para el canal social y la Ley 21.713.

**ABM de evasión**
- **Hokamp & Pickhardt (2010)**, *International Economic Journal*: agentes heterogéneos con imitación; clásico del campo.
- **Hokamp (2014)**, *JOEP*: back auditing, normas sociales y bienes públicos; el precedente más cercano a la memoria retrospectiva (aunque quede como línea futura).
- **Andrei, Comer & Koehler (2014)**, *JOEP*: redes y “big fish”; propagación de honestidad.
- **Noguera et al. (2014)**, *Revue française de sociologie*: SIMULFIS; memoria individual + influencia social.
- **Di Mauro, Pluchino & Biondo (2019)**, *EPJ B*: evasión como juego de contagio; umbral crítico ~55%. Analogía estructural de biestabilidad, no mecanismo idéntico.
- **Bloomquist (2011)**, *Public Finance Review*: coordinación evolutiva; **Bloomquist & Koehler (2015)**, *JASSS*: ABM a gran escala.
- **Hokamp, Gulyás, Koehler & Wijesinghe (eds., 2018)**, *Agent-Based Modeling of Tax Evasion* (Wiley): el libro de referencia del campo.
- **Hokamp (2024)**, “Literature Review of Utility Functions Within Computerised Agent-Based Models for Tax Evasion and Non-Compliance”: por qué las utilidades lineales producen decisiones todo-o-nada y las exponenciales son más realistas.

**Modelar personas**
- **Simon (1955)**, “A Behavioral Model of Rational Choice”, *QJE*: la racionalidad limitada original.
- **Kahneman & Tversky (1979)**, “Prospect Theory”, *Econometrica*: aversión al riesgo y pérdidas; base para reglas conductuales.
- **Gigerenzer & Selten (2002)**, *Bounded Rationality: The Adaptive Toolbox*: heurísticas y racionalidad ecológica.
- **Fehr & Schmidt (1999)**, “A Theory of Fairness, Competition, and Cooperation”, *QJE*: preferencias sociales.
- **Ostrom (1998)**, “A Behavioral Approach to the Rational Choice Theory of Collective Action”, *APSR*: normas, monitoreo y acción colectiva; puente conceptual con el cumplimiento tributario.
- **Ajzen (1991)**, “The Theory of Planned Behavior”; **Bandura (1977)**, *Social Learning Theory*: intención, norma subjetiva y aprendizaje por observación.
- **Kirchler (2007)**, *The Economic Psychology of Tax Behaviour*: el puente entre psicología económica y evasión.
- **Schlüter et al. (2017)**, *Ecological Economics*; **Groeneveld et al. (2017)**, *Environmental Modelling & Software*; **Müller-Hansen et al. (2017)**, *Earth System Dynamics*: cómo mapear y formalizar teorías de decisión en ABM. Lectura clave para justificar por qué elegiste esas reglas y no otras.

**Estadística y biestabilidad**
- **Hartigan & Hartigan (1985)**, “The Dip Test of Unimodality”, *Annals of Statistics*: el test que ya usas; entiende sus límites (frágil ante outliers y techos).
- **McLachlan & Peel (2000)**, *Finite Mixture Models*: base de GMM/BIC.
- **Gelman (2005)**, “Analysis of Variance: Why It Is More Important than Ever”, *Annals of Statistics*: defiende el diseño factorial y los efectos de interacción.
- **Dakos et al. (2012)**, *PLoS ONE*: métodos de señales tempranas en series simuladas.
- **Cumming (2014)**, “The New Statistics”: tamaños de efecto e intervalos, no solo p-valores.

**Filosofía de simulación (opcional)**
- **Grüne-Yanoff & Weirich (2010)**, “The Philosophy and Epistemology of Simulation: A Review”; **Winsberg (2010)**, *Science in the Age of Computer Simulation*; **Oreskes et al. (1994)**, “Verification, Validation, and Confirmation of Numerical Models”, *Science*; **Parker (2009)**, “Confirmation and Adequacy-for-Purpose in Climate Modelling”. Son la capa fina que te permite responder “¿cómo sabe un modelo algo?” sin titubear.

### C. Lo que ya está en el repo (`Papers/`)

| PDF | Qué es | Para qué te sirve |
|---|---|---|
| `(291225) Paper_Tax Compliance...Canessa...pdf` | Modelo base Canessa–Peña–Quezada | ★★★ Es tu punto de partida; domina reglas, métricas y ANOVAs |
| `hashimzade2016.pdf` | Hashimzade et al. 2016, targeting predictivo | ★★★ Núcleo del nuevo enfoque |
| `alm2017.pdf` | Alm, Bloomquist & McKee 2017, peer effects | ★★★ Ancla empírica de memoria social |
| `andrei2014.pdf` | Andrei et al. 2014, redes | ★★ Mecanismo de propagación |
| `hokamp2014.pdf` | Hokamp 2014, back auditing | ★★ Precedente de memoria institucional; línea futura |
| `hokamp2010.pdf` | Hokamp & Pickhardt 2010 | ★★ ABM canónico con heterogeneidad e imitación |
| `hashimzade2014.pdf` | Hashimzade et al. 2014, ABM y compliance | ★★ Estrategias de auditoría y ocupación |
| `hashimzade2016_2.pdf` | Hashimzade & Myles 2016, risk-based audits | ★★ Target effect / bomb-crater effect |
| `debacker2018.pdf` | DeBacker et al. 2018, decaimiento del efecto auditoría | ★★ Ancla del `audit-noise` (legado) |
| `beer2020.pdf` | Beer et al. 2020, audits deter/provoke | ★★ Heterogeneidad del efecto auditoría |
| `dimauro2019.pdf` | Di Mauro et al. 2019, contagio y umbral | ★★ Analogía de biestabilidad |
| `garciaalvarado2019.pdf` | García Alvarado 2019, redes | ★ Memoria social y políticas de red |
| `chica2021.pdf` | Chica et al. 2021, juego evolutivo | ★ Imitación y redes |
| `Arslan2013.pdf` | Arslan 2013, vecindad | ★ Efectos espaciales |
| `bloomquist2010.pdf` | Bloomquist 2011, coordinación evolutiva | ★ Puente ABM–equilibrio |
| `Revision_Literatura_Memoria_ABM_Tax_Evasion.md` | Revisión interna | Útil como mapa bibliográfico, pero su sección de “gaps/contribución” está escrita para el marco viejo. No la uses como narrativa; verifica los SSRN 2025–2026 antes de citarlos |

El PDF `Efecto de la vecindad...GARCH...` no es de este tema; ignóralo.

---

## 3. Plan de lectura de 6 semanas

| Semana | Lectura | Producto de escritura |
|---|---|---|
| 1 | Epstein 2006 (intro + generative sufficiency); Railsback & Grimm 2019 (primera mitad); Edmonds et al. 2019 | 1 página: “qué tipo de modelo es el mío y para qué es adecuado” |
| 2 | Windrum et al. 2007; Grimm et al. 2020; Müller et al. 2013; Thiele et al. 2014; Lee et al. 2015 | Borrador de Metodología/validación |
| 3 | Allingham & Sandmo 1972; Yitzhaki 1974; Slemrod 2019; Alm 2012 | Sección de teoría del Estado del Arte |
| 4 | Kleven et al. 2011; Pomeranz 2015; Naritomi 2019; Kirchler et al. 2008; Alm 2019 | Sección de evidencia empírica y cumplimiento |
| 5 | Hashimzade et al. 2016; Bachas et al. 2025; Hokamp 2014; Andrei et al. 2014; Di Mauro et al. 2019 | Sección de ABM/targeting y discusión |
| 6 | Scheffer et al. 2009; Hartigan & Hartigan 1985; McLachlan & Peel 2000; Gelman 2005 | Esqueleto de Resultados/Discusión y slides de defensa |

Para cada lectura, llena una ficha de 7 líneas: pregunta, mecanismo/método, datos/validación, resultado, supuestos/límites, cómo lo usas en tu tesis, cita textual o paráfrasis. Eso convierte la lectura en texto y te evita “leer por leer”.

---

## 4. Preguntas probables de defensa (y respuestas cortas)

1. **¿Por qué ABM y no una regresión o un experimento?**  
   Porque la pregunta es sobre un mecanismo dinámico con retroalimentación, heterogeneidad y regímenes emergentes. El ABM aísla ese mecanismo y permite contrafactuales que en el campo son difíciles de manipular. Los experimentos de campo complementan, no reemplazan.

2. **¿Cómo sabes que el modelo es correcto?**  
   No afirmo que sea “verdadero”; afirmo que es adecuado para explicar un mecanismo. La evidencia es la cadena: réplica, calibración, robustez, patrones, triangulación y transparencia. La pregunta correcta es “¿qué me permite concluir y por qué deberían creerme?”.

3. **¿Por qué deberíamos creer el umbral ~0.02?**  
   No crean el número exacto; crean el cambio cualitativo de régimen y sus condiciones de borde. El umbral es del modelo, no de Chile. La literatura (Hashimzade 2016, Bachas 2025) respalda la idea de que el targeting necesita cobertura y calidad de datos.

4. **¿Qué evidencia empírica respalda el mecanismo?**  
   Kleven et al. (2011) sobre información de terceros; Pomeranz (2015) en Chile; Naritomi (2019) sobre monitoreo social; Bachas et al. (2025) sobre targeting ingenuo; Alm et al. (2017) sobre peer effects; SII/PGCT 2026 sobre cobertura y focalización. El modelo es consistente con esa evidencia, no un test de ella.

5. **¿Está calibrado a Chile?**  
   Parcialmente: cobertura, sanciones, tasa e horizonte institucional están anclados a SII/legislación chilena; los parámetros conductuales vienen del modelo base y la literatura. Es un Chile estilizado, no un modelo de pronóstico. 1 tick ≠ 1 año; la cobertura 2% es una estilización al alza para mantener la dinámica observable.

6. **¿No es un artefacto de parámetros?**  
   Corrimos N=30, múltiples tasas, PF1/PF5, ambas métricas y varios tests; las reglas estaban pre-registradas. El resultado es robusto en la zona crítica y reportamos los tests frágiles (dip). Fuera de la zona, el modelo se comporta como se espera.

7. **¿Cómo evitas p-hacking?**  
   Pre-registro de hipótesis, tasas, N, tests y reglas de decisión; reporte de todas las celdas; corrección de Holm; declaración de la fragilidad del dip; no extender N después de ver resultados sin declararlo.

8. **¿Qué pasa con la memoria institucional?**  
   Fue el foco original; los resultados mostraron que no era la dimensión load-bearing en el base calibrado. Queda pinneada en k=1/noise=0, se reporta como condición de borde y se deja como línea futura. Es una decisión de alcance, no un fracaso oculto.

9. **¿Qué implicancias de política se siguen?**  
   Un piso de cobertura antes de sofisticar el targeting; considerar híbridos random + riesgo; invertir en calidad de datos. El modelo sugiere una dirección, no una prescripción exacta.

10. **¿Cuáles son las limitaciones?**  
    Reglas conductuales estilizadas; no distingue ingreso auto-reportado vs información de terceros; tick ≠ año; no hay imitación de red en el base; el score `strategic` es un oráculo estilizado; la validez externa requiere validación de campo. Todo eso se declara.

**Tu historia de defensa en 5 minutos:** (1) puzzle: el SII focaliza pero tiene cobertura ínfima; (2) pregunta: ¿paga focalizar bajo cobertura escasa?; (3) modelo: Canessa + cobertura × estrategia × memoria social, con libros vivos y calibración; (4) resultado: zona crítica, colapso/indeterminación/biestabilidad, random monótono; (5) evidencia: réplica, N=30, GMM/dip, field evidence; (6) implicancia: piso de cobertura/híbrido, no “randomizar por moda”; (7) límites: umbral del modelo, no de Chile. Ensáyala en 5 minutos y en 1 minuto.

---

## 5. Qué haría antes de escribir

1. **Congela un pre-registro ahora**, antes de ver los resultados definitivos: hipótesis direccionales, outcomes primarios/secundarios, tests, N, reglas de exclusión, qué cuenta como apoyo/refutación. El experimento ya está corriendo; este es el momento perfecto.
2. **Escribe la matriz claim–evidencia–límite** y mantenla actualizada. Es tu guion de defensa.
3. **Reescribe el índice del Estado del Arte** en 5 secciones: teoría y evidencia; fiscalización/targeting; memoria social; ABM y validación; vacío. Asigna 3–5 citas por sección.
4. **Escribe Metodología ya**, no esperes los resultados: ODD, calibración, pre-registro, análisis estadístico, validación y límites.
5. **Prepara el “núcleo de defensa”**: 10 papers con una ficha de 1 página cada uno.
6. **Haz un mock defense** con alguien que ataque los supuestos del modelo; las preguntas incómodas son el mejor entrenamiento.
7. **Incluye un apéndice de resultados nulos y tests frágiles**; eso no debilita la tesis, la hace creíble.

La sensación de “piso firme” no va a llegar de una lectura mágica. Va a llegar cuando puedas decir, sin titubear: *“Esto es lo que el modelo afirma, esto es lo que no afirma, esta es la evidencia que lo sostiene y este es el límite donde deja de valer.”* Eso es lo que un comité respeta.
