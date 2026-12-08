# Plano Maestro de Diseño (Spec): Plataforma Neurocognitiva PWA para Google Cloud Generative AI Leader (`PR000309` • `Spanish-Modern`)

- **Fecha del Diseño:** 8 de diciembre de 2026
- **Meta Oficial:** Aprobar con ≥85 % el examen **Google Cloud Certified - Generative AI Leader (`PR000309`)** el **martes 19 de enero de 2027 (Check-in 8:45 AM COT / Inicio 9:15 AM COT • 105 minutos • Idioma: `Spanish-Modern`)**.
- **Dispositivos Objetivo:** **iPhone** (Safari iOS + PWA instalada en Pantalla de Inicio con soporte offline) y **Mac** (navegador de escritorio), sincronizados automáticamente.
- **Estrategia de Construcción:** Arquitectura desacoplada en **módulos independientes** para desarrollo paralelo y verificado mediante **subagentes especializados pequeños**.

---

## 1. Fundamento Científico: Los 6 "Brain Hacks" de Neurociencia Aplicados al Sistema

En lugar de releer apuntes pasivamente (técnica calificada como de baja utilidad por **Dunlosky et al., 2013**, con <15 % de retención duradera), la aplicación automatiza **6 mecanismos neurobiológicos probados en laboratorio** para acelerar la comprensión profunda y blindar la memoria bajo presión de examen:

| # | Mecanismo Neurocientífico y Estudio Base | Qué Ocurre en el Cerebro | Mecánica Concreta Integrada en la App |
|---|---|---|---|
| **1** | **Efecto de Hipercorrección y Calibración Metacognitiva**<br>*(Butterfield & Metcalfe, 2001; estudios fMRI de Corteza Cingulada Anterior)* | Cuando cometes un error creyendo estar **seguro**, el cerebro dispara una señal intensa de sorpresa/error de predicción dopaminérgico que abre la neuroplasticidad y graba la corrección con mucha más fuerza. A la inversa, acertar "adivinando" crea una falsa *ilusión de competencia*. | **Matriz de Confianza en 1 Toque:** Al elegir una opción, marcas si respondes **🎯 Seguro** o **🤔 Con duda**.<br>• *Seguro + Fallo* = **🔴 Punto Ciego Crítico** (prioridad #1 en tu Radar y activa cápsula de hipercorrección).<br>• *Duda + Acierto* = **🟡 Falso Dominio** (no sube a "Dominada"; exige un segundo acierto seguro en otro día). |
| **2** | **Efecto Pre-Test / Fracaso Productivo**<br>*(Kornell, Hays & Bjork, 2009 — UCLA; Richland et al.)* | Intentar resolver un problema *antes* de estudiar la teoría (aunque falles) activa las redes semánticas previas y genera curiosidad neuroquímica, elevando hasta un **40–50 %** la absorción de la explicación posterior. | **Reto Pre-Test antes de la Teoría:** Cuando entras a estudiar un subtema nuevo en la Biblioteca, la app te lanza primero **1 pregunta-reto rápida** de activación neuronal antes de abrir la ficha **"📖 Entender a Fondo"**. |
| **3** | **Interrogación Elaborativa y Anti-Memoria Mecánica**<br>*(Dunlosky et al., 2013; Chi et al. — Self-Explanation)* | Si practicas muchas veces las mismas preguntas con opciones fijas, el cerebro hace trampa memorizando la posición visual (*"era la C"*) en vez de comprender la regla de negocio. La corteza prefrontal codifica comprensión transferible cuando explica *por qué gana una opción y por qué fallan las otras*. | **1) Barajado Dinámico de Opciones:** En cada intento las opciones cambian de orden visual para impedir memorizar letras.<br>**2) Anatomía de Respuesta en 3 capas:** cada explicación separa **🔑 Pista disparadora del enunciado**, **✅ Regla mental Feynman (1 frase)** y **❌ Por qué fallan los distractores**. |
| **4** | **Codificación Dual (Visual + Verbal)**<br>*(Allan Paivio, 1986; Richard Mayer — Multimedia Learning)* | El cerebro procesa lenguaje (redes de Broca/Wernicke) y esquemas espaciales (vía visual ventral) en dos canales paralelos. Codificar ambos crea **dos rutas independientes de recuperación** si te bloqueas en el examen. | **Esquemas Visuales SVG + Tablas de Contraste:** Cada una de las **16 Fichas Profundas (`1.1` a `4.3`)** incluye un **mapa visual / árbol de decisión en SVG** adaptable a pantalla de iPhone y modo oscuro, junto con la síntesis verbal. |
| **5** | **Práctica Entrelazada de Pares Confusos (Contrastive Interleaving)**<br>*(Rohrer & Taylor, 2007; Robert & Elizabeth Bjork — Desirable Difficulties)* | Estudiar un solo tema en bloque adormece la atención. Mezclar deliberadamente **conceptos casi idénticos** fuerza al cerebro a detectar los límites exactos que diferencian un producto o técnica de otro. | **Modo `⚔️ Duelo de Pares Confusos`:** Tandas de 10 preguntas que enfrentan conceptos gemelos del examen (*Google AI Studio vs. Agent Studio*, *Agent Search vs. Gemini Enterprise vs. Gemini Notebook*, *RAG vs. Fine-tuning*, *Gems vs. Saved Info*, *SAIF vs. IA Responsable*). |
| **6** | **Micro-Consolidación en Vigilia ("Waking Rest Neural Replay") y Espaciado**<br>*(Buch, Claudino & Cohen, 2021 — NIH; Cepeda et al., 2006)* | El NIH demostró con magnetoencefalografía que en pausas silenciosas de **10 a 15 segundos** sin estímulos justo tras aprender, el hipocampo reproduce la secuencia neuronal a **velocidad 20x**, consolidando la memoria antes de que el celular (redes/chats) la borre por interferencia. | **1) Pausa Neural Guiada de 15 s:** Al cerrar un Sprint de 10 preguntas o corregir un Punto Ciego Crítico, aparece un temporizador opcional de 15 s de descanso visual limpio.<br>**2) Algoritmo Espaciado Real:** Intervalos automáticos `Hoy → 1 día → 3 días → 7 días → 14 días` rumbo al 19 de enero. |

