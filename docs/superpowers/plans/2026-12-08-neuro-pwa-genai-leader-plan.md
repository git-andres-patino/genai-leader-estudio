# Neurocognitive iPhone + Mac PWA Study Platform Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. After completing EVERY task, update `docs/brain/abierto.md` ("Dónde Quedamos"), run `brain.py index` + `brain.py scan`, and commit/push strictly under GitHub account `git-andres-patino`.

**Goal:** Construir y publicar en GitHub Pages (`git-andres-patino/genai-leader-estudio`) una PWA instalable en iPhone y Mac, 100 % en español (`Spanish-Modern`), que diagnostique debilidades en los 15 subtemas oficiales (`1.1`–`4.3`) del examen Google Cloud Generative AI Leader (`PR000309`, cita: 19 de enero de 2027, 8:45 AM COT, 105 min), integre las 16 Fichas Profundas con mapas visuales SVG de toda la documentación capturada y aplique los 6 Brain Hacks de neurociencia con sincronización iPhone ↔ Mac.

**Architecture:** Aplicación web progresiva estática sin pasos frágiles de compilación (HTML5 semántico + CSS iOS Safe-Area + Vanilla ES6 JS modular + JSON estructurado + Service Worker offline-first). El trabajo se divide en 5 tareas desacopladas por contratos estrictos (`data/questions.json`, `data/library.json`, `js/neuro-engine.js` + `js/sync-engine.js`, `UI + PWA Shell`, y `GitHub Pages Deploy + Local Sync QR`) para ejecución rápida mediante subagentes pequeños (`flash`).

**Tech Stack:** HTML5, CSS3 Custom Properties (`env(safe-area-inset-*)`, Dark/Light Theme), Vanilla JavaScript (ES6+, compatible tanto con navegador iOS Safari/Chrome como con Node.js para tests unitarios), SVG inline diagrams, Python 3 stdlib para generación/validación de datos, GitHub Pages + GitHub Gist REST API para sincronización en segundo plano.

## Global Constraints

- **Cuenta Git/GitHub exclusiva:** `git-andres-patino` (`45313826+git-andres-patino@users.noreply.github.com`). NUNCA usar other accounts.
- **Formato obligatorio de commits (Conventional Commits):** `<gitmoji> <type>(<scope>): <subject en inglés, imperativo, sin punto final>`.
- **Idioma 100 % Español (`Spanish-Modern`):** Las 172 preguntas, opciones, explicaciones, fichas de documentación y textos de interfaz deben estar en español usando los términos oficiales del PDF `data-sources/exam_guide_spanish.md` (`Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Paquete de interacción con los clientes de Google`, `Instrucciones basadas en funciones`, `Fundamentación`, `Generación mejorada por recuperación [RAG]`, `Top-P [muestreo de núcleo]`, `Monitoreo de las desviaciones`, `Interacción humana [HITL]`).
- **Cero secretos en Git:** Jamás incluir tokens de GitHub en ningún archivo rastreado. El payload de sincronización viaja únicamente en `#sync=...` dentro de `sync-qr-local.html` (ignorado en `.gitignore`).
- **Requisitos iOS Safari / iPhone PWA:** Todo `<input>`, `<select>` y `<textarea>` debe tener `font-size: 16px` mínimo (evita zoom forzado en iPhone); barra inferior con `padding-bottom: calc(10px + env(safe-area-inset-bottom))`; meta tags `apple-mobile-web-app-capable` y `viewport-fit=cover`.
- **Checkpoint obligatorio en `docs/brain/abierto.md`:** Cada tarea termina actualizando su fila en `docs/brain/abierto.md` a `[x] COMPLETADA`, corriendo `brain.py index` y `brain.py scan`, haciendo commit y `git push` a `git-andres-patino/genai-leader-estudio`.

---

### Task 1: Clasificación Taxonómica Oficial (`1.1`–`4.3`) y Neuro-Enriquecimiento de las 172 Preguntas (`pwa-estudio/data/questions.json`)

**Files:**
- Create: `pwa-estudio/scripts/build_questions_taxonomy.py`
- Create: `pwa-estudio/data/questions.json`
- Create: `pwa-estudio/tests/test_questions.py`
- Modify: `docs/brain/abierto.md`

