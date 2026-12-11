---
tipo: leeme-ia
repo: certificacion
actualizado: 2026-12-08
---
# LEEME para IAs — certificacion (Google Cloud Generative AI Leader)

> Si eres una IA que retoma este proyecto: lee esta página, luego abre `abierto.md` para ver **exactamente en qué tarea quedamos**, y consulta `docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md` para continuar sin repetir trabajo ya hecho.

## Qué es
Plataforma web progresiva (**PWA optimizada para iPhone y Mac**) y ecosistema completo de estudio en español para aprobar la certificación **Google Cloud Certified - Generative AI Leader (`PR000309`)**. Integra el 100 % de las fuentes oficiales capturadas (Guía Oficial en español, Student Workbook, 953 diapositivas ILT, 4 handouts, 5 cursos de Google Skills, 3 mentorías y **172 preguntas verificadas en español**) con un **Motor de Diagnóstico de Debilidades (`1.1` a `4.3`)** y **6 mecánicas de neurociencia cognitiva**.

## A dónde va
- **Objetivo mayor:** Que Andrés comprenda a profundidad (no de memoria mecánica) todo el ecosistema de IA generativa de Google Cloud y apruebe con holgura (**meta ≥ 85 %**) su examen oficial.
- **Objetivo actual:** Cita confirmada el **martes 19 de enero de 2027 (Check-in 8:45 AM COT / Inicio 9:15 AM COT • Duración: 105 minutos • Idioma: `Spanish-Modern` • Reg ID: `554638420`)**. Entregar la PWA publicada en GitHub Pages (`https://git-andres-patino.github.io/genai-leader-estudio/`), instalable en su iPhone, sincronizada con su Mac y con las 16 Fichas Profundas + 172 preguntas diagnosticables.
- **Fuera de alcance / anti-objetivos:**
  - NO preguntas ni opciones en inglés (el examen se rinde en `Spanish-Modern`).
  - NO backends pesados con servidores que caduquen o requieran mantenimiento/reautenticación corporativa antes del 19 de enero.
  - NO aprendizaje pasivo ni memorización ciega de letras (`A/B/C/D`): la app debe barajar opciones y medir confianza metacognitiva.

## Cómo se decide aquí
- **Dueño y único decisor:** Andrés Patiño.
- **Desarrollo:** Modular por subagentes pequeños especializados, con commits frecuentes y checkpoints en `docs/brain/abierto.md` para tolerar cortes de tokens o cambio de agente/IA en cualquier momento.

## Personas y roles
- **Andrés Patiño:** Dueño del proyecto y candidato al examen `PR000309` (estudia desde iPhone y Mac).

## Reglas que no se negocian
- **Cuenta Git y GitHub 100 % en `git-andres-patino` (NUNCA other accounts)** — porqué: es un proyecto personal de certificación de Andrés; tanto `git config --local user.name/email` como el remoto `git-andres-patino/genai-leader-estudio` deben pertenecer exclusivamente a `git-andres-patino`.
- **100 % Español `Spanish-Modern` con taxonomía oficial `1.1`–`4.3`** — porqué: el examen fue comprado en `Spanish-Modern` y Google actualizó los nombres de productos en la guía oficial en español (nota: [[2026-12-08-arquitectura-neuro-pwa-iphone]]).
- **Aplicar los 6 Brain Hacks de neurociencia en la UX** — porqué: Andrés quiere hackear la comprensión y retención real (Hipercorrección, Pre-Test, Shuffling + Interrogación Elaborativa, Codificación Dual SVG, Duelo de Pares Confusos y Pausa Neural NIH de 15 s) (nota: [[2026-12-08-seis-hacks-neurociencia-aprendizaje]]).
- **Optimización nativa para iPhone (iOS Safari + Home Screen PWA)** — porqué: su celular es un iPhone; requiere `safe-area-inset`, inputs `≥ 16px` sin zoom accidental, Service Worker offline y sincronización iPhone ↔ Mac porque iOS aísla `localStorage` en PWAs (nota: [[2026-12-08-arquitectura-neuro-pwa-iphone]]).
- **Commits en Conventional Commits + gitmoji (`<gitmoji> <type>(<scope>): <english subject>`) y cero secretos en Git** — porqué: regla global de repositorios de Andrés.

## Glosario Crítico (`Spanish-Modern` en Examen `PR000309`)
- **`Agent Platform` / `Gemini Enterprise Agent Platform`**: Nombre actualizado de *Vertex AI* en la Guía Oficial en español.
- **`Agent Studio`**: Nombre actualizado de *Vertex AI Studio* (producción empresarial con IAM; distinto de `Google AI Studio` que es prototipado rápido gratuito).
- **`Agent Search`**: Nombre actualizado de *Vertex AI Search* (incluye *"RAG prediseñada con Agent Search"*).
- **`Gemini Enterprise`**: Nombre actualizado de *Google Agentspace* (búsqueda multimodal y portal central de agentes internos).
- **`Gemini Notebook`**: Nombre actualizado de *NotebookLM* (anclado exclusivamente en fuentes subidas por el usuario).
- **`Paquete de interacción con los clientes de Google`**: *Customer Engagement Suite* (*Agentes conversacionales / CX Agent Studio*, *Agent Assist*, *Conversational Insights* y *Centro de contacto como servicio CCaaS*).
- **`Instrucciones basadas en funciones`**: Traducción oficial en el examen de *Role prompting*.
- **`Fundamentación` / `Generación mejorada por recuperación (RAG)`**: *Grounding* / *RAG*.
- **`Top-P (muestreo de núcleo)` / `Monitoreo de las desviaciones`**: *Nucleus sampling* / *Drift monitoring*.

## Mapa de lectura
| Si vas a… | Lee |
|---|---|
| Retomar el desarrollo donde quedó la sesión anterior | `docs/brain/abierto.md` y `docs/superpowers/plans/2026-12-08-neuro-pwa-genai-leader-plan.md` |
| Entender la arquitectura, contratos JSON y UI de iPhone | `docs/superpowers/specs/2026-12-08-neuro-pwa-genai-leader-design.md` |
| Saber por qué se eligió GitHub Pages + Gist Sync + Neuro-hacks | `docs/brain/decisiones/` |
| Consultar las 172 preguntas y material oficial ya extraído | `data-sources/` y `Guia_Oficial_Slides_y_Recursos_GenAI_Leader.md` |

## Límites de este brain
Es una foto actualizada al `2026-12-08`. Verifica siempre `git log -n 5`, `docs/brain/abierto.md` y los archivos existentes en `pwa-estudio/` antes de ejecutar la siguiente tarea.
