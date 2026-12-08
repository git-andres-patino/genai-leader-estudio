---
titulo: "Integración de 6 Mecanismos de Neurociencia del Aprendizaje (Brain Hacks) en el Motor de Estudio"
fecha: 2026-12-08
estado: vigente
tags: [neurociencia, aprendizaje, ux, memoria, hipercorreccion]
---
# Integración de 6 Mecanismos de Neurociencia del Aprendizaje (Brain Hacks) en el Motor de Estudio

## Contexto
Andrés pidió explícitamente basar la experiencia no solo en mostrar preguntas, sino en estudios científicos reales sobre el cerebro para "hackear" la comprensión profunda de todos los temas y aprobar rápido y con seguridad el 19 de enero.

## Decisión
Incorporar en el motor (`js/neuro-engine.js`), los datos (`questions.json`, `library.json`) y la interfaz (`js/ui-app.js`) **6 mecánicas neurocognitivas respaldadas por estudios revisados por pares**:
1. **Efecto de Hipercorrección y Calibración Metacognitiva (*Butterfield & Metcalfe, 2001*):** Selector rápido de 1 toque (`🎯 Estoy seguro` vs `🤔 Tengo duda`). Fallar estando seguro clasifica la pregunta como **🔴 Punto Ciego Crítico** (prioridad #1); acertar con duda la clasifica como **🟡 Falso Dominio** (impide darla por dominada por simple suerte).
2. **Efecto Pre-Test / Fracaso Productivo (*Kornell, Hays & Bjork, 2009 — UCLA*):** Opción de responder 1 pregunta-reto antes de abrir una ficha teórica nueva para activar redes semánticas y elevar ~40–50 % la codificación posterior.
3. **Interrogación Elaborativa + Barajado Anti-Memoria Mecánica (*Dunlosky et al., 2013; Chi et al.*):** Mezclar dinámicamente el orden de las opciones en cada intento (evitando memorizar *"es la C"*) y estructurar cada feedback en **🔑 Pista disparadora + ✅ Regla Feynman (1 frase) + 💡 Por qué fallan los distractores**.
4. **Codificación Dual Visual + Verbal (*Paivio, 1986; Mayer*):** Incluir en cada una de las 16 Fichas Profundas un **diagrama/mapa mental SVG** limpio junto a tablas de contraste verbal.
5. **Práctica Entrelazada Contrastiva (*Rohrer & Taylor, 2007; Bjork*):** Modo **`⚔️ Duelo de Pares Confusos`** que enfrenta productos y conceptos gemelos del examen.
6. **Micro-Consolidación Neural en Vigilia de 15 s (*Buch, Claudino & Cohen, 2021 — NIH*) + Curva Espaciada (*Cepeda et al., 2006*):** Pausa silenciosa opcional de 15 s al cerrar un Sprint para permitir el *neural replay 20x* hipocampal, e intervalos de repaso `1d → 3d → 7d → 14d`.

Decidido y aprobado por Andrés el `2026-12-08`.

## Por qué
Evita las dos causas principales de fracaso en exámenes de certificación de negocio como GenAI Leader: (1) la *ilusión de competencia* por releer apuntes o memorizar el orden de opciones del banco de práctica, y (2) la confusión bajo presión entre productos con nombres similares (*Agent Studio* vs *Google AI Studio*, *Gemini Enterprise* vs *Agent Platform* vs *Gemini Notebook*).

## Descartado
- **Popups obligatorios largos después de cada pregunta** — descartados porque generan fatiga en el iPhone; el switch `Seguro / Con duda` es de 1 toque (con `Seguro` preseleccionado) y la pausa de 15 s del NIH es al cerrar el Sprint (o descartable con 1 toque).

## Cómo aplicarla
- Verificar en `tests/verify_all.py` que las 172 preguntas tengan `triggerClue`, `mentalRule` y mapeo `1.1`–`4.3`, que las 16 fichas tengan `visualDiagramSvg` válido, y que el barajado de opciones preserve siempre la validación correcta tanto en preguntas de opción única como de selección múltiple.