**Interfaces:**
- Consumes: `data-sources/all_172_questions.json` y `data-sources/exam_guide_spanish.md`
- Produces: `pwa-estudio/data/questions.json` — Array JSON de exactamente **172** objetos con claves obligatorias:
  `id` (string), `num` (int), `source` (`"sample"|"slides"|"skills"|"mentor"`), `mod` (string), `sectionId` (`"S1"|"S2"|"S3"|"S4"`), `subtopicId` (`"1.1"|"1.2"|"1.3"|"1.4"|"2.1"|"2.2"|"2.3"|"2.4"|"2.5"|"3.1"|"3.2"|"3.3"|"4.1"|"4.2"|"4.3"`), `confusionPairId` (string o `null`, de conjunto válido: `"studio-vs-agent-studio"`, `"enterprise-vs-notebook-vs-platform"`, `"rag-vs-finetuning"`, `"gems-vs-savedinfo"`, `"saif-vs-rai"`, `"cx-suite"`, `"ml-approaches"`, `"agent-tools"`, `"models-family"`), `topic` (string en español), `q` (string en español), `options` (lista de `[letra, texto_es, bool_correcta]`), `triggerClue` (string no vacío: pista clave del enunciado), `mentalRule` (string no vacío: regla Feynman en 1 frase), `exp` (string no vacío en español).

- [ ] **Step 1: Escribir el test de validación `pwa-estudio/tests/test_questions.py`**

```python
# -*- coding: utf-8 -*-
import json, os, sys

VALID_SECTIONS = {"S1", "S2", "S3", "S4"}
VALID_SUBTOPICS = {
    "1.1", "1.2", "1.3", "1.4",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
}
SUBTOPIC_TO_SECTION = {s: f"S{s.split('.')[0]}" for s in VALID_SUBTOPICS}

def main():
    path = os.path.join(os.path.dirname(__file__), "..", "data", "questions.json")
    assert os.path.exists(path), f"Missing {path}"
    with open(path, encoding="utf-8") as f:
        qs = json.load(f)
    assert len(qs) == 172, f"Expected 172 questions, got {len(qs)}"
    seen_ids = set()
    covered_subtopics = set()
    pair_count = 0
    for q in qs:
        qid = q["id"]
        assert qid not in seen_ids, f"Duplicate id {qid}"
        seen_ids.add(qid)
        assert q["subtopicId"] in VALID_SUBTOPICS, f"Invalid subtopic {q.get('subtopicId')} on {qid}"
        assert q["sectionId"] == SUBTOPIC_TO_SECTION[q["subtopicId"]], f"Section mismatch on {qid}"
        covered_subtopics.add(q["subtopicId"])
        assert len(q.get("q", "").strip()) > 15, f"Empty question on {qid}"
        assert len(q.get("triggerClue", "").strip()) > 8, f"Missing triggerClue on {qid}"
        assert len(q.get("mentalRule", "").strip()) > 12, f"Missing mentalRule on {qid}"
        assert len(q.get("exp", "").strip()) > 15, f"Missing exp on {qid}"
        opts = q.get("options", [])
        assert len(opts) >= 2, f"Too few options on {qid}"
        assert sum(1 for o in opts if o[2] is True) >= 1, f"No correct option on {qid}"
        if q.get("confusionPairId"):
            pair_count += 1
    assert covered_subtopics == VALID_SUBTOPICS, f"Uncovered subtopics: {VALID_SUBTOPICS - covered_subtopics}"
    assert pair_count >= 50, f"Expected >=50 confusion-pair tagged questions for Contrastive Interleaving, got {pair_count}"
    print(f"PASS: 172/172 questions validated across all 15 official subtopics ({pair_count} in confusion pairs).")

if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Ejecutar `python3 pwa-estudio/tests/test_questions.py` para verificar que falla inicialmente**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_questions.py`
Expected: FAIL (`AssertionError: Missing .../questions.json`).

- [ ] **Step 3: Implementar `pwa-estudio/scripts/build_questions_taxonomy.py` y generar `pwa-estudio/data/questions.json`**