---

## 2. Taxonomía Oficial Exacta y Diagnóstico de Debilidades (`PR000309`)

Todas las **172 preguntas verificadas en español** (25 *Sample Questions* oficiales + 89 *Quizzes* de las 953 diapositivas ILT + 11 *Quizzes* de Google Skills + 47 preguntas de Mentoría) se clasifican en la estructura oficial exacta del PDF de Google en español (`generative_ai_leader_exam_guide_spanish.pdf`):

- **Sección 1: Aspectos básicos de la IA generativa (~30 % del examen)**
  - `1.1` Conceptos básicos de IA generativa, enfoques de AA (supervisado, no supervisado, refuerzo), ciclo de vida del AA, elección de modelo de base y 4 usos comerciales (crear, resumir, descubrir, automatizar).
  - `1.2` Datos en IA generativa: calidad y accesibilidad, estructurados vs. no estructurados, etiquetados vs. no etiquetados.
  - `1.3` Las 5 capas centrales del panorama: Infraestructura, Modelos, Plataformas, Agentes y Aplicaciones.
  - `1.4` Modelos de base de Google: Gemini, Gemma, Imagen y Veo.
- **Sección 2: Ofertas de IA generativa de Google Cloud (~35 % del examen)**
  - `2.1` Fortalezas de Google Cloud, enfoque abierto, infraestructura optimizada (Hypercomputer, TPU, GPU, Edge/LiteRT/Gemini Nano) y control de datos.
  - `2.2` Ofertas prediseñadas de productividad: app de Gemini / Gemini Advanced (Gems, Saved Info), Gemini Enterprise (API de Gemini Notebook, búsqueda multimodal, agentes) y Gemini para Google Workspace.
  - `2.3` Experiencia del cliente: búsqueda externa (Agent Search y Búsqueda de Google) y Paquete de interacción con los clientes (Agentes conversacionales / CX Agent Studio, Agent Assist, Conversational Insights y CCaaS).
  - `2.4` Herramientas para desarrolladores: Agent Platform (Model Garden, Agent Search, Agent Platform AutoML), ofertas de RAG (RAG prediseñada con Agent Search y APIs de RAG) y Gemini for Google Cloud.
  - `2.5` Herramientas para agentes (Extensiones, Funciones, Almacenes de datos, Complementos), APIs de IA prediseñadas (Speech, Translation, Document AI, Vision, Video, Natural Language) y cuándo elegir Agent Studio vs. Google AI Studio.
