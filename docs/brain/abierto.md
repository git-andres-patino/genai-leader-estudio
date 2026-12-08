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
| **Tarea 4.5** | Auditoría rigurosa 1 a 1 de las 172 preguntas (`pwa-estudio/tests/audit_result_{1,2,3}.json`, aplicadas con `pwa-estudio/scripts/apply_audit_fixes.py`) | `[x] COMPLETADA` | 172/172 auditadas: 0 claves de respuesta incorrectas; 39 fixes aplicados (traducción Spanish-Modern, enunciados sin pregunta, distractores ambiguos, taxonomía C39). **Deuda de calidad conocida:** muchos distractores de `M*` son genéricos/fuera de tema (fáciles de descartar) — mejorar si sobra tiempo. |
| **Tarea 5** | Publicación en GitHub Pages, sync iPhone↔Mac y cierre | `[~] PARCIAL` | **Publicada** (200 OK, 172 preguntas en vivo): https://git-andres-patino.github.io/genai-leader-estudio/ (rama `main`, workflow `.github/workflows/deploy-pages.yml`). **PENDIENTE:** vincular sync por Gist — requiere que Andrés cree un token fine-grained SOLO-gist (no usar el token `gh` del Mac, que tiene alcance `repo`/`workflow`); luego crear Gist privado y generar `sync-qr-local.html` (ignorado por git). Opcional: mejorar distractores débiles de `M*`. Probar la UI en iPhone real. |

## Decisiones sin cerrar
- Ninguna decisión bloqueante abierta. Todas las decisiones de arquitectura, idioma `Spanish-Modern`, cuenta `git-andres-patino` y mecánicas de neurociencia fueron aprobadas por Andrés el `2026-12-08`.

## Pendientes de trabajo
- Completar **Tareas 1 a 5** del plan en `docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md` usando subagentes pequeños y actualizando este archivo tras cada commit. Fuente: [[2026-12-08-arquitectura-neuro-pwa-iphone]], [[2026-12-08-seis-hacks-neurociencia-aprendizaje]].

## Resuelto
- `2026-12-08` Descargados PDFs oficiales de Google Cloud (`Guia_Oficial_Examen_GenAI_Leader_Espanol.pdf` y `Student Workbook`) e identificadas las traducciones exactas de `Spanish-Modern` y nuevos nombres de marca (`Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Instrucciones basadas en funciones`).
- `2026-12-08` Configurada identidad local de Git exclusivamente en `git-andres-patino` (`45313826+git-andres-patino@users.noreply.github.com`) para no mezclar jamás con `andres-innovbo`.
- `2026-12-08` Creado Plano Maestro (`docs/superpowers/specs/2026-12-08-neuro-pwa-genai-leader-design.md`) con los 6 Brain Hacks de neurociencia aprobados por Andrés.