El script lee `data-sources/all_172_questions.json`, clasifica con precisión semántica cada una de las 172 preguntas en su subtema oficial `1.1`–`4.3` (garantizando cobertura en los 15 subtemas), asigna `confusionPairId` a las preguntas que contrastan conceptos gemelos, extrae/genera `triggerClue` (palabra/restricción clave del enunciado en español), `mentalRule` (regla mental Feynman concisa basada en el tema y respuesta correcta) y asegura que toda pregunta tenga `exp` clara en español (incluyendo las 47 de mentoría si alguna tuviera `exp` corta, completándola desde `mentor_raw` y la opción correcta).

- [ ] **Step 4: Ejecutar `python3 pwa-estudio/tests/test_questions.py` y verificar PASS**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_questions.py`
Expected: `PASS: 172/172 questions validated across all 15 official subtopics (...)`.

- [ ] **Step 5: Actualizar `docs/brain/abierto.md` (Tarea 1 `[x] COMPLETADA`), correr `brain.py index` + `scan` y hacer commit**

```bash
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py index --repo /Users/andrespatino/Documents/certificacion
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py scan --repo /Users/andrespatino/Documents/certificacion
git add pwa-estudio/scripts/build_questions_taxonomy.py pwa-estudio/data/questions.json pwa-estudio/tests/test_questions.py docs/brain/
git commit -m "✨ feat(data): map 172 spanish questions to official taxonomy and neuro clues"
```

---

### Task 2: Construcción de las 16 Fichas Profundas con Diagramas SVG de Codificación Dual (`pwa-estudio/data/library.json`)

**Files:**
- Create: `pwa-estudio/scripts/build_deep_library.py`
- Create: `pwa-estudio/data/library.json`
- Create: `pwa-estudio/tests/test_library.py`
- Modify: `docs/brain/abierto.md`

**Interfaces:**
- Consumes: `data-sources/official_spanish_guide_data.py`, `data-sources/exam_guide_spanish.md`, `data-sources/study_guide_english.md`, `data-sources/all_172_questions.json` y `Guia_Oficial_Slides_y_Recursos_GenAI_Leader.md`.
- Produces: `pwa-estudio/data/library.json` con estructura exacta:
  - `examMeta`: objeto con datos de la cita del `2027-01-19T08:45:00-05:00` (`PR000309`, `105` min, `Spanish-Modern`).
  - `rebrandingDictionary`: array de traducciones oficiales `Spanish-Modern`.
  - `studyPlanWeeks`: array de las 6 semanas al 19 de enero.
  - `decisionMatrix`: array de reglas `"Si dice X → Elige Y"` (mínimo 28 reglas incluyendo los nuevos términos de la Guía Oficial en español).
  - `caseStudies`: array de los casos reales de negocio de los cursos.
  - `confusionPairs`: array de los 9 duelos contrastivos con título, descripción y par comparado.
  - `topics`: array de **16 Fichas Profundas** (`"0.0"`, `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`, `"2.1"`, `"2.2"`, `"2.3"`, `"2.4"`, `"2.5"`, `"3.1"`, `"3.2"`, `"3.3"`, `"4.1"`, `"4.2"`, `"4.3"`), cada una con: `id`, `sectionId`, `weightLabel`, `title`, `pretestQuestionId` (ID real existente en `questions.json`), `feynmanSummary`, `visualDiagramSvg` (`<svg viewBox=...>` limpio usando variables CSS `currentColor` / colores legibles en claro y oscuro), `keyPoints` (mínimo 5 puntos exhaustivos de las diapositivas/cursos/mentorías), `comparisonTable` (`{headers, rows}`), `spanishModernTerms` (`[{en, es}]`), `realCases` y `examTraps`.

- [ ] **Step 1: Escribir el test de validación `pwa-estudio/tests/test_library.py`**

```python
# -*- coding: utf-8 -*-
import json, os, xml.etree.ElementTree as ET

EXPECTED_IDS = [
    "0.0",
    "1.1", "1.2", "1.3", "1.4",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
]