- **Sección 3: Técnicas para mejorar el resultado del modelo (~20 % del examen)**
  - `3.1` Limitaciones de los modelos de base (dependencia de datos, fecha límite de conocimiento, sesgo, equidad, alucinaciones, casos extremos), interacción humana (HITL) y supervisión continua MLOps (Model Registry, monitoreo de desviaciones, KPIs, Feature Store).
  - `3.2` Ingeniería de instrucciones: sin ejemplos, un ejemplo, varios ejemplos, instrucciones basadas en funciones (*role prompting*), encadenamiento de instrucciones, cadena de pensamientos (*CoT*) y escritura de instrucciones *ReAct* / *Metaprompting*.
  - `3.3` Fundamentación (*Grounding* con datos empresariales de origen, terceros y mundiales; las 3 ofertas de GCP) y parámetros de muestreo (tokens, temperatura, Top-P muestreo de núcleo, seguridad, longitud).
- **Sección 4: Estrategias comerciales para una solución exitosa (~15 % del examen)**
  - `4.1` Estrategia e implementación: factores de negocio/recursos, enfoque Top-Down + Bottom-Up, Matriz Creativa, pasos de integración y medición de impacto/ROI.
  - `4.2` IA segura: seguridad en el ciclo de vida del AA, Google Secure AI Framework (SAIF), IAM, Security Command Center y supervisión de cargas de trabajo.
  - `4.3` IA responsable: transparencia, privacidad (anonimización y seudonimización), sesgo/equidad, rendición de cuentas y explicabilidad (*Explainable AI*).

*(Nota: son exactamente **15 subtemas oficiales** en el PDF de Google en español: `1.1–1.4`, `2.1–2.5`, `3.1–3.3` y `4.1–4.3`, más 1 ficha `0.0` de Estrategia de Examen, Cronómetro de 105 min y Diccionario `Spanish-Modern` = **16 Fichas Profundas en total**).*

### Fórmula del Radar de Dificultad por Subtema
Para cada subtema oficial $S$, la app calcula:
- **Índice de Dificultad** (para ordenar tu *Top 3 Subtemas a Reforzar Hoy*): pondera con mayor peso los **🔴 Puntos Ciegos Críticos (*Seguro + Falló*, peso 3.0)**, seguidos de **🟠 Fallos con duda (peso 2.0)**, **🟡 Aciertos con duda / Falso dominio (peso 1.2)** y **preguntas vencidas en su curva de olvido (peso 1.0)**.
- **Semáforo Oficial Google Cloud por Sección:**
  - `🟢 Dominado (Meets)`: ≥ 85 % de las preguntas respondidas de la sección en estado *Dominio Real* (con mínimo 50 % de cobertura de la sección).
  - `🟡 Al límite (Borderline)`: 70 % – 84 % de dominio real.
  - `🔴 Prioridad de refuerzo (Does not meet)`: < 70 % de dominio real.
  - `⚪ Sin diagnóstico aún`: < 3 preguntas respondidas en esa sección (invita a lanzar el *Diagnóstico Inicial de 20 preguntas*).

