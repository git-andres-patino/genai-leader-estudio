---
titulo: "Arquitectura PWA en GitHub Pages para iPhone + Mac con Radar Oficial 1.1-4.3 y Sync por Gist"
fecha: 2026-12-08
estado: vigente
tags: [arquitectura, iphone, pwa, github-pages, sync, diagnostico]
---
# Arquitectura PWA en GitHub Pages para iPhone + Mac con Radar Oficial 1.1-4.3 y Sync por Gist

## Contexto
Andrés presenta el examen oficial **Google Cloud Certified - Generative AI Leader (`PR000309`)** el **martes 19 de enero de 2027 (8:45 AM COT, 105 minutos, idioma `Spanish-Modern`)**. Ya contamos con el 100 % del material oficial capturado (PDF oficial de la Guía del Examen en español, Student Workbook, 953 diapositivas ILT, 5 cursos de Google Skills, 3 mentorías y 172 preguntas traducidas al español). Necesita una plataforma súper fácil de usar desde su **iPhone** y su **Mac**, que identifique exactamente en qué temas tiene más dificultades y le permita profundizar ahí mismo en toda la documentación capturada.

## Decisión
Construir una **Progressive Web App (PWA) estática modular** en `pwa-estudio/`, publicada por HTTPS en **GitHub Pages** (`git-andres-patino/genai-leader-estudio`), con:
1. Mapeo completo de las **172 preguntas** a las **4 Secciones Oficiales (30% / 35% / 20% / 15%) y sus 15 subtemas (`1.1` a `4.3`)**.
2. **16 Fichas Profundas (`0.0` y `1.1`–`4.3`)** integradas dentro de la misma app en un *bottom-sheet* deslizable estilo iOS (`"📖 Entender a fondo"`), sin saltar a documentos externos.
3. **Sincronización automática iPhone ↔ Mac** respaldada en un **GitHub Gist privado** de la cuenta personal de Andrés, vinculado una sola vez escaneando un código QR local con payload en `#sync=...` (jamás guardado en Git), más modo offline completo con Service Worker.

Decidido y aprobado por Andrés el `2026-12-08`.

## Por qué
- En **iOS (iPhone)**, al instalar una web en la Pantalla de Inicio (*Add to Home Screen*), Safari aísla el `localStorage` respecto al navegador normal y respecto al Mac; la fusión automática por timestamp (`updatedAt` por pregunta) contra un Gist privado elimina tener que copiar códigos a mano.
- `gh` CLI ya está autenticado en el Mac con `git-andres-patino` (`repo`, `gist`, `workflow`), mientras que `gcloud` corporativo requiere reautenticación interactiva y suele restringir URLs públicas para celulares personales.
- GitHub Pages es gratuito, HTTPS nativo (requisito obligatorio de iOS para Service Workers offline) y no caduca antes del 19 de enero de 2027 (a diferencia de bases temporales de 3 días).

## Descartado
- **App ligera que salta a Google Docs para ver teoría** — descartada porque en iPhone cambiar entre una app y un Google Doc de +2,000 líneas rompe el foco cognitivo y exige buena señal.
- **Backend propio en Cloud Run + Firestore** — descartado por sobre-ingeniería para un usuario único y fricción de IAM corporativo.
- **Archivo HTML solo local en el Mac** — descartado porque no es cómodo de abrir ni sincronizar en el iPhone.

## Cómo aplicarla
- Mantener la PWA 100 % libre de pasos de compilación complejos (HTML5 + CSS moderno + Vanilla JS modular ES6 + archivos JSON estáticos) para que cualquier agente pueda editarla y verificarla en segundos.
- Respetar en CSS `env(safe-area-inset-top)` / `env(safe-area-inset-bottom)` y `font-size: 16px` mínimo en `<input>` y `<select>` para iOS Safari.
- Nunca escribir tokens en archivos dentro de `pwa-estudio/` ni `docs/`.