def main():
    base = os.path.join(os.path.dirname(__file__), "..", "data")
    with open(os.path.join(base, "library.json"), encoding="utf-8") as f:
        lib = json.load(f)
    q_ids = set()
    q_path = os.path.join(base, "questions.json")
    if os.path.exists(q_path):
        with open(q_path, encoding="utf-8") as fq:
            q_ids = {x["id"] for x in json.load(fq)}

    assert lib["examMeta"]["length_minutes"] == 105
    assert len(lib["rebrandingDictionary"]) >= 14
    assert len(lib["studyPlanWeeks"]) == 6
    assert len(lib["decisionMatrix"]) >= 25
    assert len(lib["confusionPairs"]) >= 8

    topics = lib["topics"]
    got_ids = [t["id"] for t in topics]
    assert got_ids == EXPECTED_IDS, f"Expected topic IDs {EXPECTED_IDS}, got {got_ids}"

    for t in topics:
        tid = t["id"]
        assert len(t["feynmanSummary"]) > 30, f"Short feynmanSummary on {tid}"
        assert len(t["keyPoints"]) >= 5, f"Too few keyPoints on {tid}"
        svg = t["visualDiagramSvg"].strip()
        assert svg.startswith("<svg") and svg.endswith("</svg>"), f"Invalid SVG wrapper on {tid}"
        ET.fromstring(svg)  # Must parse as valid XML/SVG!
        tbl = t["comparisonTable"]
        assert len(tbl["headers"]) >= 2 and len(tbl["rows"]) >= 2, f"Incomplete table on {tid}"
        assert len(t["examTraps"]) >= 2, f"Too few examTraps on {tid}"
        if q_ids:
            assert t["pretestQuestionId"] in q_ids, f"Invalid pretestQuestionId {t['pretestQuestionId']} on {tid}"

    print("PASS: 16/16 Deep Library Sheets + valid XML Dual-Coding SVGs verified.")

if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Ejecutar `python3 pwa-estudio/tests/test_library.py` para verificar que falla inicialmente**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_library.py`
Expected: FAIL (`FileNotFoundError`).

- [ ] **Step 3: Implementar `pwa-estudio/scripts/build_deep_library.py` y generar `pwa-estudio/data/library.json`**

Consolidar toda la documentación capturada (las 953 diapositivas ILT, handouts, 5 cursos de Google Skills, 3 mentorías con Gemini 2.5 Thinking budget / MCP / A2A / ADK / LiteRT / 8 dimensiones de datos, el *Student Workbook* y la Guía Oficial en español) en las 16 Fichas Profundas, creando un diagrama SVG limpio y didáctico específico para cada ficha.

- [ ] **Step 4: Ejecutar `python3 pwa-estudio/tests/test_library.py` y verificar PASS**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_library.py`
Expected: `PASS: 16/16 Deep Library Sheets + valid XML Dual-Coding SVGs verified.`

- [ ] **Step 5: Actualizar `docs/brain/abierto.md` (Tarea 2 `[x] COMPLETADA`), correr `brain.py index` + `scan` y hacer commit**

```bash
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py index --repo /Users/andrespatino/Documents/certificacion
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py scan --repo /Users/andrespatino/Documents/certificacion
git add pwa-estudio/scripts/build_deep_library.py pwa-estudio/data/library.json pwa-estudio/tests/test_library.py docs/brain/
git commit -m "✨ feat(library): build 16 deep documentation sheets with dual-coding svg diagrams"
```

---

### Task 3: Motor Neurocognitivo (`neuro-engine.js`) y Motor de Sincronización iPhone ↔ Mac (`sync-engine.js`)

**Files:**
- Create: `pwa-estudio/js/neuro-engine.js`
- Create: `pwa-estudio/js/sync-engine.js`
- Create: `pwa-estudio/tests/test_engines.mjs`
- Modify: `docs/brain/abierto.md`