---

## 3. Arquitectura Modular (Aislada para Desarrollo con Subagentes Pequeños)

La aplicación se construirá en la carpeta `/Users/andrespatino/Documents/certificacion/pwa-estudio/` (que será la raíz limpia publicada en el repositorio GitHub Pages `git-andres-patino/genai-leader-estudio`), dividida en **5 unidades independientes con contratos JSON/JS explícitos**:

```text
pwa-estudio/
├── index.html                  # Shell HTML semántico con meta tags iOS PWA y contenedores de vistas
├── manifest.webmanifest        # Configuración PWA instalable en iPhone y Mac
├── sw.js                       # Service Worker offline-first (cachea app, JSONs e íconos)
├── assets/
│   ├── icon-180.png            # Apple Touch Icon para pantalla de inicio de iPhone
│   ├── icon-192.png            # PWA Icon estándar
│   └── icon-512.png            # PWA Splash/Icon alta resolución
├── css/
│   └── app.css                 # Diseño Mobile-First iOS (safe-area, dark mode, bottom-sheet, cards)
├── data/
│   ├── questions.json          # 172 preguntas 100% ES enriquecidas con taxonomía 1.1-4.3 y neuro-pistas
│   └── library.json            # 16 Fichas Profundas (0.0 y 1.1-4.3) con diagramas SVG, tablas y casos
├── js/
│   ├── neuro-engine.js         # Lógica pura: Hipercorrección, Espaciado, Radar, Shuffling y Generador de Sesiones
│   ├── sync-engine.js          # Lógica pura: Persistencia localStorage + Sync automático GitHub Gist + QR/código
│   └── ui-app.js               # Controlador UI: Vistas, Bottom-Sheet "Entender a Fondo", Reloj 105m y Pausa NIH 15s
└── tests/
    └── verify_all.py           # Suite de validación integral de esquemas JSON, cobertura 172/16 y contratos JS
```

### Contratos de Interfaz entre Módulos (Para Ejecución Paralela de Subagentes)

#### Contrato A: `data/questions.json`
Array JSON de **172 objetos** (ordenados y con IDs estables idénticos a `all_172_questions.json` para no perder compatibilidad):
```json
{
  "id": "SQ-1",
  "num": 1,
  "source": "sample",
  "mod": "Pregunta de Muestra Oficial #1",
  "sectionId": "S2",
  "subtopicId": "2.4",
  "confusionPairId": "rag-vs-finetuning",
  "topic": "RAG Prediseñada con Agent Search vs. Ajuste Fino",
  "q": "Enunciado 100% en español...",
  "options": [
    ["A", "Texto opción 1 en español", false],
    ["B", "Texto opción correcta en español", true],
    ["C", "Texto opción 3 en español", false],
    ["D", "Texto opción 4 en español", false]
  ],
  "triggerClue": "Palabra o frase clave en el enunciado que delata la respuesta correcta",
  "mentalRule": "Regla Feynman en 1 frase corta para recordar de por vida",
  "exp": "Explicación oficial completa en español detallando por qué gana la correcta y por qué fallan las demás"
}
```
*Nota para preguntas multiselección:* Si `options` tiene más de una opción con `true` (ej. *"Elige dos opciones"*), la UI pide seleccionar las $N$ opciones antes de calificar el intento completo.

