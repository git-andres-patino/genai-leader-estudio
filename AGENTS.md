# AGENTS.md — certificacion (Google Cloud Generative AI Leader • PR000309)

Contexto para cualquier IA o agente de código que trabaje en este repo. El porqué de las decisiones, el estado exacto y dónde quedamos está en `docs/brain/`.

## Empieza aquí (Orden Obligatorio para cualquier IA)
1. `docs/brain/00-LEEME-IA.md` — objetivo (examen **19 de enero de 2027, 8:45 AM COT, `Spanish-Modern`, 105 min**), reglas duras y glosario de nuevos nombres de marca de Google Cloud en español.
2. `docs/brain/abierto.md` — **CHECKPOINT EN VIVO ("Dónde quedamos")**: qué tareas ya están terminadas y cuál sigue exactamente. **Actualiza `docs/brain/abierto.md` después de CADA tarea completada.**
3. `docs/superpowers/specs/2026-12-08-neuro-pwa-genai-leader-design.md` — plano maestro aprobado por Andrés (arquitectura iPhone PWA + Radar `1.1`–`4.3` + 6 Brain Hacks de neurociencia).
4. `docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md` — plan de implementación paso a paso por tareas aisladas para subagentes pequeños.
5. `data-sources/` — fuentes estructuradas listas en el repo (`all_172_questions.json` 100% en español, `exam_guide_spanish.md`, `study_guide_english.md`, `official_spanish_guide_data.py`) + `Guia_Oficial_Slides_y_Recursos_GenAI_Leader.md` (síntesis completa de 953 diapositivas, 5 cursos y 3 mentorías).

## Comandos
- Verificar integridad de toda la PWA y datos:
  `python3 /Users/andrespatino/Documents/certificacion/pwa-estudio/tests/verify_all.py`
- Servir PWA localmente para pruebas:
  `python3 -m http.server 8090 --directory /Users/andrespatino/Documents/certificacion/pwa-estudio`
- Regenerar índice y auditar secretos del Brain (debe devolver exit 0 siempre):
  `python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py index --repo /Users/andrespatino/Documents/certificacion`
  `python3 ~/.gemini/config/skills/repo-brain/scripts/brain.py scan --repo /Users/andrespatino/Documents/certificacion`

## Reglas duras
- **CUENTA GITHUB EXCLUSIVA (`git-andres-patino`):** Todo commit, repositorio remoto, GitHub Pages y Gist debe hacerse **ÚNICAMENTE** con la cuenta personal `git-andres-patino` (`45313826+git-andres-patino@users.noreply.github.com`). **JAMÁS** usar `andres-innovbo` ni cuentas corporativas. Antes de cualquier `gh` o `git push`, verifica `gh api user --jq .login` == `git-andres-patino` y `git config --local user.name` == `git-andres-patino`.
- **Idioma 100 % Español (`Spanish-Modern`):** Todas las 172 preguntas, opciones, explicaciones, fichas profundas y UI deben estar en español, conservando los nombres oficiales actualizados del examen (`Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Paquete de interacción con los clientes de Google`, `Instrucciones basadas en funciones`, etc.).
- **Commits Git (convención LoggiApp obligatoria):** `<emoji> <tipo>(<scope>): <subject en inglés, imperativo, sin punto final>` (ej. `✨ feat(data): map 172 spanish questions to official taxonomy`). **NUNCA** escribir el subject del commit en español.
- **Cero secretos en Git o en `docs/brain/`:** Jamás guardar tokens de GitHub, Gist tokens ni API keys en archivos rastreados. El payload de sincronización iPhone ↔ Mac viaja exclusivamente por `#sync=...` en un QR/archivo local ignorado por `.gitignore` (`sync-qr-local.html`).
- **Actualización atómica del Brain:** Al terminar cada tarea del plan, hacer commit del módulo, actualizar `docs/brain/abierto.md` indicando qué se hizo y cuál es el siguiente paso exacto, y correr `brain.py index` + `brain.py scan`.

## Dónde anotar
Decisión nueva → `docs/brain/decisiones/AAAA-MM-DD-tema.md` (plantilla en `_plantilla.md`). Avance de tarea / checkpoint / pendiente → `docs/brain/abierto.md`.