**Interfaces:**
- `pwa-estudio/js/neuro-engine.js` (expone `window.NeuroEngine` en navegador y `export` / `module.exports` en Node):
  - `classifyAttempt(prevRecord, isCorrect, confidence, nowMs)`:
    - `confidence === 'sure' && !isCorrect` → `status: 'blindspot'`, `stage: 0`, `highConfWrongCount + 1`, `nextDueAt: nowMs` (Efecto Hipercorrección, prioridad máxima).
    - `confidence === 'doubt' && !isCorrect` → `status: 'gap'`, `stage: 0`, `nextDueAt: nowMs`.
    - `confidence === 'doubt' && isCorrect` → `status: 'lucky'`, `stage: 0`, `nextDueAt: nowMs + 12*3600*1000` (Bloquea ilusión de competencia: NO pasa a `mastered`).
    - `confidence === 'sure' && isCorrect` → `status: 'mastered'`, avanza `stage` (`1→1d`, `2→3d`, `3→7d`, `4+→14d`), calcula `nextDueAt`.
  - `shuffleQuestionOptions(question, seedOrRng)`: devuelve copia de `options` barajada preservando `[newLetter ('A'..'E'), text, isCorrect, origLetter]` tanto para opción única como multiselección.
  - `evaluateAnswer(shuffledOptions, selectedIndices)`: devuelve `true` solo si el conjunto exacto de índices seleccionados coincide con todos los `opt[2] === true`.
  - `computeRadar(questions, progressMap, nowMs)`: devuelve resumen por `S1..S4` (peso oficial 30/35/20/15%, cobertura, porcentaje de `mastered`, semáforo `meets|borderline|risk|untested`, conteo de `blindspots`, `dueToday`) y ranking de los 15 subtemas ordenados por `difficultyScore` descendente (`topWeakSubtopics` = top 3 con dificultad > 0).
  - `buildStudySession(mode, questions, progressMap, opts)`:
    - `'diagnostic'` (20 preguntas proporcionales: 6 de S1, 7 de S2, 4 de S3, 3 de S4 priorizando no vistas).
    - `'weaknesses'` (10 preguntas priorizando `blindspot` > `gap` > `lucky` > subtemas con mayor `difficultyScore`).
    - `'confusion'` (10 preguntas entrelazando pares confusos `confusionPairId`).
    - `'daily'` (10 preguntas combinando vencidas `nextDueAt <= nowMs` + nuevas entrelazadas entre las 4 secciones).
    - `'sample25'` (las 25 `source === 'sample'`).
    - `'exam55'` (55 preguntas proporcionales al examen real: 16 de S1, 19 de S2, 11 de S3, 9 de S4).
    - `'subtopic'` (todas las preguntas de `opts.subtopicId`).
- `pwa-estudio/js/sync-engine.js` (expone `window.SyncEngine` y `module.exports`):
  - `mergeStates(localState, remoteState)`: fusión determinista sin pérdida de datos comparando `updatedAt` por `questionId` en `progress` y por `itemKey` en `checklist`, conservando sesiones completadas únicas por `sessionId`.
  - `parseSyncHash(locationHash)`: extrae `{gistId, token}` de `#sync=<base64url>`, valida formato sin lanzar excepción si está corrupto.
  - `encodeSyncPayload({gistId, token})` / `exportBackupCode(state)` / `importBackupCode(code)`: respaldo manual offline + sync automático con API REST `https://api.github.com/gists/<gistId>` (archivo `genai_leader_neuro_state.json`) con debounce de 2.5 s y reintento en evento `online`.

- [ ] **Step 1: Escribir tests unitarios `pwa-estudio/tests/test_engines.mjs`**

Verifica con `node`:
1. Los 4 cuadrantes de `classifyAttempt` (especialmente que `doubt + correct` quede en `'lucky'` y NO `'mastered'`, y que `sure + wrong` quede en `'blindspot'`).
2. Intervalos espaciados `1d → 3d → 7d → 14d` en aciertos seguros consecutivos.
3. `shuffleQuestionOptions` + `evaluateAnswer` en preguntas simples y multiselección.
4. `computeRadar` y proporciones exactas de `buildStudySession('diagnostic')` (20) y `buildStudySession('exam55')` (55 = 16+19+11+9).
5. `mergeStates` fusionando avances hechos offline en iPhone + avances hechos en Mac sin perder ningún registro más reciente.

- [ ] **Step 2: Ejecutar `node pwa-estudio/tests/test_engines.mjs` para verificar fallo inicial**

Run: `node /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_engines.mjs`
Expected: FAIL (`Cannot find module`).

- [ ] **Step 3: Implementar `pwa-estudio/js/neuro-engine.js` y `pwa-estudio/js/sync-engine.js`**