#### Contrato B: `data/library.json`
Objeto JSON con `examMeta`, `rebrandingDictionary`, `studyPlanWeeks`, `confusionPairs` y `topics` (array de las **16 Fichas Profundas**: `"0.0"`, `"1.1"`..`"1.4"`, `"2.1"`..`"2.5"`, `"3.1"`..`"3.3"`, `"4.1"`..`"4.3"`):
```json
{
  "id": "2.3",
  "sectionId": "S2",
  "weightLabel": "Sección 2 (~35%)",
  "title": "2.3 Búsqueda Externa (Agent Search) y Paquete de Interacción con los Clientes (CX)",
  "pretestQuestionId": "SQ-8",
  "feynmanSummary": "Explicación sencilla en 2 líneas...",
  "visualDiagramSvg": "<svg viewBox='0 0 600 240' ...>...</svg>",
  "keyPoints": [
    "Punto clave exhaustivo extraído de las 953 diapositivas, handouts, cursos y mentorías..."
  ],
  "comparisonTable": {
    "headers": ["Producto en Español", "Cuándo Elegirlo", "Trampa Común"],
    "rows": [["Agent Assist", "Apoya al agente humano EN VIVO...", "Confundirlo con CX Agent Studio..."]]
  },
  "spanishModernTerms": [
    {"en": "Customer Engagement Suite", "es": "Paquete de interacción con los clientes de Google"}
  ],
  "realCases": ["Caso real de los cursos oficiales y su lección para el examen..."],
  "examTraps": ["Trampa clásica a descartar en 3 segundos..."]
}
```

#### Contrato C: Estado del Usuario y Sincronización (`js/neuro-engine.js` & `js/sync-engine.js`)
Cada registro por pregunta en `state.progress[questionId]` guarda:
```json
{
  "status": "blindspot | gap | lucky | mastered",
  "stage": 0,
  "attempts": 2,
  "wrongCount": 1,
  "highConfWrongCount": 1,
  "lastConfidence": "sure | doubt",
  "lastReviewedAt": 1796770000000,
  "nextDueAt": 1796856400000,
  "updatedAt": 1796770000000
}
```
- **Fusión sin conflictos iPhone ↔ Mac (`mergeStates(local, remote)`):** Para cada `questionId`, gana el registro con mayor `updatedAt`. Para `checklist` (semanas y temario), gana `updatedAt` por clave. Así, si estudias en el iPhone en modo avión y luego abres el Mac, al reconectar se fusionan ambos avances sin sobrescribir ni perder ninguna pregunta.
- **Seguridad de Credenciales de Sync:** Ningún token ni Gist ID se escribe jamás en el código fuente ni en Git. El script local de configuración en el Mac crea un Gist privado con `gh` y muestra un **Código QR local** cuya URL lleva `#sync=<payload_base64>` en el *fragmento hash* (los navegadores nunca envían el `#hash` a ningún servidor HTTP). Al escanearlo una vez con la cámara del iPhone, la app guarda la configuración en `localStorage` del iPhone y limpia el hash de la barra de direcciones con `history.replaceState`.

---

## 4. Experiencia de Usuario en iPhone (iOS) y Flujos Principales

La navegación inferior (*Bottom Tab Bar* con `padding-bottom: env(safe-area-inset-bottom)`) tendrá **5 vistas claras y rápidas**:

1. **`🧭 Hoy & Radar` (Inicio Inteligente):**
   - Contador regresivo al **19 de enero de 2027 (8:45 AM COT)**.
   - **Radar de las 4 Secciones Oficiales** con barras de progreso y semáforo Google + **Top 3 Subtemas con Mayor Dificultad** (con botón directo *"📖 Entender"* y *"🎯 Entrenar"* en cada uno) + alerta especial si tienes **🔴 Puntos Ciegos Críticos (*Hipercorrección*)**.
   - **6 Botones de Acción Rápida:**
     1. `🧭 Diagnóstico Inicial (20 preg. proporcionales)`
     2. `🩺 Entrenar mis Puntos Débiles (10 preg.)`
     3. `⚔️ Duelo de Pares Confusos (10 preg. entrelazadas)`
     4. `⚡ Sprint Espaciado de Hoy (10 preg. vencidas / nuevas)`
     5. `🏆 Las 25 Sample Questions Oficiales`
     6. `⏱️ Simulacro Oficial Cronometrado (55 preg. • 105 min)` con boletín final por Sección 1–4.
