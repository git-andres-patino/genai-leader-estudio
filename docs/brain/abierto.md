---
tipo: abierto
actualizado: 2026-12-08
---
# Abierto — Checkpoint en Vivo ("Dónde Quedamos") y Pendientes

> Foto actualizada en vivo al `2026-12-08`. **Instrucción para cualquier IA que retome el proyecto:** revisa la tabla **Checkpoint de Ejecución del Plan** abajo, verifica `git log -n 5` y continúa exactamente en la primera tarea marcada como `[ ] PENDIENTE` o `[~] EN CURSO`. Al terminar cada tarea, haz commit en `git-andres-patino`, push y actualiza esta tabla.

## 📍 Checkpoint de Ejecución del Plan (`docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md`)

| Tarea | Módulo / Entregable | Estado | Último Detalle / Qué Falta |
|---|---|---|---|
| **Tarea 0** | Brain (`docs/brain/` + `AGENTS.md`), respaldo `data-sources/`, Spec, Plan Maestro y repo remoto en `git-andres-patino` | `[x] COMPLETADA` | Estructura base versionada en cuenta personal `git-andres-patino/genai-leader-estudio`. |
| **Tarea 1** | `pwa-estudio/data/questions.json` + test de cobertura de las 172 preguntas en español (`sectionId` `S1`–`S4`, `subtopicId` `1.1`–`4.3`, `confusionPairId`, `triggerClue`, `mentalRule`) | `[x] COMPLETADA` | `172/172` preguntas validadas en los 15 subtemas oficiales (`108` en pares confusos). |
| **Tarea 2** | `pwa-estudio/data/library.json` (16 Fichas Profundas `0.0` y `1.1`–`4.3` con diagramas SVG de Codificación Dual, tablas comparativas, términos `Spanish-Modern` y Pre-Test IDs) | `[x] COMPLETADA` | `16/16` fichas profundas + diagramas SVG XML válidos + 29 reglas X→Y. |
| **Tarea 3** | `pwa-estudio/js/neuro-engine.js` y `pwa-estudio/js/sync-engine.js` (Hipercorrección 4 cuadrantes, curva espaciada 1/3/7/14d, Radar Google, Shuffling seguro y Sync iPhone ↔ Mac vía Gist) | `[x] COMPLETADA` | Verificado con `node pwa-estudio/tests/test_engines.mjs` (`PASS`). |
| **Tarea 4** | `pwa-estudio/index.html`, `css/app.css`, `js/ui-app.js`, `manifest.webmanifest`, `sw.js`, íconos Apple Touch y suite `tests/verify_all.py` | `[x] COMPLETADA` | `verify_all.py` `ALL CHECKS PASSED` (UI iOS PWA + 6 Brain Hacks + Service Worker offline). |
| **Tarea 4.5** | **Auditoría Rigurosa 1 a 1 de las 172 Preguntas** (`auditor-preguntas`, 3 lotes; resultados en `pwa-estudio/tests/audit_result_N.json`, aplicados con `pwa-estudio/scripts/apply_audit_fixes.py N`, que rechaza cualquier cambio de clave de respuesta) | `[~] EN CURSO` | **Lote 1 (S1–S25, C1–C35) y Lote 2 (C36–C89) = 114/172 AUDITADOS Y CORREGIDOS** (0 respuestas incorrectas; 23 fixes de traducción `Spanish-Modern`/explicación/taxonomía aplicados). **PENDIENTE: Lote 3 (C90–C100 y M1–M47, 58 preguntas)** — los subagentes chocaron con cuota 429 (reinicia ~23:35 COT del 8-dic... ver hora local +~4h). Para retomar: generar `tests/audit_packet_3.txt` (ver `audit_packet_3.json`, ignorado por git, se regenera con el script del brain), auditar, escribir `audit_result_3.json`, correr `python3 pwa-estudio/scripts/apply_audit_fixes.py 3` y `verify_all.py`. Luego Tarea 5. |
| **Tarea 5** | Publicación HTTPS en GitHub Pages (`git-andres-patino/genai-leader-estudio`), generación local de QR de Sync iPhone (`sync-qr-local.html` en `.gitignore`) y cierre de verificación | `[ ] PENDIENTE` | Verificar `200 OK` en la URL pública y entregar instrucciones de 1 toque para iPhone. |

## Decisiones sin cerrar
- Ninguna decisión bloqueante abierta. Todas las decisiones de arquitectura, idioma `Spanish-Modern`, cuenta `git-andres-patino` y mecánicas de neurociencia fueron aprobadas por Andrés el `2026-12-08`.

## Pendientes de trabajo
- Completar **Tareas 1 a 5** del plan en `docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md` usando subagentes pequeños y actualizando este archivo tras cada commit. Fuente: [[2026-12-08-arquitectura-neuro-pwa-iphone]], [[2026-12-08-seis-hacks-neurociencia-aprendizaje]].

## Resuelto
- `2026-12-08` Descargados PDFs oficiales de Google Cloud (`Guia_Oficial_Examen_GenAI_Leader_Espanol.pdf` y `Student Workbook`) e identificadas las traducciones exactas de `Spanish-Modern` y nuevos nombres de marca (`Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Instrucciones basadas en funciones`).
- `2026-12-08` Configurada identidad local de Git exclusivamente en `git-andres-patino` (`45313826+git-andres-patino@users.noreply.github.com`) para no mezclar jamás con `andres-innovbo`.
- `2026-12-08` Creado Plano Maestro (`docs/superpowers/specs/2026-12-08-neuro-pwa-genai-leader-design.md`) con los 6 Brain Hacks de neurociencia aprobados por Andrés.