Implementar ambos módulos limpios, sin dependencias externas, compatibles con navegador y Node.

- [ ] **Step 4: Ejecutar `node pwa-estudio/tests/test_engines.mjs` y verificar PASS**

Run: `node /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/test_engines.mjs`
Expected: `PASS: All NeuroEngine & SyncEngine unit tests passed.`

- [ ] **Step 5: Actualizar `docs/brain/abierto.md` (Tarea 3 `[x] COMPLETADA`), correr `brain.py index` + `scan` y hacer commit**

```bash
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py index --repo /Users/andrespatino/Documents/certificacion
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py scan --repo /Users/andrespatino/Documents/certificacion
git add pwa-estudio/js/neuro-engine.js pwa-estudio/js/sync-engine.js pwa-estudio/tests/test_engines.mjs docs/brain/
git commit -m "✨ feat(engine): add neurocognitive radar spaced engine and iphone gist sync"
```

---

### Task 4: Interfaz Nativa iPhone PWA (`index.html`, `css/app.css`, `js/ui-app.js`, `sw.js`, Íconos) y Suite Integral `verify_all.py`

**Files:**
- Create: `pwa-estudio/scripts/generate_pwa_icons.py`
- Create: `pwa-estudio/assets/icon-180.png`, `pwa-estudio/assets/icon-192.png`, `pwa-estudio/assets/icon-512.png`
- Create: `pwa-estudio/manifest.webmanifest`
- Create: `pwa-estudio/sw.js`
- Create: `pwa-estudio/css/app.css`
- Create: `pwa-estudio/index.html`
- Create: `pwa-estudio/js/ui-app.js`
- Create: `pwa-estudio/tests/verify_all.py`
- Modify: `docs/brain/abierto.md`

**Interfaces:**
- Consumes: `data/questions.json`, `data/library.json`, `window.NeuroEngine`, `window.SyncEngine`.
- Produces: Aplicación PWA completa lista para abrir en iPhone Safari / Home Screen y Mac:
  - **5 pestañas ergonómicas inferiores en móvil y superiores en escritorio:**
    1. `🧭 Hoy & Radar` (cuenta regresiva al 19 Ene 2027 8:45 AM COT, barras de las 4 Secciones Oficiales con semáforo Google, tarjetas de **Top 3 Subtemas con Mayor Dificultad** con botones directos `📖 Entender` y `🎯 Entrenar`, alerta de **🔴 Puntos Ciegos de Hipercorrección** y los 6 modos de estudio).
    2. `📖 Biblioteca` (las 16 Fichas Profundas `0.0` y `1.1`–`4.3` con buscador, **Modo Reto Pre-Test** antes de abrir la teoría, diagrama SVG de Codificación Dual, tablas comparativas, términos `Spanish-Modern`, casos reales y botón `🎯 Practicar las N preguntas de este subtema`).
    3. `🎯 Decisión X→Y` (diccionario `Spanish-Modern` + reglas anti-trampas con modo oculto de autoevaluación + los 9 duelos de pares confusos).
    4. `📝 Banco (172)` (buscador instantáneo + filtros por Sección `S1..S4`, Subtema `1.1..4.3`, Fuente y Estado Neurocognitivo `🔴 Punto Ciego`, `🟠 Brecha`, `🟡 Con Duda`, `🟢 Dominada`, `⚪ Sin responder`).
    5. `🗓️ 19 Ene & Sync` (plan de 6 semanas marcable, checklist oficial del PDF en español, panel de sincronización iPhone ↔ Mac + instrucciones visuales de 2 pasos para *"Agregar a pantalla de inicio"* en Safari de iPhone + exportar/importar respaldo).
  - **Componentes Neurocognitivos en Vivo durante las Preguntas:**
    - Switch táctil de 1 toque antes de responder: `🎯 Estoy seguro` (default) vs. `🤔 Tengo duda`.
    - Soporte completo para preguntas de opción única (califica al tocar) y de selección múltiple (muestra badge `"Selecciona N opciones"` + botón `"Confirmar selección"`).
    - Feedback en 3 capas: banner de *⚡ Hipercorrección* (si falló estando seguro) o *🟡 Acertaste con duda (repasaremos pronto)* + **🔑 Pista del enunciado** + **✅ Regla Feynman** + **💡 Explicación completa** + botón **`📖 Entender a fondo este subtema`** que abre el *Bottom-Sheet* deslizable estilo iOS encima sin perder la sesión activa.
    - Cronómetro adhesivo de **105:00 minutos** en el Simulacro de 55 preguntas + boletín final desglosado por las 4 Secciones Oficiales.
    - Modal opcional de **🧘 Pausa Neural NIH de 15 segundos** al terminar un Sprint de 10 preguntas para permitir el *waking neural replay 20x*.