2. **`📖 Biblioteca 1.1–4.3` (Toda la Documentación Capturada + Pre-Test + Mapas SVG):**
   - Las **16 Fichas Profundas** buscables al instante, con opción de activar el **Reto Pre-Test** antes de leer, diagramas visuales SVG, tablas comparativas, casos reales de los 5 cursos y botón para practicar solo las preguntas de esa ficha.
3. **`🎯 Decisión X → Y` (Entrenador de Reconocimiento Rápido y Diccionario `Spanish-Modern`):**
   - El diccionario completo de nuevos nombres de marca en español (`Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Instrucciones basadas en funciones`, etc.) + tarjetas *"Si el examen dice X → Elige Y"* con modo oculto de autoevaluación.
4. **`📝 Banco (172)` (Explorador Filtrable Total):**
   - Filtro por Sección (`S1`–`S4`), Subtema (`1.1`–`4.3`), Fuente (*Sample, Slides, Skills, Mentoría*) o Estado Neurocognitivo (*🔴 Puntos Ciegos, 🟠 Falladas, 🟡 Con duda, 🟢 Dominadas*).
5. **`🗓️ Plan 19 Ene & Sync` (Ruta de 6 Semanas + QR iPhone ↔ Mac):**
   - Plan semanal marcable hasta el 19 de enero, checklist oficial de Google en español y estado de sincronización en la nube (botón para mostrar QR de vinculación a pantalla de inicio de iPhone o sincronizar ahora).

### Flujo Micro-Interacción al Responder una Pregunta (Cero Fricción en iPhone)
1. Lees el enunciado (con opciones barajadas dinámicamente).
2. Arriba de las opciones tienes un selector rápido de estado mental: **`🎯 Estoy seguro`** (activo por defecto) | **`🤔 Tengo duda`** (1 toque para alternar antes de tocar la opción, sin popups molestos).
3. Tocas la opción elegida → revelación inmediata:
   - Si estabas **Seguro y fallaste**, muestra el banner **⚡ ¡Momento de Hipercorrección! Tu cerebro está listo para grabar esto de por vida**.
   - Muestra **🔑 Pista del enunciado**, **✅ Regla Feynman**, **💡 Explicación completa** y el botón destacado **`📖 Entender a fondo este subtema (Ficha + Mapa Visual)`** que abre el *bottom-sheet* deslizable encima sin perder tu lugar en el Sprint.
4. Al completar las 10 preguntas del Sprint, aparece la tarjeta opcional **`🧘 Pausa Neural NIH (15 segundos)`** con cuenta regresiva suave para consolidar lo aprendido, más resumen de cuánto subió tu Radar.

---

## 5. Manejo de Errores, Offline y Criterios de Verificación

- **Modo Avión / Sin Red en iPhone:** El Service Worker responde desde caché local (`Cache-First` con actualización en segundo plano `Stale-While-Revalidate`). Si no hay internet, `sync-engine.js` marca `pendingSync = true` en `localStorage` y sincroniza automáticamente al detectar el evento `online` o al abrir la app con red.
- **Verificación Automatizada Obligatoria antes de Entregar:**
  1. `172/172` preguntas con `sectionId` (`S1`–`S4`), `subtopicId` (`1.1`–`4.3`), `triggerClue`, `mentalRule`, enunciado y opciones 100 % en español.
  2. `16/16` fichas profundas en `library.json` con `visualDiagramSvg` válido, tabla comparativa, términos `Spanish-Modern` y preguntas vinculadas.
  3. Pruebas unitarias de `neuro-engine.js` (clasificación de los 4 cuadrantes de confianza, barajado de opciones preservando la respuesta correcta incluso en multiselección, cálculo del Radar y fusión `mergeStates` sin pérdida de datos).
  4. Despliegue real en GitHub Pages (`200 OK` por HTTPS) + actualización de la copia local y guía sincronizada.