- [ ] **Step 1: Crear `pwa-estudio/tests/verify_all.py` (ejecuta `test_questions.py`, `test_library.py`, `test_engines.mjs` y valida que existan y enlacen todos los activos PWA, meta tags iOS, `font-size: 16px` en inputs y lista completa del Service Worker)**

- [ ] **Step 2: Ejecutar `python3 pwa-estudio/tests/verify_all.py` para confirmar fallo antes de crear la UI**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/verify_all.py`
Expected: FAIL (`Missing index.html / manifest.webmanifest / sw.js`).

- [ ] **Step 3: Generar íconos PNG válidos (`generate_pwa_icons.py`), `manifest.webmanifest`, `sw.js`, `css/app.css`, `index.html` y `js/ui-app.js`**

- [ ] **Step 4: Ejecutar `python3 pwa-estudio/tests/verify_all.py` + verificación sintáctica `node --check pwa-estudio/js/ui-app.js pwa-estudio/sw.js` y confirmar PASS total**

Run: `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/verify_all.py && node --check /Users/andrespatino/Documents/certificacion/pwa-estudio/js/ui-app.js && node --check /Users/andrespatino/Documents/certificacion/pwa-estudio/sw.js`
Expected: `ALL CHECKS PASSED (172 questions, 16 SVG sheets, Neuro/Sync engines, iOS PWA shell & Service Worker).`

- [ ] **Step 5: Actualizar `docs/brain/abierto.md` (Tarea 4 `[x] COMPLETADA`), correr `brain.py index` + `scan` y hacer commit**

```bash
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py index --repo /Users/andrespatino/Documents/certificacion
python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py scan --repo /Users/andrespatino/Documents/certificacion
git add pwa-estudio/ docs/brain/
git commit -m "✨ feat(pwa): build ios-ready neurocognitive study pwa shell and offline service worker"
```

---

### Task 5: Despliegue en GitHub Pages (`git-andres-patino`), Configuración de Gist Sync + QR Local para iPhone y Cierre del Brain

**Files:**
- Create: `.github/workflows/deploy-pages.yml`
- Create (local only, gitignored): `sync-qr-local.html`
- Modify: `docs/brain/abierto.md`

**Interfaces:**
- Verifica identidad `gh api user --jq .login` == `git-andres-patino`.
- Publica `pwa-estudio/` en GitHub Pages bajo `https://git-andres-patino.github.io/genai-leader-estudio/` usando GitHub Actions Pages deployment oficial.
- Crea un Gist secreto (`genai_leader_neuro_state.json`) en `git-andres-patino` para el estado inicial y genera localmente `sync-qr-local.html` (ignorado por Git) con el enlace mágico y código QR escaneable con la cámara del iPhone para abrir e instalar la app ya sincronizada con el Mac.

- [ ] **Step 1: Crear `.github/workflows/deploy-pages.yml` que publica `pwa-estudio/` en GitHub Pages al hacer push a `main`**

- [ ] **Step 2: Mergear/pasar a rama `main` (o publicar desde `main`), empujar a `git-andres-patino/genai-leader-estudio`, activar GitHub Pages y esperar `200 OK` en `https://git-andres-patino.github.io/genai-leader-estudio/`**

- [ ] **Step 3: Crear el Gist privado inicial en `git-andres-patino` y generar `sync-qr-local.html` (verificando con `git status` y `brain.py scan` que ningún secreto toque Git)**

- [ ] **Step 4: Actualizar `docs/brain/abierto.md` marcando Tareas 0–5 `[x] COMPLETADAS`, vincular en Obsidian (`brain.py link-obsidian`) y hacer commit + push final en `git-andres-patino`**
