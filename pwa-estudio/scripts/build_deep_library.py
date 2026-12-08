# -*- coding: utf-8 -*-
"""Build pwa-estudio/data/library.json with 16 Deep Documentation Sheets,
Dual-Coding XML-valid SVGs, Spanish-Modern dictionary, 29-rule decision matrix,
8 case studies, 9 confusion pairs, 6-week study plan, and official checklist.
"""
import html
import json
import os
import sys
import xml.etree.ElementTree as ET

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT_DIR, "data-sources"))

from official_spanish_guide_data import (  # noqa: E402
    EXAM_META,
    OFFICIAL_GUIDE_CHECKLIST,
    REBRANDING_DICTIONARY,
    STUDY_PLAN_6_WEEKS,
)

OUTPUT_PATH = os.path.join(ROOT_DIR, "pwa-estudio", "data", "library.json")
QUESTIONS_SOURCE_PATH = os.path.join(ROOT_DIR, "data-sources", "all_172_questions.json")


def esc(text):
    return html.escape(str(text), quote=True)


def svg_wrap(inner, label="Diagrama conceptual"):
    return (
        f'<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="{esc(label)}" '
        f'style="width:100%;height:auto;display:block;font-family:system-ui,-apple-system,sans-serif">'
        f'<defs>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor" opacity="0.75"/>'
        f'</marker>'
        f'</defs>'
        f'{inner}'
        f'</svg>'
    )


def box(x, y, w, h, title, lines=None, fill="rgba(66,133,244,0.14)", stroke="#4285f4", title_color=None):
    lines = lines or []
    t_fill = title_color or stroke
    cx = x + w / 2
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>',
        f'<text x="{cx:.1f}" y="{y + 21}" text-anchor="middle" font-size="12" font-weight="700" fill="{t_fill}">{esc(title)}</text>',
    ]
    for idx, line in enumerate(lines):
        ly = y + 39 + idx * 15
        parts.append(
            f'<text x="{cx:.1f}" y="{ly}" text-anchor="middle" font-size="10.5" fill="currentColor" opacity="0.9">{esc(line)}</text>'
        )
    return "".join(parts)


def arrow(x1, y1, x2, y2, label=""):
    out = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#arr)"/>'
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 5
        out += f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" font-size="9.5" font-weight="600" fill="currentColor" opacity="0.8">{esc(label)}</text>'
    return out


def title_bar(text):
    return f'<text x="310" y="18" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" opacity="0.95">{esc(text)}</text>'


# Colors palette (legible in dark & light themes)
BLUE = ("rgba(66,133,244,0.14)", "#4285f4")
GREEN = ("rgba(52,168,83,0.14)", "#34a853")
AMBER = ("rgba(251,188,4,0.16)", "#d97706")
RED = ("rgba(234,67,53,0.14)", "#ea4335")
PURPLE = ("rgba(168,85,247,0.14)", "#9333ea")
TEAL = ("rgba(20,184,166,0.14)", "#0d9488")


def build_svgs():
    return {
        "0.0": svg_wrap(
            title_bar("PR000309 • Spanish-Modern: 105 min + Mapa de Nombres Renovados")
            + box(18, 34, 182, 82, "Cita Confirmada", ["19 Ene 2027 • Check-in 8:45", "Inicio 9:15 AM COT", "50-60 preguntas (105 min)"], *BLUE)
            + box(218, 34, 184, 82, "Regla 'Mejor Respuesta'", ["Sin penalización (contesta todo)", "Prioriza: Menor esfuerzo", "Seguridad IAM + Menor costo"], *GREEN)
            + box(420, 34, 182, 82, "Traducción Spanish-Modern", ["Prompt = Instrucción", "Role = Basadas en funciones", "Grounding = Fundamentación"], *AMBER)
            + box(18, 134, 584, 82, "Equivalencias Oficiales de Productos en el Examen", [
                "Vertex AI -> Agent Platform   |   Vertex AI Studio -> Agent Studio   |   Vertex AI Search -> Agent Search",
                "Agentspace -> Gemini Enterprise   |   NotebookLM -> Gemini Notebook   |   CCAI -> Paquete CX",
                "Data ingestion -> Transferencia de datos   |   Drift -> Monitoreo de las desviaciones",
            ], *PURPLE),
            "Mapa del examen PR000309 Spanish-Modern",
        ),
        "1.1": svg_wrap(
            title_bar("Jerarquía IA y Ciclo de Vida del Aprendizaje Automático (AA)")
            + box(18, 32, 278, 118, "Jerarquía Anidada", [
                "IA (Concepto amplio)",
                "  ⊃ Machine Learning (AA)",
                "    ⊃ Deep Learning (Redes)",
                "      ⊃ Modelos de base (Gemini/Veo)",
                "        ⊃ LLM (Lenguaje humano)",
            ], *BLUE)
            + box(314, 32, 288, 118, "3 Enfoques de AA", [
                "Supervisado: Datos etiquetados (Spam)",
                "No supervisado: Sin etiqueta (Segmentos)",
                "Por refuerzo: Recompensa/castigo (Rutas)",
                "4 Usos: Crear • Resumir • Descubrir • Automatizar",
            ], *GREEN)
            + box(18, 164, 104, 52, "1. Transferencia", ["Pub/Sub, GCS"], *TEAL)
            + arrow(122, 190, 136, 190)
            + box(136, 164, 108, 52, "2. Preparación", ["BigQuery/Dataplex"], *TEAL)
            + arrow(244, 190, 258, 190)
            + box(258, 164, 108, 52, "3. Entrenamiento", ["Agent Platform"], *AMBER)
            + arrow(366, 190, 380, 190)
            + box(380, 164, 106, 52, "4. Despliegue", ["Endpoints"], *PURPLE)
            + arrow(486, 190, 500, 190)
            + box(500, 164, 102, 52, "5. Gestión", ["MLOps/Monitor"], *RED),
            "Jerarquía de IA y 5 etapas del ciclo de vida de AA",
        ),
        "1.2": svg_wrap(
            title_bar("Datos en IA Generativa: Estructura, Etiquetado y 8 Dimensiones")
            + box(18, 34, 282, 86, "Estructurados vs. No Estructurados", [
                "Estructurados: Tablas SQL, IDs, fechas, precios",
                "No estructurados (~80%): PDFs, emails, fotos, audio",
                "Ejemplo Cymbal Cleaning: 6 estruct. vs 3 no estruct.",
            ], *BLUE)
            + box(320, 34, 282, 86, "Etiquetados vs. No Etiquetados", [
                "Etiquetados: Con categoría -> ML Supervisado",
                "No etiquetados: Crudos -> ML No Supervisado",
                "y preentrenamiento masivo de Modelos de base",
            ], *PURPLE)
            + box(18, 134, 386, 84, "8 Dimensiones de Calidad de Datos", [
                "1. Exactitud  2. Completitud  3. Representatividad  4. Consistencia",
                "5. Relevancia  6. Frescura  7. Volumen (no basta solo)  8. Validez",
                "Accesibilidad: Disponibilidad • Costo • Formato",
            ], *GREEN)
            + box(420, 134, 182, 84, "Gobierno en GCP", [
                "BigQuery: Limpieza SQL",
                "Dataplex / Universal Catalog:",
                "Gobierno unificado",
            ], *AMBER),
            "Clasificación y calidad de datos en IA generativa",
        ),
        "1.3": svg_wrap(
            title_bar("Las 5 Capas Centrales del Panorama de la IA Generativa")
            + box(40, 30, 540, 32, "5. APLICACIONES — Interfaz usuario final (Gemini app, Workspace, Notebook, Web/Móvil)", [], *BLUE)
            + box(40, 68, 540, 32, "4. AGENTES — Observan, razonan y actúan con herramientas (Conversacionales / Flujo de trabajo)", [], *PURPLE)
            + box(40, 106, 540, 32, "3. PLATAFORMA — Agent Platform: APIs, MLOps, Model Registry, Pipelines, Evaluación", [], *TEAL)
            + box(40, 144, 540, 32, "2. MODELOS — Model Garden (+160), Gemini, Gemma, Imagen, Veo, AutoML, Custom Model", [], *GREEN)
            + box(40, 182, 540, 36, "1. INFRAESTRUCTURA — AI Hypercomputer, TPUs, GPUs, Almacenamiento rápido, Red de fibra", [], *AMBER),
            "5 capas del panorama de IA generativa",
        ),
        "1.4": svg_wrap(
            title_bar("Familia de Modelos de Base de Google (y cuándo elegir cada uno)")
            + box(18, 34, 182, 94, "Gemini (Multimodal)", [
                "Pro / Flash / Flash-Lite",
                "Gemini 2.5: Thinking budget",
                "+ Thought summaries",
                "Gemini Nano: En el dispositivo",
            ], *BLUE)
            + box(218, 34, 184, 94, "Gemma (Pesos Abiertos)", [
                "Gemma 2 / CodeGemma / Pali",
                "Liviano y personalizable",
                "Despliegue local o propio",
                "No genera video ni fotos mkt",
            ], *GREEN)
            + box(420, 34, 182, 94, "Imagen (Nano Banana)", [
                "Modelo de difusión",
                "Texto -> Imagen fotorrealista",
                "Edición y campañas visuales",
                "Maquetas / productos",
            ], *PURPLE)
            + box(18, 142, 282, 76, "Veo (Texto/Imagen -> Video)", [
                "Genera videos desde texto o foto fija",
                "TRAMPA Q22: NO sirve para flujos de",
                "datos en vivo (live streams)",
            ], *RED)
            + box(320, 142, 282, 76, "Chirp + Model Garden Abierto", [
                "Chirp: Voz a texto y traducción multilingüe",
                "Model Garden: Llama, Mistral, Claude",
                "Elección: Modalidad • Contexto • Costo • Latencia",
            ], *AMBER),
            "Familia de modelos de base de Google",
        ),
        "2.1": svg_wrap(
            title_bar("Fortalezas de Google Cloud: Infraestructura, Enfoque Abierto y Edge")
            + box(18, 34, 184, 88, "AI-First & Enfoque Abierto", [
                "+160 modelos en Model Garden",
                "Soporte MCP, A2A, PyTorch",
                "Sin bloqueo (No lock-in)",
            ], *BLUE)
            + box(218, 34, 184, 88, "Infraestructura Optimizada", [
                "AI Hypercomputer",
                "TPU personalizadas + GPU",
                "Almacenamiento alto rendimiento",
            ], *AMBER)
            + box(418, 34, 184, 88, "Control y Democratización", [
                "Tus datos no entrenan públicos",
                "Sin código: AutoML, AppSheet",
                "APIs prediseñadas listas",
            ], *GREEN)
            + box(18, 136, 584, 82, "Cómputo en el Borde (Edge) vs. Nube (Cloud)", [
                "EDGE: Gemini Nano + LiteRT (Lite Runtime) -> Offline, privacidad máxima, latencia real (cirugía, Pixel)",
                "3 pasos LiteRT: 1) Convertir modelo a LiteRT  ->  2) Empaquetar en contenedor  ->  3) Monitorear",
                "CLOUD: Escala masiva (millones de consultas e-commerce, tráfico urbano) con TPUs/GPUs",
            ], *TEAL),
            "Fortalezas de Google Cloud y Edge vs Cloud",
        ),
        "2.2": svg_wrap(
            title_bar("Ofertas Prediseñadas para el Trabajo y Productividad")
            + box(18, 34, 138, 92, "Gemini App / Adv.", [
                "Rápida SIN config.",
                "Gems: Tareas/estilos",
                "en chats limpios",
                "Saved Info: Global",
            ], *BLUE)
            + box(168, 34, 144, 92, "Gemini Workspace", [
                "Panel lateral en apps",
                "Gmail, Docs, Slides",
                "Meet: Subtítulos vivo",
                "Vids y AppSheet",
            ], *GREEN)
            + box(324, 34, 138, 92, "Gemini Enterprise", [
                "Antes Agentspace",
                "Portal central interno",
                "Drive, Jira, ServiceNow",
                "Deep Research + IAM",
            ], *PURPLE)
            + box(474, 34, 128, 92, "Gemini Notebook", [
                "Antes NotebookLM",
                "Anclado SOLO en",
                "fuentes subidas",
                "Citas + Audio Overv.",
            ], *AMBER)
            + box(18, 140, 584, 78, "Los 7 Productos de Gemini for Google Cloud", [
                "1. Code Assist (IDE +20 lenguajes)   2. Cloud Assist (arquitectura/costos)   3. Gemini in BigQuery (NL -> SQL)",
                "4. Colab Enterprise (Python)   5. Databases (SQL/flota)   6. Looker (BI)   7. Security (SCC/Mandiant)",
            ], *TEAL),
            "Ofertas prediseñadas para el trabajo en Google Cloud",
        ),
        "2.3": svg_wrap(
            title_bar("Experiencia del Cliente: Búsqueda Externa y Paquete CX")
            + box(18, 34, 584, 60, "Búsqueda Externa: Agent Search (antes Vertex AI Search) + Búsqueda de Google", [
                "RAG prediseñada con Grounding • Búsqueda multimodal (foto de prenda) • Resúmenes y seguimiento",
            ], *BLUE)
            + box(18, 108, 584, 108, "Paquete de Interacción con los Clientes de Google (Customer Engagement Suite)", [
                "Base: Contact Center as a Service (CCaaS) — Omnicanal en la nube (voz, email, chat) + CRM",
            ], *PURPLE)
            + box(32, 152, 174, 54, "CX Agent Studio", ["Chatbots híbridos:", "Determinista + Generativo"], *GREEN)
            + box(222, 152, 176, 54, "Agent Assist", ["Asiste a HUMANOS", "en vivo + coaching"], *AMBER)
            + box(414, 152, 174, 54, "Conversational Insights", ["Sentimiento, temas y", "Quality AI en llamadas"], *TEAL),
            "Experiencia del cliente con Agent Search y Paquete CX",
        ),
        "2.4": svg_wrap(
            title_bar("Herramientas para Desarrolladores en Gemini Enterprise Agent Platform")
            + box(18, 34, 184, 88, "Model Garden (+160)", [
                "Propios: Gemini, Veo, Imagen",
                "Abiertos: Gemma, Llama",
                "Terceros: Claude Anthropic",
            ], *BLUE)
            + box(218, 34, 184, 88, "Model Builder", [
                "Agent Platform AutoML:",
                "Sin código (tabular/img/vid)",
                "Custom Training: Control total",
            ], *GREEN)
            + box(418, 34, 184, 88, "RAG y Búsqueda", [
                "RAG prediseñada: Agent Search",
                "APIs de RAG: Arquitectura",
                "modular personalizada",
            ], *AMBER)
            + box(18, 136, 286, 82, "Agentes Personalizados e Interoperabilidad", [
                "ADK (Agent Development Kit), LangGraph, CrewAI",
                "Protocolos abiertos: MCP (contexto) y A2A (agente-agente)",
                "Despliegue: Agent Runtime o Cloud Run",
            ], *PURPLE)
            + box(316, 136, 286, 82, "MLOps en Agent Platform", [
                "Model Registry (versiones) • Feature Store (variables)",
                "Pipelines (orquestación) • Model Evaluation",
                "Model Monitoring (detección de desviaciones / drift)",
            ], *TEAL),
            "Ecosistema de desarrollo en Agent Platform",
        ),
        "2.5": svg_wrap(
            title_bar("Herramientas para Agentes, APIs Prediseñadas y Estudio Correcto")
            + box(18, 32, 136, 86, "1. Extensiones", ["Conectan vía APIs", "a servicios externos", "(vuelos, clima, CRM)"], *BLUE)
            + box(166, 32, 136, 86, "2. Funciones", ["Acciones específicas", "reutilizables", "(ej. calcular_impuesto)"], *GREEN)
            + box(314, 32, 142, 86, "3. Almacenes datos", ["Data stores para RAG", "El LLM los CONSULTA,", "no cambia parámetros"], *AMBER)
            + box(468, 32, 134, 86, "4. Complementos", ["Plugins que agregan", "nuevas habilidades", "e integraciones"], *PURPLE)
            + box(18, 130, 286, 86, "APIs Prediseñadas y Servicios GCP", [
                "Speech-to-Text / Text-to-Speech / Translation",
                "Document Translation (conserva formato) / Document AI",
                "Cloud Vision / Video Intelligence / Natural Language",
                "Storage, Cloud Functions/Run, Apps Script, AppSheet",
            ], *TEAL)
            + box(316, 130, 286, 86, "Google AI Studio vs. Agent Studio", [
                "Google AI Studio: Gratuito, API key, prototipado rápido",
                "Agent Studio (en Agent Platform): Producción a escala",
                "empresarial con IAM, VPC-SC y claves CMEK",
            ], *RED),
            "Herramientas de agentes y Google AI Studio vs Agent Studio",
        ),
        "3.1": svg_wrap(
            title_bar("Superar Limitaciones de Modelos de Base y Supervisión Continua")
            + box(18, 34, 184, 114, "6 Limitaciones", [
                "1. Dependencia de datos",
                "2. Fecha límite conocimiento",
                "3. Sesgo (Bias)",
                "4. Equidad (Fairness)",
                "5. Alucinaciones",
                "6. Casos extremos (Edge)",
            ], *RED)
            + arrow(204, 91, 224, 91)
            + box(226, 34, 184, 114, "5 Mitigaciones Clave", [
                "• Fundamentación (Grounding)",
                "• RAG (sin reentrenar)",
                "• Ingeniería de instrucciones",
                "• Ajuste fino (Fine-tuning)",
                "• Interacción humana (HITL):",
                "  pre/post, moderación, riesgo",
            ], *GREEN)
            + arrow(412, 91, 432, 91)
            + box(434, 34, 168, 114, "Supervisión MLOps", [
                "• Model Registry (versiones)",
                "• Seguimiento KPIs",
                "• Parches de seguridad",
                "• Monitoreo desviaciones",
                "  (Model Monitoring)",
                "• Feature Store & Pipelines",
            ], *BLUE)
            + box(18, 162, 584, 52, "Distinción Clave de Examen", [
                "Fecha límite = no conoce eventos recientes  |  Alucinación = inventa datos falsos con total seguridad",
                "Fine-tuning = cuando el prompting no basta para formato/dominio específico (no para hechos cambiantes)",
            ], *AMBER),
            "Limitaciones, mitigaciones y supervisión continua",
        ),
        "3.2": svg_wrap(
            title_bar("Ingeniería de Instrucciones (Prompt Engineering) y Razonamiento")
            + box(18, 34, 282, 102, "Técnicas Base de Instrucción", [
                "Sin ejemplos (Zero-shot): Solo conocimiento previo",
                "Con un solo ejemplo (One-shot): 1 muestra",
                "Con varios ejemplos (Few-shot): 2+ muestras",
                "Basadas en funciones (Role): Estilo, tono, enfoque",
                "Encadenamiento (Chaining): Pasos en el mismo chat",
            ], *BLUE)
            + box(318, 34, 284, 102, "Técnicas Avanzadas y Razonamiento", [
                "Cadena de pensamientos (CoT): Razonamiento paso",
                "  a paso (Self-consistency, Multimodal CoT)",
                "ReAct (Reason + Act): Pensar -> Actuar con tool",
                "  -> Observar -> Responder",
                "Metaprompting: IA que redacta o mejora instrucciones",
            ], *PURPLE)
            + box(18, 150, 584, 66, "Flujos Reutilizables en Gemini", [
                "Plantillas reutilizables  •  Prompt chaining (misma sesión)  •  Saved info (preferencias globales en TODOS los chats)",
                "Gems (expertos aislados para tareas repetitivas; cada chat inicia limpio sin contaminarse)",
            ], *GREEN),
            "Técnicas de ingeniería de instrucciones y razonamiento",
        ),
        "3.3": svg_wrap(
            title_bar("Fundamentación (RAG), 3 Tipos de Datos y Parámetros de Muestreo")
            + box(18, 32, 340, 82, "Flujo RAG (3+1 Etapas sin Reentrenar)", [
                "1. Recuperar (Data stores) -> 2. Aumentar (Prompt)",
                "-> 3. Generar (Respuesta) -> 4. Iterar si falta contexto",
                "Datos: Empresariales de origen • Terceros • Mundiales",
            ], *BLUE)
            + box(370, 32, 232, 82, "3 Ofertas Oficiales en GCP", [
                "a) RAG prediseñada con Agent Search",
                "b) APIs de RAG (personalizada)",
                "c) Fundamentación en Búsqueda Google",
            ], *GREEN)
            + box(18, 128, 140, 88, "Tokens & Longitud", [
                "1 token ~ 4 chars",
                "100 tok ~ 60-80 pal.",
                "Output length: máx.",
                "tokens generados",
            ], *TEAL)
            + box(168, 128, 144, 88, "Temperatura", [
                "Controla aleatoriedad",
                "Baja (0-0.2): Exacto,",
                "Q&A, datos reales",
                "Alta: Lluvia de ideas",
            ], *AMBER)
            + box(322, 128, 144, 88, "Top-P (Núcleo)", [
                "Muestreo de núcleo:",
                "probabilidad acumulada",
                "de tokens candidatos",
                "(Top-K: K más prob.)",
            ], *PURPLE)
            + box(476, 128, 126, 88, "Seguridad", [
                "Safety settings:",
                "Filtra contenido",
                "dañino o impropio",
                "en la salida",
            ], *RED),
            "Fundamentación RAG y parámetros de muestreo",
        ),
        "4.1": svg_wrap(
            title_bar("Implementación Estratégica, Matriz Creativa y Medición de Impacto")
            + box(18, 34, 184, 96, "Top-Down + Bottom-Up", [
                "Directivos (Top-Down):",
                "Visión, ética y presupuesto",
                "Equipos (Bottom-Up):",
                "Casos reales de impacto",
            ], *BLUE)
            + box(218, 34, 184, 96, "Factores Clave", [
                "Escala • Personalización",
                "Privacidad • Latencia",
                "Conectividad • Interacción",
                "Personas • Costo • Tiempo",
            ], *AMBER)
            + box(418, 34, 184, 96, "Matriz Creativa & Costos", [
                "Priorizar: Factibilidad x Impacto",
                "Costo principal al construir:",
                "Entrenamiento del modelo",
                "Precios: Uso, susc., lic., gratis",
            ], *PURPLE)
            + box(18, 144, 348, 74, "6 Pasos para Integrar Gen AI", [
                "1. Visión clara (Champion)  2. Casos alto impacto/bajo riesgo",
                "3. Invertir en capacidades/datos  4. Gestionar el cambio",
                "5. Medir valor   6. Liderar con IA responsable",
            ], *GREEN)
            + box(378, 144, 224, 74, "3 Pasos Medición de Impacto", [
                "1. Definir métricas clave (KPIs)",
                "2. Recolectar y analizar datos",
                "3. Iterar y mejorar continuo",
            ], *TEAL),
            "Estrategia organizacional y medición de impacto",
        ),
        "4.2": svg_wrap(
            title_bar("IA Segura (Secure AI): SAIF, Ciclo de Vida y Herramientas GCP")
            + box(18, 34, 188, 96, "Amenazas a Sistemas IA", [
                "• Inyección de instrucciones",
                "• Envenenamiento de datos",
                "• Robo o extracción de modelo",
                "• Exposición de datos",
                "• Integridad del modelo",
            ], *RED)
            + box(220, 34, 192, 96, "SAIF (6 Elementos)", [
                "Secure AI Framework de Google",
                "Estándar transversal al ciclo AA",
                "Apoyado en inteligencia de",
                "amenazas: GTIG y Mandiant",
                "Seguridad por diseño en nube",
            ], *BLUE)
            + box(426, 34, 176, 96, "Controles en Google Cloud", [
                "• IAM (5 funciones acceso)",
                "• Security Command Center",
                "  (visibilidad de postura)",
                "• Supervisión de cargas",
                "• VPC-SC y cifrado CMEK",
            ], *GREEN)
            + box(18, 144, 584, 72, "Regla de Oro en Fase de Entrenamiento", [
                "Proteger los datos de entrenamiento y los parámetros del modelo contra acceso no autorizado",
                "y anonimizar/seudonimizar datos personales en preparación (SAIF ≠ IA Responsable: SAIF = ataques maliciosos)",
            ], *AMBER),
            "IA Segura y Marco SAIF en Google Cloud",
        ),
        "4.3": svg_wrap(
            title_bar("IA Responsable: Privacidad, Equidad, Explicabilidad y Cumplimiento")
            + box(18, 34, 184, 96, "Privacidad de Datos", [
                "Anonimización: Irreversible",
                "(elimina vínculo PII)",
                "Seudonimización: Reversible",
                "(sustituye por seudónimo)",
            ], *BLUE)
            + box(218, 34, 184, 96, "Sesgo y Equidad", [
                "Mitigar sesgo histórico:",
                "1) Entrenar con datos diversos",
                "2) Auditar modelo con frecuencia",
                "3) Evaluaciones de equidad",
            ], *GREEN)
            + box(418, 34, 184, 96, "Explicabilidad y HITL", [
                "Explainable AI: Explica cada",
                "decisión (RR.HH. / préstamos)",
                "Rendición de cuentas (humano)",
                "Transparencia al usuario",
            ], *PURPLE)
            + box(18, 144, 584, 72, "Objetivo Central y 4 Áreas Legales Clave", [
                "Meta de IA Responsable: Evitar daño intencional y no intencional y garantizar uso ético en todo el ciclo",
                "4 Áreas Legales: 1. Privacidad  •  2. No discriminación  •  3. Propiedad intelectual/licencias  •  4. Responsabilidad producto",
            ], *AMBER),
            "Pilares de la IA Responsable en Google Cloud",
        ),
    }


def build_topics(svgs):
    return [
        {
            "id": "0.0",
            "sectionId": "S0",
            "weightLabel": "Guía Táctica y Spanish-Modern",
            "title": "Cita PR000309, Reglas de 105 Minutos y Nombres Oficiales",
            "pretestQuestionId": "C8",
            "feynmanSummary": (
                "El examen Google Cloud Generative AI Leader no evalúa código ni matemáticas, sino criterio "
                "estratégico para elegir la solución correcta de Google Cloud ante cada escenario de negocio. "
                "Como presentas el examen en formato Spanish-Modern, dominar las traducciones oficiales nuevas "
                "(como Agent Platform, Agent Studio o Instrucciones basadas en funciones) te evita fallar preguntas fáciles por vocabulario."
            ),
            "visualDiagramSvg": svgs["0.0"],
            "keyPoints": [
                "Cita confirmada (PR000309): Martes 19 de enero de 2027 • Check-in 8:45 AM COT • Inicio 9:15 AM COT • Idioma Spanish-Modern • 105 minutos para 50 a 60 preguntas (~1.8 min por pregunta).",
                "Renombramiento oficial de productos en tu examen: Vertex AI -> Gemini Enterprise Agent Platform / Agent Platform; Vertex AI Studio -> Agent Studio; Vertex AI Search -> Agent Search; Google Agentspace -> Gemini Enterprise; NotebookLM -> Gemini Notebook; Customer Engagement Suite / CCAI -> Paquete de interacción con los clientes de Google.",
                "Traducciones clave de Spanish-Modern: Prompt -> Instrucción; Role prompting -> Instrucciones basadas en funciones; Chain-of-Thought -> Cadena de pensamientos; Prompt chaining -> Encadenamiento de instrucciones; ReAct -> Escritura de instrucciones ReAct.",
                "Traducciones de datos y MLOps: Foundation models -> Modelos de base; Data ingestion -> Transferencia de datos; Grounding -> Fundamentación; Top-P -> muestreo de núcleo; Drift monitoring -> Monitoreo de las desviaciones; HITL -> Interacción humana.",
                "Formato 'Mejor Respuesta' sin puntos negativos: nunca dejes una pregunta en blanco; ante dos opciones viables, prioriza menor esfuerzo/sin código, seguridad empresarial (IAM/SAIF), privacidad o menor costo.",
                "Preparación Pearson VUE del día anterior (18 de enero): ejecutar System Test en el mismo equipo y red Wi-Fi, documento de identidad físico vigente que coincida exactamente con tu registro (554638420), escritorio despejado sin relojes ni monitores extra."
            ],
            "comparisonTable": {
                "headers": ["Nombre anterior / Inglés", "Nombre exacto en examen Spanish-Modern", "Uso principal"],
                "rows": [
                    ["Vertex AI / Vertex AI Studio", "Agent Platform / Agent Studio", "Plataforma ML unificada y estudio de producción con IAM"],
                    ["Vertex AI Search / Agentspace", "Agent Search / Gemini Enterprise", "Motor RAG empresarial vs. portal central para empleados"],
                    ["NotebookLM / CCAI", "Gemini Notebook / Paquete de interacción con los clientes", "Investigación con fuentes subidas vs. suite CX omnicanal"],
                    ["Role prompting / Data ingestion", "Instrucciones basadas en funciones / Transferencia de datos", "Asignar persona al LLM vs. primera etapa del ciclo AA"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Vertex AI / Vertex AI Studio", "es": "Agent Platform / Agent Studio"},
                {"en": "Google Agentspace / NotebookLM", "es": "Gemini Enterprise / Gemini Notebook"},
                {"en": "Role prompting / Data ingestion", "es": "Instrucciones basadas en funciones / Transferencia de datos"},
                {"en": "Grounding / Drift monitoring", "es": "Fundamentación / Monitoreo de las desviaciones"}
            ],
            "realCases": [
                "Escenario típico del examen: mencionan 'Agent Search en Gemini Enterprise Agent Platform' — es exactamente el antiguo Vertex AI Search dentro de Vertex AI.",
                "Pregunta sobre técnicas de escritura: aparece 'instrucciones basadas en funciones' entre las opciones — corresponde a Role prompting (asignar rol/persona)."
            ],
            "examTraps": [
                "Confundir Gemini Enterprise (portal central para empleados, antes Agentspace) con Gemini Enterprise Agent Platform (plataforma técnica para construir ML, antes Vertex AI).",
                "Elegir opciones absolutas con 'garantiza 100% de precisión' o 'reemplaza por completo el juicio humano': en Google Cloud el criterio humano siempre permanece."
            ]
        },
        {
            "id": "1.1",
            "sectionId": "S1",
            "weightLabel": "Sección 1 (~30%)",
            "title": "Conceptos Básicos, Enfoques de AA, Ciclo de Vida y Usos Comerciales",
            "pretestQuestionId": "C92",
            "feynmanSummary": (
                "La IA generativa es una rama especializada del aprendizaje automático que, en lugar de limitarse a "
                "clasificar o predecir un número, crea contenido nuevo (texto, imágenes, código, audio o video). "
                "Su motor son los modelos de base, entrenados con cantidades masivas de datos para adaptarse a múltiples "
                "tareas mediante instrucciones o ajuste fino."
            ),
            "visualDiagramSvg": svgs["1.1"],
            "keyPoints": [
                "Jerarquía exacta: IA ⊃ Aprendizaje Automático (AA/ML) ⊃ Deep Learning (redes neuronales profundas) ⊃ Modelos de base (Foundation Models) ⊃ Modelos de lenguaje grandes (LLM). Todos los LLM son modelos de base, pero NO todos los modelos de base son LLM (ej. Imagen y Veo son de difusión/video).",
                "3 rasgos clave de un modelo de base: entrenado con datos masivos y diversos (generalmente no etiquetados), flexible para muchos casos de uso y adaptable a tareas específicas mediante ingeniería de instrucciones o ajuste.",
                "3 enfoques del AA y sus ejemplos en GCP: Supervisado (datos etiquetados: filtro de spam, precios de casas, mantenimiento predictivo en Agent Platform); No supervisado (sin etiquetas: segmentación de clientes, modelado de temas, detección de fraude/anomalías en BigQuery ML); Por refuerzo (recompensas/castigos: robot repartidor, NPC, recomendaciones en Agent Platform).",
                "Las 5 etapas del ciclo de vida del AA en Google Cloud: 1) Transferencia de datos (Pub/Sub streaming, Cloud Storage, Cloud SQL/Spanner), 2) Preparación (BigQuery, Dataplex), 3) Entrenamiento (Agent Platform), 4) Implementación/Despliegue (Endpoints) y 5) Administración/MLOps (Pipelines, Feature Store, Model Registry, Model Monitoring).",
                "Los 8 criterios para elegir un modelo de base: modalidad (texto/imagen/audio/video), ventana de contexto (más grande = mayor coherencia pero mayor costo computacional), seguridad, disponibilidad y confiabilidad (uptime/SLA), costo, rendimiento (precisión/velocidad), ajuste/personalización y facilidad de integración.",
                "Los 4 usos comerciales primarios: Crear (correos, imágenes, videos, código), Resumir (reportes, notas de Meet, tableros), Descubrir (búsqueda semántica, anomalías, predicción) y Automatizar (extracción de contratos, tickets CRM).",
                "Aumentación vs. Automatización: Aumentar potencia el pensamiento crítico humano (la IA entrega datos/opciones y la persona decide); Automatizar ejecuta flujos repetitivos completos manteniendo supervisión humana (HITL)."
            ],
            "comparisonTable": {
                "headers": ["Enfoque / Etapa", "Tipo de datos o herramienta GCP", "Ejemplo de negocio"],
                "rows": [
                    ["AA Supervisado", "Datos etiquetados (Agent Platform)", "Clasificar correos de soporte o mantenimiento predictivo"],
                    ["AA No Supervisado", "Datos sin etiquetas (BigQuery ML)", "Segmentación de clientes y detección de anomalías"],
                    ["AA por Refuerzo", "Interacción + recompensa/penalización", "Robot que aprende rutas óptimas de entrega en ciudad"],
                    ["Transferencia y Preparación", "Pub/Sub, Cloud Storage, BigQuery, Dataplex", "Ingesta en tiempo real y limpieza SQL antes de entrenar"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Foundation models / LLMs", "es": "Modelos de base / Modelos de lenguaje grandes"},
                {"en": "Data ingestion", "es": "Transferencia de datos"},
                {"en": "Reinforcement learning", "es": "Aprendizaje por refuerzo"},
                {"en": "Prompt engineering / Fine-tuning", "es": "Ingeniería de instrucciones / Ajuste fino"}
            ],
            "realCases": [
                "Morrisons (supermercados UK): con BigQuery + Agent Platform + Gemini lanzaron 'Product Finder' en semanas (50.000 consultas/día en Pascua 2025) usando un modelo preentrenado.",
                "Encuesta ejecutiva UK (DeepMind): los empleados que adoptan herramientas de IA generativa ahorran en promedio 122 horas al año en creación, resumen y descubrimiento."
            ],
            "examTraps": [
                "Creer que todos los modelos de base son LLM: Imagen (difusión) y Veo (video) son modelos de base multimodales/visuales, no LLM.",
                "Invertir el orden del ciclo de vida del AA: siempre inicia en Transferencia de datos -> Preparación -> Entrenamiento -> Implementación -> Administración."
            ]
        },
        {
            "id": "1.2",
            "sectionId": "S1",
            "weightLabel": "Sección 1 (~30%)",
            "title": "Datos en IA Generativa: Calidad, Accesibilidad y Tipos",
            "pretestQuestionId": "S17",
            "feynmanSummary": (
                "En proyectos de IA más del 80% del esfuerzo está en los datos, porque un modelo solo es tan bueno "
                "como la información con la que aprende. Si alimentas un modelo con datos incompletos, desactualizados "
                "o inconsistentes, aprenderá errores y producirá resultados sesgados o poco confiables."
            ),
            "visualDiagramSvg": svgs["1.2"],
            "keyPoints": [
                "Datos estructurados vs. no estructurados: los estructurados viven en tablas con filas y columnas (SQL, fechas, IDs, precios, calificaciones 1-5); los no estructurados representan ~80% del dato empresarial (imágenes, reseñas en texto libre, correos, PDFs, audio, video) y requieren técnicas avanzadas o IA generativa.",
                "Datos etiquetados vs. no etiquetados: los etiquetados poseen una marca o categoría conocida (necesarios para aprendizaje supervisado); los no etiquetados son información cruda sin etiquetas (usados en aprendizaje no supervisado y en el preentrenamiento masivo de modelos de base).",
                "Las 8 dimensiones de calidad de datos (5 del curso + 3 de mentoría): 1) Exactitud (sin errores fácticos ni etiquetas incorrectas), 2) Completitud (sin nulos o vacíos), 3) Representatividad (incluye a todos los grupos demográficos), 4) Consistencia (mismo formato/etiquetado para no confundir al modelo), 5) Relevancia, 6) Frescura, 7) Volumen y 8) Validez/Unicidad.",
                "Matiz crítico sobre el Volumen de datos: tener conjuntos masivos es útil, pero el volumen por sí solo NO garantiza buen rendimiento si los datos carecen de exactitud, relevancia o diversidad.",
                "Los 3 factores de accesibilidad de datos: Disponibilidad (superar silos, restricciones de privacidad o muros de pago), Costo (esfuerzo económico de recolectar, limpiar y almacenar) y Formato (compatibilidad utilizable para el entrenamiento).",
                "Herramientas líderes en Google Cloud para esta etapa: BigQuery sobresale en el análisis, preparación y limpieza SQL de datos antes de entrenar, mientras Dataplex / BigQuery universal catalog unifica el gobierno y los metadatos."
            ],
            "comparisonTable": {
                "headers": ["Dimensión / Tipo", "Características clave", "Ejemplo real (Cymbal Cleaning)"],
                "rows": [
                    ["Datos Estructurados", "Organizados en tablas SQL, fáciles de buscar", "ID cliente, fecha compra, costo, calificación 1-5 estrellas"],
                    ["Datos No Estructurados", "Sin esquema fijo (~80% de datos)", "Foto del producto, comentario en texto libre, cuerpo de emails"],
                    ["Datos Etiquetados", "Incluyen etiqueta/respuesta correcta", "Correos marcados como 'Facturación' o 'Soporte técnico'"],
                    ["Exactitud vs. Consistencia", "Sin errores fácticos vs. formato uniforme", "Etiquetar fechas siempre como AAAA-MM-DD sin errores"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Structured vs. Unstructured data", "es": "Datos estructurados vs. Datos no estructurados"},
                {"en": "Labeled vs. Unlabeled data", "es": "Datos etiquetados vs. Datos no etiquetados"},
                {"en": "Completeness & Consistency", "es": "Integridad/Completitud y Coherencia/Consistencia"},
                {"en": "Data governance", "es": "Administración y gobierno de datos (Dataplex / BigQuery)"}
            ],
            "realCases": [
                "Cymbal Cleaning: de 9 atributos por pedido, 6 son estructurados (calificación 1-5, ID, nombre, dirección, fecha, costo) y 3 no estructurados (imagen del producto, comentario libre, contenido de emails).",
                "Dispositivo de voz sesgado: entrenar con audios de baja calidad y poca diversidad demográfica genera discriminación por acento (falla de exactitud y representatividad)."
            ],
            "examTraps": [
                "Pensar que 'más datos = mejor modelo automáticamente': el examen evalúa el matiz de que el volumen sin calidad/relevancia no garantiza rendimiento.",
                "Confundir datos etiquetados con datos estructurados: un archivo de audio o imagen (no estructurado) puede estar etiquetado (ej. foto con etiqueta 'gato')."
            ]
        },
        {
            "id": "1.3",
            "sectionId": "S1",
            "weightLabel": "Sección 1 (~30%)",
            "title": "Las 5 Capas Centrales del Panorama de la IA Generativa",
            "pretestQuestionId": "C59",
            "feynmanSummary": (
                "Para construir cualquier solución de IA generativa, Google Cloud organiza la tecnología como un edificio "
                "de 5 pisos: abajo está la fuerza bruta del hardware (Infraestructura), encima el cerebro (Modelos), luego "
                "el taller de herramientas (Plataforma), después el trabajador autónomo (Agentes) y arriba la pantalla que usa el cliente (Aplicaciones)."
            ),
            "visualDiagramSvg": svgs["1.3"],
            "keyPoints": [
                "Capa 1 — Infraestructura: cimientos de cómputo y almacenamiento físico/nube (servidores, GPUs, TPUs de Google, AI Hypercomputer, almacenamiento de alto rendimiento y red global de fibra). Si NO usas una plataforma administrada, debes gestionar infraestructura en las 5 etapas del ciclo de desarrollo.",
                "Capa 2 — Modelos: algoritmos de base entrenados con grandes volúmenes de datos (Gemini, Gemma, Imagen, Veo, modelos abiertos y de terceros en Model Garden), además de opciones AutoML o entrenamiento personalizado.",
                "Capa 3 — Plataformas (Agent Platform / Vertex AI): puente entre modelos y agentes que simplifica la complejidad de la infraestructura y ofrece APIs, gestión de datos y herramientas MLOps (Model Registry, Pipelines, Feature Store, Evaluation, Monitoring).",
                "Capa 4 — Agentes: software autónomo que observa su entorno, razona (bucle de razonamiento) y actúa con herramientas para cumplir una meta. Incluye agentes conversacionales, de flujo de trabajo (Workflow agents: onboarding, pedidos e-commerce, logs de seguridad), creativos, de código y de datos.",
                "Capa 5 — Aplicaciones impulsadas por IA generativa: la capa visible para el usuario final (app de Gemini, Workspace con Gemini, Gemini Notebook, apps web/móviles) que consume las capacidades de los agentes y modelos.",
                "Los 3 roles organizacionales sobre el panorama: Business leaders (adoptan aplicaciones prediseñadas como Workspace), Developers (construyen agentes e integran APIs en apps) y AI practitioners (personalizan, evalúan y optimizan modelos con IA responsable)."
            ],
            "comparisonTable": {
                "headers": ["Capa", "Responsabilidad principal", "Ejemplo en Google Cloud"],
                "rows": [
                    ["5. Aplicaciones", "Interfaz directa con el usuario final", "App de Gemini, Google Workspace, Gemini Notebook"],
                    ["4. Agentes", "Razonar y ejecutar tareas con herramientas", "CX Agent Studio, agentes de onboarding o seguridad"],
                    ["3. Plataforma", "Orquestar modelos, datos, APIs y MLOps", "Gemini Enterprise Agent Platform (Registry, Pipelines)"],
                    ["2. Modelos", "Comprender y generar contenido multimodal", "Gemini, Gemma, Imagen, Veo, Model Garden"],
                    ["1. Infraestructura", "Cómputo paralelo y almacenamiento veloz", "AI Hypercomputer, TPUs, GPUs, almacenamiento alto rendimiento"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Gen AI landscape", "es": "Panorama de la IA generativa"},
                {"en": "Platform layer", "es": "Capa de plataformas (Agent Platform)"},
                {"en": "Workflow agents", "es": "Agentes de flujo de trabajo"},
                {"en": "AI practitioners", "es": "Profesionales de IA"}
            ],
            "realCases": [
                "Lector de noticias inteligente: la capa de Aplicaciones muestra la interfaz al usuario, mientras la capa de Agentes recopila noticias, filtra por preferencias y genera resúmenes personalizados.",
                "Videojuegos con NPCs realistas: la capa de Agentes dota a los personajes de diálogo dinámico y reacciones autónomas frente a las decisiones del jugador."
            ],
            "examTraps": [
                "Creer que la infraestructura solo se necesita al entrenar: sin una plataforma administrada, debes gestionar infraestructura en TODAS las etapas (preparación, entrenamiento, ajuste, implementación y administración).",
                "Confundir la capa de Agentes (lógica autónoma y herramientas) con la capa de Aplicaciones (interfaz de usuario)."
            ]
        },
        {
            "id": "1.4",
            "sectionId": "S1",
            "weightLabel": "Sección 1 (~30%)",
            "title": "Modelos de Base de Google: Gemini, Gemma, Imagen y Veo",
            "pretestQuestionId": "S22",
            "feynmanSummary": (
                "Google no usa un único modelo para todo: ofrece una familia especializada. Gemini es el cerebro multimodal "
                "principal; Gemma es su hermano ligero y de pesos abiertos para correr en entornos propios; Imagen crea "
                "fotografías a partir de texto; Veo produce videos desde texto o imágenes fijas; y Chirp domina voz y audio."
            ),
            "visualDiagramSvg": svgs["1.4"],
            "keyPoints": [
                "Gemini (multimodal nativo): comprende y genera texto, imagen, audio, video y código. Variantes por costo/latencia: Pro (razonamiento complejo), Flash (equilibrio velocidad/costo) y Flash-Lite (alto volumen/baja latencia).",
                "Gemini 2.5 (Thinking Models / Modelos de razonamiento): planifica y descompone problemas complejos antes de responder; ofrece 'thinking budget' configurable para equilibrar calidad vs. latencia/costo y 'thought summaries' para transparencia y depuración de instrucciones.",
                "Gemini Nano: versión ultracompacta optimizada para ejecutarse localmente en teléfonos y dispositivos en el borde (ej. Pixel Recorder, Call Notes) mediante AI Edge SDK y LiteRT.",
                "Gemma (pesos abiertos / open weights): familia abierta, liviana y personalizable (Gemma 2, CodeGemma, PaliGemma) ideal para despliegues locales, control de código abierto y aplicaciones especializadas de desarrolladores.",
                "Imagen (referido también como Nano Banana en los cursos): modelo de difusión texto-a-imagen para generar y editar imágenes fotorrealistas de alta calidad (campañas publicitarias, maquetas de fundas de teléfono).",
                "Veo: modelo generativo que crea contenido de video realista a partir de descripciones de texto o imágenes estáticas (ej. pitches de ventas personalizados). Solo procesa entradas estáticas, NO flujos de datos en vivo.",
                "Chirp + Model Garden abierto: Chirp realiza reconocimiento de voz (Speech-to-Text) y traducción multilingüe; Model Garden suma modelos abiertos/terceros como Llama, Mistral y Claude para evitar dependencia de proveedor."
            ],
            "comparisonTable": {
                "headers": ["Modelo", "Naturaleza", "Caso de uso ideal", "Qué NO hace"],
                "rows": [
                    ["Gemini (2.5 / Flash / Nano)", "Propietario multimodal", "Razonar texto, código, PDFs, audio, video y borde (Nano)", "No es pesos abiertos (para eso usar Gemma)"],
                    ["Gemma (Gemma 2 / CodeGemma)", "Abierto (open weights) liviano", "Despliegue local/propio y control de desarrolladores", "No genera imágenes/video de marketing"],
                    ["Imagen (Nano Banana)", "Difusión texto-a-imagen", "Fotografías de campañas o diseños personalizados", "No transcribe audio ni predice series numéricas"],
                    ["Veo", "Texto/imagen fija a video", "Pitches de ventas y piezas audiovisuales cortas", "NO visualiza flujos de datos en vivo (live streams)"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Diffusion models", "es": "Modelos de difusión (Imagen)"},
                {"en": "Open-weights model", "es": "Modelo de pesos abiertos (Gemma)"},
                {"en": "Thinking budget & summaries", "es": "Presupuesto y resúmenes de pensamiento (Gemini 2.5)"},
                {"en": "Multimodal foundation model", "es": "Modelo de base multimodal"}
            ],
            "realCases": [
                "Tienda de fundas de teléfono personalizadas: usa Imagen para generar rápidamente diseños fotorrealistas únicos a partir de descripciones de texto del cliente.",
                "Equipo de ventas B2B: utiliza Veo para crear presentaciones de video personalizadas a partir de guiones e imágenes de producto estáticas."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q22): Elegir Veo para visualizar flujos de datos en tiempo real en un tablero científico — Veo solo genera videos desde texto o imágenes estáticas, no dashboards en vivo.",
                "Confundir Gemini (modelo propietario multimodal en nube/borde) con Gemma (familia abierta y liviana para desarrolladores)."
            ]
        },
        {
            "id": "2.1",
            "sectionId": "S2",
            "weightLabel": "Sección 2 (~35%)",
            "title": "Fortalezas de Google Cloud, Infraestructura, Enfoque Abierto y Edge",
            "pretestQuestionId": "S6",
            "feynmanSummary": (
                "Google Cloud destaca por ser una empresa centrada en IA de extremo a extremo: diseña sus propios chips "
                "(TPU) e infraestructura (Hypercomputer), te deja elegir modelos propios, abiertos o de terceros sin "
                "atarte a un proveedor, protege que tus datos nunca entrenen modelos públicos y democratiza la IA con opciones sin código."
            ),
            "visualDiagramSvg": svgs["2.1"],
            "keyPoints": [
                "Enfoque centrado en IA (AI-first) y ecosistema integral: investigación continua (DeepMind) integrada directamente en productos de consumo, Workspace y servicios empresariales de Google Cloud.",
                "Enfoque abierto (Open approach) contra el vendor lock-in: acceso a +160 modelos en Model Garden (Gemini, Gemma, Llama, Mistral, Claude), compatibilidad con PyTorch/TensorFlow/LangGraph y estándares abiertos como MCP y A2A.",
                "Infraestructura optimizada para IA: AI Hypercomputer (arquitectura integrada hardware+software), TPU de diseño personalizado por Google (máxima eficiencia para cargas de IA), GPU para procesamiento paralelo general, almacenamiento de alto rendimiento (para datasets masivos) y red global de fibra.",
                "Cómputo en el Borde (Edge Computing) con LiteRT (Lite Runtime) y Gemini Nano: ejecuta modelos directamente en dispositivos o servidores locales para lograr baja latencia en tiempo real, máxima privacidad y operación sin conexión (offline).",
                "Flujo de despliegue Edge en 3 pasos dentro de Agent Platform: 1) Convertir el modelo a formato LiteRT -> 2) Empaquetar y desplegar en contenedores -> 3) Gestionar y monitorear dispositivos en el borde.",
                "Control de datos y privacidad empresarial: en Google Cloud los datos del cliente, prompts y ajustes permanecen bajo su gobierno, no se usan para entrenar modelos base públicos ni se comparten entre clientes.",
                "Democratización de la IA: herramientas sin código y de poco código (Agent Platform AutoML, AppSheet, Apps Script, APIs prediseñadas) permiten innovar incluso a empresas sin un equipo grande de ciencia de datos."
            ],
            "comparisonTable": {
                "headers": ["Escenario", "Opción recomendada", "Razón clave para el examen"],
                "rows": [
                    ["Evitar vendor lock-in", "Enfoque abierto (Model Garden + OSS + MCP/A2A)", "Flexibilidad de cambiar o combinar modelos y frameworks"],
                    ["Cirugía en vivo / app offline", "Edge Computing (Gemini Nano + LiteRT)", "Cero dependencia de internet, privacidad local y latencia mínima"],
                    ["E-commerce millones de visitas", "Nube de Google Cloud (TPU / GPU / Hypercomputer)", "Escalabilidad masiva global y alta disponibilidad"],
                    ["Equipo sin científicos de datos", "APIs prediseñadas, AutoML o AppSheet", "Democratiza el desarrollo con poco o ningún código"]
                ]
            },
            "spanishModernTerms": [
                {"en": "AI-first approach", "es": "Enfoque centrado en la IA"},
                {"en": "Open approach / Vendor lock-in", "es": "Enfoque abierto / Dependencia de proveedor"},
                {"en": "Low-code / No-code tools", "es": "Herramientas de poco código y sin código"},
                {"en": "Edge computing (LiteRT)", "es": "Cómputo en el borde (Lite Runtime)"}
            ],
            "realCases": [
                "Grabadora Pixel / Call Notes: utiliza Gemini Nano en el dispositivo para transcribir y resumir llamadas localmente sin enviar audio sensible a la nube.",
                "Empresa preocupada por quedar atada a un proveedor: elige Agent Platform por su enfoque abierto con soporte multimodelo (Llama, Claude, Gemini) y estándares abiertos."
            ],
            "examTraps": [
                "Recomendar modelos grandes en la nube cuando el caso exige operación sin conexión a internet o latencia submilisegundo en el dispositivo (ahí va Edge + Gemini Nano + LiteRT).",
                "Pensar que Google Cloud solo permite usar Gemini: su fortaleza oficial de examen es el enfoque abierto."
            ]
        },
        {
            "id": "2.2",
            "sectionId": "S2",
            "weightLabel": "Sección 2 (~35%)",
            "title": "Ofertas Prediseñadas para el Trabajo: Gemini App, Workspace, Enterprise y Notebook",
            "pretestQuestionId": "S8",
            "feynmanSummary": (
                "Para productividad inmediata Google ofrece cuatro niveles listos para usar: la app de Gemini (chat rápido), "
                "Gemini para Google Workspace (IA dentro de Gmail, Docs, Meet y Sheets), Gemini Notebook (analista "
                "anclado estrictamente a tus propios archivos) y Gemini Enterprise (el portal central de búsqueda y agentes internos de toda la compañía)."
            ),
            "visualDiagramSvg": svgs["2.2"],
            "keyPoints": [
                "App de Gemini y Gemini Advanced: chatbot listo al instante para lluvia de ideas, borradores y resúmenes SIN configuración adicional. Gemini Advanced suma protecciones empresariales, Gems (asistentes personalizados cuya conversación inicia limpia con un rol/estilo fijo) y Saved info (preferencias globales que aplican a TODAS tus conversaciones).",
                "Gemini para Google Workspace: integrado en el Panel lateral (resume Drive/Gmail sin cambiar de pestaña), Gmail (redacta respuestas), Docs ('Help me write', ajusta tono), Slides (genera imágenes), Sheets (crea fórmulas y organiza tablas), Meet (subtítulos traducidos en vivo identificando al hablante y actas automáticas), Google Vids (borradores de video) y AppSheet (apps sin código).",
                "Gemini Enterprise (antes Google Agentspace): portal centralizado para que los empleados busquen información multimodal y usen agentes personalizados conectados a todos los sistemas internos dispersos (Drive, Jira, ServiceNow, Confluence, ventas, inventario), incluyendo Deep Research.",
                "Gemini Notebook / API de Gemini Notebook (antes NotebookLM / Enterprise): asistente de investigación anclado EXCLUSIVAMENTE en los documentos subidos por el usuario (no busca en internet abierto); genera resúmenes con citas en línea, guías, quizzes, mapas mentales y Audio Overviews (versión estándar: ~50 consultas/día y 3 resúmenes de audio/día; Enterprise añade IAM y cumplimiento).",
                "Los 7 productos de Gemini for Google Cloud: 1) Gemini Code Assist (IDE +20 lenguajes), 2) Gemini Cloud Assist (diseño/operación/costos), 3) Gemini in BigQuery (lenguaje natural a SQL), 4) Gemini in Colab Enterprise (Python en notebooks), 5) Gemini in Databases, 6) Gemini in Looker (BI) y 7) Gemini in Security (SCC y Mandiant).",
                "Seguridad empresarial en Workspace y Gemini for Google Cloud: tus documentos, prompts y código nunca se usan para entrenar los modelos base públicos de Google."
            ],
            "comparisonTable": {
                "headers": ["Producto", "Cuándo elegirlo en el examen", "Dato clave / Límite"],
                "rows": [
                    ["App de Gemini", "Lluvia de ideas o eslóganes al instante SIN configuración previa", "Sample Q25: más rápida que crear un Gem"],
                    ["Gems vs. Saved Info", "Gem = tarea repetitiva aislada; Saved Info = contexto en todos los chats", "Cada chat de Gem arranca limpio"],
                    ["Gemini Notebook", "Analizar varios PDFs/reportes propios con citas exactas y Audio Overview", "Anclado SOLO en las fuentes subidas"],
                    ["Gemini Enterprise", "Empleados buscan datos dispersos entre Drive, Jira, CRM, inventario", "Antes llamado Google Agentspace"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Google Agentspace", "es": "Gemini Enterprise"},
                {"en": "NotebookLM / Enterprise", "es": "Gemini Notebook / API de Gemini Notebook"},
                {"en": "Gems & Saved info", "es": "Gems e Información guardada"},
                {"en": "Live translated captions", "es": "Subtítulos traducidos en vivo (Meet)"}
            ],
            "realCases": [
                "Understood.org (ONG educativa): utiliza Gemini en Google Workspace para perfilar donantes y detectar tendencias, ahorrando ~10 horas por investigación y ~2 horas diarias en alianzas.",
                "Cymbal Retail: usa Gemini en BigQuery con Function Calling para que el equipo de marketing consulte datos en lenguaje natural sin esperar a analistas SQL."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q8 y Q15): Para buscar información interna dispersa en múltiples sistemas (ventas, inventario, Jira, Drive) elige Gemini Enterprise, NO Workspace (solo suite Office) ni Agent Platform (construir modelos).",
                "TRAMPA OFICIAL (Sample Q25): Si el enunciado pide rapidez 'sin configuración adicional', elige Gemini app y NO Gems."
            ]
        },
        {
            "id": "2.3",
            "sectionId": "S2",
            "weightLabel": "Sección 2 (~35%)",
            "title": "Experiencia del Cliente: Agent Search y Paquete de Interacción (CX)",
            "pretestQuestionId": "S14",
            "feynmanSummary": (
                "Para atender a clientes externos, Google Cloud divide sus herramientas en dos grandes pilares: "
                "Agent Search potencia la búsqueda inteligente en tu sitio web o catálogo (incluso por fotografía), "
                "mientras el Paquete de interacción con los clientes (CX) unifica tu centro de contacto en la nube con bots híbridos, asistencia a humanos y analítica."
            ),
            "visualDiagramSvg": svgs["2.3"],
            "keyPoints": [
                "Agent Search (en Gemini Enterprise Agent Platform, antes Vertex AI Search): motor de búsqueda externa y recomendaciones empresariales con RAG prediseñada y Grounding para mitigar alucinaciones, resúmenes de búsqueda, preguntas de seguimiento y verticales para comercio, medios, salud y documentos.",
                "Búsqueda multimodal externa en Agent Search: permite buscar en catálogos no solo por texto, sino subiendo imágenes o por voz (ej. tienda de ropa online).",
                "Fundamentación en la Búsqueda de Google: conecta experiencias externas o respuestas de IA directamente con información pública actualizada de Google Search.",
                "Paquete de interacción con los clientes de Google (Google Customer Engagement Suite): construido sobre Centro de contacto como servicio (CCaaS), una solución nativa en la nube omnicanal (voz, email, chat web) integrada con CRM.",
                "Los 3 módulos estrella del Paquete CX: 1) Agentes conversacionales (CX Agent Studio) con enfoque HÍBRIDO (combina flujos deterministas estrictos para pagos/políticas con fluidez generativa de LLM); 2) Agent Assist (apoya a agentes HUMANOS en vivo con respuestas sugeridas, coaching y resúmenes).",
                "Conversational Insights (CX Insights) y Quality AI: analizan miles de conversaciones pasadas (de bots y operadores humanos) para descubrir sentimiento del cliente, temas recurrentes, causa raíz de contactos y oportunidades de coaching."
            ],
            "comparisonTable": {
                "headers": ["Necesidad del cliente externo", "Solución oficial de Google Cloud", "Valor principal"],
                "rows": [
                    ["Soporte fragmentado (voz, email, chat)", "Centro de contacto como servicio (CCaaS)", "Plataforma omnicanal unificada e integrada con CRM"],
                    ["Chatbot seguro y natural a la vez", "CX Agent Studio (Enfoque Híbrido)", "Control determinista en reglas + fluidez LLM"],
                    ["Aumentar productividad de operadores", "Agent Assist", "Sugerencias en tiempo real y resumen post-llamada"],
                    ["Buscar en catálogo con foto o texto", "Agent Search (Búsqueda multimodal)", "RAG prediseñada con Grounding sin alucinaciones"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Customer Engagement Suite", "es": "Paquete de interacción con los clientes de Google"},
                {"en": "Contact Center as a Service (CCaaS)", "es": "Centro de contacto como servicio de Google Cloud"},
                {"en": "Vertex AI Search", "es": "Agent Search"},
                {"en": "Hybrid conversational agents", "es": "Agentes conversacionales híbridos (determinista + generativo)"}
            ],
            "realCases": [
                "Cymbal Taxes: enfrentó picos masivos de consultas en temporada de impuestos con CX Agent Studio / CCaaS, logrando +15 puntos en NPS, -20% en llamadas telefónicas y -30% en correos de soporte.",
                "Tienda de ropa online: implementó búsqueda multimodal por imagen con Agent Search para que compradores encuentren prendas subiendo una foto."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q14): Cuando el problema es soporte fragmentado entre teléfono, correo y chat web buscando unificación omnicanal, elige CCaaS y NO Agent Platform ni Agent Search.",
                "Confundir Agent Assist (aumentación para apoyar a un agente HUMANO en vivo) con CX Agent Studio (chatbot automatizado frente al cliente)."
            ]
        },
        {
            "id": "2.4",
            "sectionId": "S2",
            "weightLabel": "Sección 2 (~35%)",
            "title": "Herramientas para Desarrolladores: Agent Platform, AutoML, RAG y MLOps",
            "pretestQuestionId": "S9",
            "feynmanSummary": (
                "Cuando una empresa no quiere solo usar aplicaciones listas, sino construir, entrenar y operar sus propios "
                "modelos y agentes de IA en producción, su taller central es Gemini Enterprise Agent Platform (antes Vertex AI). "
                "Allí conviven un catálogo de +160 modelos, herramientas sin código (AutoML), RAG prediseñada o por APIs y todo el control MLOps."
            ),
            "visualDiagramSvg": svgs["2.4"],
            "keyPoints": [
                "Gemini Enterprise Agent Platform / Agent Platform (antes Vertex AI): plataforma unificada de ML e IA generativa para unificar equipos dispersos y gestionar todo el ciclo desde datos hasta monitoreo en producción.",
                "Model Garden: catálogo central con +160 modelos listos para descubrir y desplegar: propios de Google (Gemini, Imagen, Veo, Chirp), APIs preentrenadas, modelos abiertos (Gemma, Llama, Mistral) y de terceros (Claude de Anthropic).",
                "Model Builder — Agent Platform AutoML vs. Custom Training: AutoML permite a equipos con poca experiencia en ML entrenar modelos personalizados (imágenes, video, tabular) con mínimo código; Custom Training da control total de arquitectura a investigadores expertos (ej. plegamiento de proteínas).",
                "Las 2 ofertas de RAG para desarrolladores: 1) RAG prediseñada con Agent Search (rápida, con búsqueda, resúmenes y anclaje listo); 2) APIs de RAG (para construir arquitecturas de recuperación personalizadas con control granular).",
                "Creación e interoperabilidad de agentes personalizados: desarrollo con código mediante ADK (Agent Development Kit) y frameworks abiertos (LangGraph, AG2, CrewAI), protocolos abiertos MCP (Model Context Protocol, conecta herramientas/contexto) y A2A (Agent2Agent, colaboración entre agentes en sistemas multiagente), desplegables en Agent Runtime o Cloud Run.",
                "Herramientas MLOps de Agent Platform: Model Registry (versionado y experimentos), Feature Store (reutilización de variables), Pipelines / Workflow orchestration (automatización del flujo), Model Evaluation y Model Monitoring (alertas de caída y drift)."
            ],
            "comparisonTable": {
                "headers": ["Componente de Agent Platform", "Perfil de usuario / Necesidad", "Alternativa a evitar"],
                "rows": [
                    ["Agent Platform AutoML", "Equipo con poca experiencia ML, datos propios tabulares/imagen", "Custom Training (exige código experto)"],
                    ["Custom Model Training", "Investigador IA que requiere control total de arquitectura", "AutoML (demasiado abstracto para I+D de frontera)"],
                    ["Model Garden", "Elegir entre +160 modelos propios, OSS y de terceros", "Entrenar desde cero cuando ya existe modelo listo"],
                    ["Agent Search vs. APIs de RAG", "RAG llave en mano vs. pipeline RAG personalizado por API", "Reentrenamiento completo solo por datos cambiantes"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Vertex AI", "es": "Gemini Enterprise Agent Platform / Agent Platform"},
                {"en": "Vertex AI AutoML", "es": "Agent Platform AutoML"},
                {"en": "Turnkey RAG with Vertex AI Search", "es": "RAG prediseñada con Agent Search"},
                {"en": "MCP & A2A protocols", "es": "Protocolo de contexto de modelo (MCP) y Agente a Agente (A2A)"}
            ],
            "realCases": [
                "Empresa tecnológica con equipos aislados duplicando scripts y herramientas: consolida todo su flujo de desarrollo, despliegue y monitoreo bajo Gemini Enterprise Agent Platform.",
                "E-commerce con catálogo cambiante y documentación extensa: combina Agent Search para RAG prediseñada y Agent Platform Model Registry para versionar sus despliegues."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q9): Confundir Gemini Enterprise (portal de productividad/búsqueda para empleados) con Gemini Enterprise Agent Platform (plataforma para que equipos técnicos desarrollen y desplieguen modelos).",
                "Elegir Custom Training cuando el escenario aclara explícitamente que el equipo tiene poca experiencia en programación o ML (ahí siempre gana AutoML)."
            ]
        },
        {
            "id": "2.5",
            "sectionId": "S2",
            "weightLabel": "Sección 2 (~35%)",
            "title": "Herramientas de Agentes, APIs Prediseñadas y Agent Studio vs. AI Studio",
            "pretestQuestionId": "C77",
            "feynmanSummary": (
                "Un modelo de lenguaje aislado solo genera texto; se convierte en agente cuando le das un bucle de "
                "razonamiento y herramientas para tocar el mundo real (Extensiones, Funciones, Almacenes de datos y "
                "Complementos). Además, debes saber cuándo experimentar rápido en Google AI Studio y cuándo pasar a producción segura en Agent Studio."
            ),
            "visualDiagramSvg": svgs["2.5"],
            "keyPoints": [
                "Los 3 componentes de un agente: 1) Modelo (cerebro), 2) Bucle de razonamiento (observa, interpreta, razona, actúa) y 3) Herramientas (interacción con el entorno).",
                "Las 4 herramientas oficiales para agentes: 1) Extensiones (conectan con servicios externos vía APIs, ej. consultar vuelos o clima); 2) Funciones (definen acciones o tareas específicas reutilizables / function calling); 3) Almacenes de datos / Data stores (acceso a información estructurada/no estructurada para RAG); 4) Complementos / Plugins (agregan nuevas habilidades e integraciones).",
                "Regla de oro sobre Data stores en RAG: el LLM CONSULTA los almacenes de datos en tiempo de respuesta para enriquecer el contexto, NUNCA para modificar ni expandir permanentemente sus parámetros.",
                "APIs de IA prediseñadas de Google Cloud (sin entrenar modelos): Speech-to-Text (audio/video a texto), Text-to-Speech (voz natural), Translation (texto/web/audio), Document Translation (traduce conservando el diseño original), Document AI (extrae datos y resume formularios/facturas), Cloud Vision (objetos, OCR, rostros, moderación), Video Intelligence (analiza escenas en video) y Natural Language (sentimiento, entidades y clasificación).",
                "Servicios de soporte y bajo código para construir desde agentes: Cloud Storage, bases de datos (Cloud SQL/Spanner), Cloud Functions / Cloud Run (ejecución serverless), Apps Script y AppSheet (sin/poco código).",
                "Google AI Studio vs. Agent Studio (antes Vertex AI Studio): Google AI Studio es gratuito con cuenta Google y API key, ideal para principiantes y prototipado rápido; Agent Studio pertenece a Agent Platform y es para profesionales y producción empresarial a escala con IAM, VPC Service Controls y claves CMEK."
            ],
            "comparisonTable": {
                "headers": ["Herramienta / Estudio", "Función exacta", "Ejemplo práctico"],
                "rows": [
                    ["Extensiones vs. Funciones", "Conectar APIs externas vs. definir acciones específicas", "API de aerolínea vs. función calculate_tax()"],
                    ["Almacenes de datos vs. Complementos", "Acceso a conocimiento vs. nuevas habilidades/integraciones", "Manual PDF en RAG vs. plugin de pagos/calendario"],
                    ["Document AI vs. Document Translation", "Extraer datos/resumir vs. traducir manteniendo maquetación", "Procesar facturas vs. traducir contrato preservando tablas"],
                    ["Google AI Studio vs. Agent Studio", "Prototipado rápido gratuito vs. producción empresarial IAM", "Aficionado probando prompts vs. app corporativa escalable"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Vertex AI Studio", "es": "Agent Studio"},
                {"en": "Data stores / Plugins", "es": "Almacenes de datos / Complementos"},
                {"en": "Pre-trained AI APIs", "es": "APIs de IA prediseñadas"},
                {"en": "Reasoning loop", "es": "Bucle de razonamiento"}
            ],
            "realCases": [
                "Agente de calendario corporativo: usa Data stores para consultar disponibilidad/políticas, Extensiones para conectar con el calendario externo y Funciones para crear la invitación.",
                "Aficionado creando un prototipo en navegador vs. equipo corporativo desplegando con IAM y auditoría: el primero usa Google AI Studio; el segundo, Agent Studio."
            ],
            "examTraps": [
                "Confundir qué hace un LLM con los Data stores en RAG: siempre los consulta dinámicamente, jamás expande sus pesos internos.",
                "Elegir Document Translation cuando necesitan extraer campos estructurados de facturas/PDFs (eso es Document AI), o viceversa."
            ]
        },
        {
            "id": "3.1",
            "sectionId": "S3",
            "weightLabel": "Sección 3 (~20%)",
            "title": "Superar Limitaciones de Modelos de Base y Supervisión Continua",
            "pretestQuestionId": "S11",
            "feynmanSummary": (
                "Incluso el mejor modelo de base tiene puntos ciegos: su conocimiento se congela en una fecha límite, "
                "puede inventar datos con total seguridad (alucinaciones) y falla en casos raros. Por eso combinamos "
                "fundamentación, RAG, instrucciones, ajuste fino y revisión humana (HITL), vigilando continuamente el rendimiento en producción."
            ),
            "visualDiagramSvg": svgs["3.1"],
            "keyPoints": [
                "Las 6 limitaciones comunes de los modelos de base: 1) Dependencia de datos (si el entrenamiento es pobre o sesgado, la salida también), 2) Fecha límite de conocimiento (knowledge cutoff: desconoce hechos posteriores al entrenamiento), 3) Sesgo (amplifica prejuicios del dataset), 4) Equidad, 5) Alucinaciones (inventa cifras o citas falsas plausibles) y 6) Casos extremos (edge cases atípicos).",
                "Las 5 prácticas recomendadas para mitigar limitaciones: 1) Fundamentación (conectar a fuentes verificables), 2) RAG (recuperar datos sin reentrenar), 3) Ingeniería de instrucciones (la más rápida sin tocar pesos), 4) Ajuste fino / Fine-tuning (reentrenar sobre dataset propio cuando el prompting no basta para un formato/dominio específico) y 5) Interacción humana (HITL).",
                "Los 5 usos clave de Interacción humana (HITL): moderación contextual de contenido, aplicaciones sensibles (salud/finanzas), revisión pre-generación (antes de lanzar), revisión post-generación (retroalimentación continua) y decisiones de alto riesgo.",
                "Supervisión y evaluación continua en Google Cloud: actualizaciones automáticas de modelos, seguimiento de indicadores clave de rendimiento (KPIs), parches y actualizaciones de seguridad, control de versiones con Model Registry y automatización con Agent Platform Pipelines.",
                "Monitoreo de las desviaciones (Drift monitoring): Model Monitoring detecta cuando la precisión del modelo en producción cae porque los datos reales cambiaron frente a los de entrenamiento.",
                "Agent Platform Feature Store: almacén centralizado que gestiona, comparte y mantiene consistentes las variables (features) usadas entre entrenamiento y predicción."
            ],
            "comparisonTable": {
                "headers": ["Limitación / Riesgo", "Síntoma típico en el examen", "Remedio principal recomendado"],
                "rows": [
                    ["Fecha límite de conocimiento", "No conoce un producto lanzado la semana pasada", "RAG / Fundamentación con fuentes actualizadas"],
                    ["Alucinación", "Inventa ingresos trimestrales o comunicados inexistentes", "Fundamentación + citas verificables + temperatura baja"],
                    ["Formato o jerga muy específica", "El prompting no logra consistencia en dominio médico/legal", "Ajuste fino (Fine-tuning) con ejemplos propios"],
                    ["Caída de precisión con el tiempo", "El modelo funcionaba bien hace 6 meses y hoy falla más", "Model Monitoring (Monitoreo de las desviaciones)"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Knowledge cutoff / Edge cases", "es": "Fecha límite de conocimiento / Casos extremos"},
                {"en": "Human-in-the-loop (HITL)", "es": "Interacción humana (HITL)"},
                {"en": "Drift monitoring", "es": "Monitoreo de las desviaciones"},
                {"en": "Fine-tuning", "es": "Ajuste fino"}
            ],
            "realCases": [
                "Warner Bros. Discovery ('Caption AI'): combinó Vertex AI con revisión humana (HITL) para subtitular programas, reduciendo 50% en costos y 80% en tiempo (de ~4 horas a menos de 1 hora).",
                "Analista financiero consulta ingresos del trimestre recién cerrado y el LLM inventa cifras convincentes: caso clásico de alucinación mitigado con Fundamentación/RAG."
            ],
            "examTraps": [
                "Confundir 'Fecha límite de conocimiento' (el modelo no sabe algo nuevo porque ocurrió tras su entrenamiento) con 'Alucinación' (el modelo inventa un dato falso con total confianza).",
                "Recomendar Fine-tuning para inyectar datos que cambian a diario (precios, inventario, noticias): para conocimiento dinámico siempre se usa RAG / Fundamentación, NO ajuste fino."
            ]
        },
        {
            "id": "3.2",
            "sectionId": "S3",
            "weightLabel": "Sección 3 (~20%)",
            "title": "Ingeniería de Instrucciones: Técnicas Base, Cadena de Pensamientos y ReAct",
            "pretestQuestionId": "M38",
            "feynmanSummary": (
                "La ingeniería de instrucciones es el arte de hablarle con precisión a un modelo de lenguaje para obtener "
                "el resultado exacto sin modificar el modelo. Puedes pedirle algo directo (sin ejemplos), darle muestras "
                "(uno o varios ejemplos), asignarle un rol profesional o enseñarle a razonar paso a paso y usar herramientas antes de responder."
            ),
            "visualDiagramSvg": svgs["3.2"],
            "keyPoints": [
                "Ingeniería de instrucciones (Prompt engineering): técnica de menor esfuerzo para optimizar respuestas de LLM diseñando contexto, formato y restricciones claras.",
                "Sin ejemplos (Zero-shot): pedir la tarea directamente confiando solo en el conocimiento previo del modelo. Con un solo ejemplo (One-shot): incluir 1 muestra de entrada/salida. Con varios ejemplos (Few-shot): dar múltiples ejemplos para fijar patrón o formato complejo.",
                "Instrucciones basadas en funciones (Role prompting): asignar una persona o rol experto ('Actúa como asesor financiero...') para moldear específicamente el estilo, el tono y el enfoque de la respuesta.",
                "Encadenamiento de instrucciones (Prompt chaining): dividir una tarea compleja en pasos secuenciales dentro de la misma conversación manteniendo el contexto acumulado.",
                "Cadena de pensamientos (Chain-of-Thought / CoT): guiar al modelo mediante ejemplos con pasos intermedios de razonamiento lógico antes de dar la respuesta final (variantes: Self-consistency, Active prompting, Multimodal CoT).",
                "Escritura de instrucciones ReAct (Reason + Act): permite al LLM razonar en voz alta y ejecutar acciones reales con herramientas externas en un bucle Pensar -> Actuar -> Observar -> Responder.",
                "Metaprompting y flujos productivos: usar el modelo para generar o mejorar otras instrucciones; reutilizar plantillas, usar Saved info (preferencias globales en todos los chats) o Gems (instrucciones aisladas por tarea/estilo)."
            ],
            "comparisonTable": {
                "headers": ["Técnica (Spanish-Modern)", "Qué incluyes en la instrucción", "Cuándo conviene usarla"],
                "rows": [
                    ["Sin ejemplos / Con varios ejemplos", "0 ejemplos vs. 2-5 ejemplos modelo", "Tareas simples rápidas vs. formato/tono estricto"],
                    ["Instrucciones basadas en funciones", "Persona o rol ('Actúa como tutor...')", "Controlar estilo, tono y enfoque de respuesta"],
                    ["Encadenamiento de instrucciones", "Subtareas secuenciales en el mismo chat", "Construir un plan por fases refinando el contexto"],
                    ["Cadena de pensamientos vs. ReAct", "Pasos lógicos internos vs. razonar + usar APIs", "Matemática/lógica pura vs. consultar datos externos"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Prompt engineering", "es": "Ingeniería de instrucciones"},
                {"en": "Zero-shot / One-shot / Few-shot", "es": "Sin ejemplos / Con un solo ejemplo / Con varios ejemplos"},
                {"en": "Role prompting", "es": "Instrucciones basadas en funciones"},
                {"en": "Chain-of-Thought (CoT) / ReAct", "es": "Cadena de pensamientos / Escritura de instrucciones ReAct"}
            ],
            "realCases": [
                "App de aprendizaje de idiomas con tutor amigable: aplica instrucciones basadas en funciones (Role prompting) para mantener un tono paciente y pedagógico.",
                "Agente de soporte que revisa el pedido del cliente en el CRM y decide si procede reembolso: utiliza ReAct (razona qué consultar, llama la API del pedido, observa el estado y responde)."
            ],
            "examTraps": [
                "¡ALERTA SPANISH-MODERN! En el examen en español, 'Role prompting' NO aparece como 'prompting por rol', sino como 'Instrucciones basadas en funciones'.",
                "Confundir Cadena de pensamientos (razonamiento interno paso a paso) con ReAct (razonar Y ejecutar acciones en el entorno externo con herramientas)."
            ]
        },
        {
            "id": "3.3",
            "sectionId": "S3",
            "weightLabel": "Sección 3 (~20%)",
            "title": "Fundamentación, RAG en Google Cloud y Parámetros de Muestreo",
            "pretestQuestionId": "S10",
            "feynmanSummary": (
                "La fundamentación consiste en atar las respuestas del modelo a hechos reales y verificables para frenar "
                "las alucinaciones, y RAG es la técnica estrella para lograrlo consultando documentos al vuelo sin reentrenar. "
                "Además, con los parámetros de muestreo (temperatura, Top-P, longitud y seguridad) ajustas qué tan creativo o estricto responde el modelo."
            ),
            "visualDiagramSvg": svgs["3.3"],
            "keyPoints": [
                "Fundamentación (Grounding) vs. RAG: Grounding es el objetivo de conectar la salida a fuentes verificables; RAG (Generación mejorada por recuperación) es el método de 3+1 etapas: 1) Recuperar documentos desde almacenes de datos, 2) Aumentar la instrucción con ese contexto, 3) Generar la respuesta y 4) Iterar si hace falta.",
                "3 tipos de datos de fundamentación en la Sección 3.3: Datos empresariales de origen (first-party data: políticas, catálogos y bases internas), Datos de terceros (third-party data: proveedores/licencias externas) y Datos mundiales (world data: información pública en la web).",
                "Las 3 ofertas oficiales de fundamentación en Google Cloud: a) RAG prediseñada con Agent Search (llave en mano), b) APIs de RAG (arquitectura flexible a medida) y c) Fundamentación en la Búsqueda de Google (datos web actualizados).",
                "Recuento de tokens y Longitud del resultado: 1 token equivale a ~4 caracteres (100 tokens ≈ 60-80 palabras); la longitud del resultado fija el límite máximo de tokens generados.",
                "Temperatura: controla el grado de aleatoriedad o 'creatividad' al elegir la siguiente palabra (baja para datos exactos, Q&A y SQL; alta para lluvia de ideas y redacción creativa).",
                "Top-P (muestreo de núcleo) y Top-K: Top-P restringe la selección a los tokens más probables cuya probabilidad acumulada alcance el umbral P; junto con Temperatura controla diversidad vs. precisión.",
                "Parámetros de configuración de seguridad (Safety settings): filtros ajustables para bloquear contenido dañino, discurso de odio o respuestas inapropiadas en la salida."
            ],
            "comparisonTable": {
                "headers": ["Concepto / Parámetro", "Qué controla exactamente", "Configuración recomendada"],
                "rows": [
                    ["Datos origen vs. terceros vs. mundiales", "Fuente con la que anclas al LLM", "Internos (políticas) vs. proveedor vs. web pública"],
                    ["Temperatura", "Aleatoriedad / creatividad de palabras", "Baja (0–0.2) en soporte/SQL; alta en brainstorming"],
                    ["Top-P (muestreo de núcleo)", "Masa de probabilidad acumulada de tokens", "Ajustar junto a temperatura para acotar diversidad"],
                    ["Configuración de seguridad", "Umbrales de filtrado de contenido nocivo", "Activar estricta en apps públicas y atención al cliente"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Grounding / RAG", "es": "Fundamentación / Generación mejorada por recuperación (RAG)"},
                {"en": "First-party / Third-party / World data", "es": "Datos empresariales de origen / Datos de terceros / Datos mundiales"},
                {"en": "Top-P (nucleus sampling)", "es": "Top-P (muestreo de núcleo)"},
                {"en": "Safety settings / Token count", "es": "Parámetros de configuración de seguridad / Recuento de tokens"}
            ],
            "realCases": [
                "Chatbot de empresa de software que desconoce funciones lanzadas la semana pasada: se resuelve con RAG sobre la documentación oficial más reciente, sin costo ni demora de reentrenamiento.",
                "Asistente legal de políticas internas: usa Temperatura baja (~0.1), Fundamentación con datos empresariales de origen en Agent Search y citas verificables."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q10 y Q12): Cuando piden actualizar conocimiento sin reentrenar o responder políticas internas oficiales, elige RAG / Fundamentación, nunca reentrenamiento ni subida de temperatura.",
                "Subir la temperatura esperando mayor exactitud factual: subir la temperatura aumenta la creatividad y el riesgo de alucinaciones; para exactitud debes BAJAR la temperatura."
            ]
        },
        {
            "id": "4.1",
            "sectionId": "S4",
            "weightLabel": "Sección 4 (~15%)",
            "title": "Estrategias Comerciales, Integración Organizacional, Costos y ROI",
            "pretestQuestionId": "C6",
            "feynmanSummary": (
                "Adoptar IA generativa con éxito exige empezar por el problema de negocio y no por la moda tecnológica. "
                "La estrategia ganadora combina dirección ejecutiva (Top-Down) con ideas reales de los equipos diarios "
                "(Bottom-Up), priorizando casos de alto impacto y bajo riesgo y midiendo resultados desde el primer día."
            ),
            "visualDiagramSvg": svgs["4.1"],
            "keyPoints": [
                "Factores clave al iniciar un proyecto: requisitos comerciales y restricciones técnicas (escala de usuarios, personalización, interacción, privacidad de datos, latencia, conectividad) y recursos (personas con experiencia IA, presupuesto y tiempo).",
                "Estrategia Top-Down + Bottom-Up: la alta dirección (Top-Down) define la visión, gobernanza ética y asignación de recursos; los mandos medios y colaboradores individuales (Bottom-Up) aportan retroalimentación práctica desde los flujos diarios para hallar los mejores casos de uso.",
                "Las 6 dimensiones estratégicas y Matriz Creativa: Enfoque estratégico (empezar en área de bajo riesgo y alto impacto), Exploración (hackathons), IA responsable, Recursos (estrategia de datos y talento), Impacto y Mejora continua. La Matriz Creativa prioriza ideas por Factibilidad x Impacto.",
                "Los 6 pasos oficiales para integrar Gen AI en la organización: 1) Establecer visión clara (con un sponsor/champion), 2) Priorizar casos de uso, 3) Invertir en capacidades y datos, 4) Gestionar el cambio cultural, 5) Medir el valor generado y 6) Impulsar la IA responsable.",
                "Los 3 pasos para medir el impacto de las iniciativas: 1) Definir métricas clave alineadas al negocio (KPIs), 2) Recolectar y analizar datos de desempeño, y 3) Iterar y mejorar continuamente.",
                "Costos y modelos de precios: el costo principal al construir soluciones personalizadas es el entrenamiento del modelo (además de endpoints y predicciones; ventanas de contexto más amplias y modelos más grandes cuestan más). Modelos de precio: basado en uso, suscripción, licencias y niveles gratuitos; métricas: tokens, caracteres, solicitudes y tiempo de cómputo."
            ],
            "comparisonTable": {
                "headers": ["Dimensión estratégica", "Qué significa en la práctica", "Error a evitar"],
                "rows": [
                    ["Top-Down + Bottom-Up", "Visión ejecutiva unida a casos prácticos del día a día", "Imponer proyectos sin escuchar a usuarios operativos"],
                    ["Matriz Creativa", "Calificar casos de uso por Factibilidad x Impacto", "Empezar por un caso de altísimo riesgo y bajo retorno"],
                    ["Medición de impacto", "Definir KPIs -> Recolectar datos -> Iterar y mejorar", "Desplegar IA sin métricas de negocio ni ROI"],
                    ["Costo de construcción", "Entrenamiento de modelo = principal generador de costo", "Usar el modelo más gigante cuando Flash basta"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Top-down & Bottom-up approach", "es": "Enfoque descendente y ascendente (Top-Down + Bottom-Up)"},
                {"en": "Key performance indicators (KPIs)", "es": "Indicadores clave de rendimiento"},
                {"en": "Model training cost", "es": "Costo de entrenamiento del modelo"},
                {"en": "Feasibility vs. Impact", "es": "Factibilidad frente a Impacto"}
            ],
            "realCases": [
                "Cymbal Taxes: definió métricas claras (NPS, volumen de llamadas y correos) al desplegar CX Agent Studio, logrando +15 NPS, -20% llamadas y -30% correos.",
                "Organización que adopta IA con hackathons internos (exploración Bottom-Up) guiados por un champion ejecutivo y criterios de factibilidad/impacto."
            ],
            "examTraps": [
                "Invertir la prioridad: nunca se empieza por 'elegir la tecnología más nueva' ni 'ser AI-first por obligación'; se parte del objetivo comercial y el valor medible.",
                "Creer que los mandos medios no importan en la adopción: el examen evalúa explícitamente por qué son vitales para descubrir oportunidades prácticas y retroalimentación."
            ]
        },
        {
            "id": "4.2",
            "sectionId": "S4",
            "weightLabel": "Sección 4 (~15%)",
            "title": "IA Segura: Seguridad en el Ciclo de Vida, SAIF, IAM y SCC",
            "pretestQuestionId": "C29",
            "feynmanSummary": (
                "Mientras la IA responsable evita errores éticos y sesgos, la IA segura protege a tus sistemas de IA contra "
                "atacantes maliciosos que buscan robar datos o manipular el modelo. Para lograrlo, Google creó el marco SAIF "
                "y lo respalda con infraestructura segura por diseño, controles IAM y monitoreo en Security Command Center."
            ),
            "visualDiagramSvg": svgs["4.2"],
            "keyPoints": [
                "Propósito de la IA segura (Secure AI): proteger los sistemas, datos y modelos de IA contra ataques maliciosos y uso inadecuado (daño intencional) a lo largo de todo el ciclo de vida del AA.",
                "Amenazas específicas de IA: inyección de instrucciones (prompt injection), envenenamiento de datos de entrenamiento (data poisoning), robo o extracción de modelos (model theft), exposición de datos sensibles y compromiso de la integridad del modelo.",
                "Aspecto crítico en la fase de entrenamiento: proteger los datos de entrenamiento y los parámetros del modelo contra acceso no autorizado, además de anonimizar datos sensibles durante la preparación.",
                "Google Secure AI Framework (SAIF): marco conceptual de 6 elementos clave diseñado para ayudar a las organizaciones a gestionar riesgos y aplicar estándares consistentes de seguridad al construir y desplegar IA, apoyado en la inteligencia de amenazas de GTIG y Mandiant.",
                "Infraestructura con diseño centrado en la seguridad + IAM: controles granulares mediante Identity and Access Management (IAM) con 5 funciones centrales (asignar roles, otorgar/revocar permisos, administrar cuentas, auditar actividad y monitorear postura de acceso).",
                "Security Command Center (SCC) y supervisión de cargas de trabajo: brinda visibilidad centralizada de vulnerabilidades, configuraciones erróneas y postura de seguridad en entornos de IA y nube."
            ],
            "comparisonTable": {
                "headers": ["Herramienta / Marco", "Propósito exacto", "Cuándo seleccionarlo"],
                "rows": [
                    ["Secure AI Framework (SAIF)", "Marco de 6 pasos para asegurar sistemas IA end-to-end", "Cuando preguntan cómo gestionar riesgos de seguridad en IA"],
                    ["Identity and Access Management (IAM)", "Controlar quién accede a qué recursos y auditar permisos", "Restringir acceso a datasets, modelos o Agent Studio"],
                    ["Security Command Center (SCC)", "Visibilidad centralizada de postura y vulnerabilidades", "Detectar riesgos, amenazas y malas configuraciones cloud"],
                    ["Seguridad en entrenamiento", "Proteger dataset de entrenamiento y pesos del modelo", "Prevenir envenenamiento de datos y robo de parámetros"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Secure AI Framework (SAIF)", "es": "Marco de IA Segura de Google (SAIF)"},
                {"en": "Secure-by-design infrastructure", "es": "Infraestructura con diseño centrado en la seguridad"},
                {"en": "Security Command Center", "es": "Centro de comandos de seguridad (SCC)"},
                {"en": "Workload monitoring tools", "es": "Herramientas de supervisión de cargas de trabajo"}
            ],
            "realCases": [
                "Organización que despliega un agente interno conectado a BigQuery y Cloud Storage: aplica IAM de mínimo privilegio para que el agente solo lea las tablas autorizadas y monitorea la postura en Security Command Center.",
                "Protección de pipeline de entrenamiento financiero: cifra y restringe el acceso al bucket de entrenamiento para evitar data poisoning."
            ],
            "examTraps": [
                "Confundir SAIF (seguridad frente a ataques maliciosos, robo de modelos o inyección de prompts) con IA Responsable / Explainable AI (equidad, sesgo, privacidad y transparencia ética).",
                "Elegir 'evaluaciones de equidad' cuando el escenario describe un ataque de acceso no autorizado a los pesos o datos de entrenamiento."
            ]
        },
        {
            "id": "4.3",
            "sectionId": "S4",
            "weightLabel": "Sección 4 (~15%)",
            "title": "IA Responsable: Privacidad, Sesgo, Equidad y Explicabilidad",
            "pretestQuestionId": "S1",
            "feynmanSummary": (
                "La IA responsable garantiza que la tecnología beneficie a las personas sin causar daños intencionales ni "
                "accidentales. Esto significa proteger la privacidad anonimizando datos personales, auditar los datos para "
                "eliminar sesgos injustos, poder explicar por qué la IA tomó una decisión y mantener siempre la rendición de cuentas humana."
            ),
            "visualDiagramSvg": svgs["4.3"],
            "keyPoints": [
                "Objetivo principal de la IA responsable: asegurar que las aplicaciones de IA se diseñen y utilicen de forma ética, transparente y sin causar daño (ni intencional ni accidental) en todas las etapas del ciclo de vida.",
                "Privacidad de datos — Anonimización vs. Seudonimización: en encuestas o datasets con información de identificación personal (PII), la anonimización elimina irreversiblemente el vínculo con la persona, mientras la seudonimización reemplaza identificadores por alias reversibles bajo clave segura.",
                "Calidad, sesgo y equidad de los datos: los modelos pueden amplificar sesgos históricos (ej. rechazo injusto en préstamos o contratación). Mitigación clave de examen: entrenar con conjuntos de datos diversos/representativos y auditar el modelo regularmente.",
                "Explicabilidad y transparencia (Explainable AI): permite comprender qué factores llevaron a una predicción o clasificación individual (crítico cuando un sistema descarta candidatos o créditos sin dar razones).",
                "Rendición de cuentas (Accountability) e Interacción humana (HITL): las organizaciones y personas siguen siendo responsables finales por las decisiones de la IA, integrando supervisión humana en casos sensibles.",
                "Las 4 áreas legales clave en desarrollo y despliegue de IA: 1) Privacidad de datos, 2) No discriminación, 3) Propiedad intelectual y licencias de modelos/datos, y 4) Responsabilidad por el producto."
            ],
            "comparisonTable": {
                "headers": ["Problema ético / legal", "Solución oficial de examen", "Por qué las otras fallan"],
                "rows": [
                    ["Modelo rechaza candidatos sin explicar por qué", "Políticas de IA explicable (Explainable AI)", "Más datos o equidad no explican cada decisión puntual"],
                    ["Sesgo en aprobación de préstamos", "Datos diversos + auditorías regulares del modelo", "Ignorar el sesgo perpetúa discriminación histórica"],
                    ["Encuestas con datos personales (PII)", "Anonimización o seudonimización de datos", "Guardar PII en claro viola privacidad y regulación"],
                    ["Decisión médica o financiera crítica", "Rendición de cuentas + HITL", "La IA nunca asume responsabilidad legal por sí sola"]
                ]
            },
            "spanishModernTerms": [
                {"en": "Anonymization & Pseudonymization", "es": "Anonimización y seudonimización de datos"},
                {"en": "Bias & Fairness", "es": "Sesgo y equidad"},
                {"en": "Accountability & Explainability", "es": "Rendición de cuentas y explicabilidad"},
                {"en": "Explainable Gen AI policies", "es": "Políticas de IA generativa explicable"}
            ],
            "realCases": [
                "Departamento de RR. HH. (Sample Q1): el modelo filtra hojas de vida y descarta postulantes calificados sin dar explicaciones -> la solución exacta es implementar políticas de IA explicable.",
                "Financiera automatizando revisión de préstamos (Mentoría 3): recibe quejas de discriminación -> debe entrenar con datos más diversos y realizar auditorías periódicas de equidad."
            ],
            "examTraps": [
                "TRAMPA OFICIAL (Sample Q1): Ante falta de transparencia ('no da ninguna explicación de sus clasificaciones'), NO elijas 'más datos diversos' ni 'fine-tuning' ni 'evaluaciones de equidad'; elige políticas de IA explicable (Explainable AI).",
                "Confundir anonimización (eliminación irreversible de identidad) con seudonimización (sustitución reversible mediante seudónimo/token)."
            ]
        }
    ]


def build_confusion_pairs():
    return [
        {
            "id": "studio-vs-agent-studio",
            "title": "Google AI Studio vs. Agent Studio (antes Vertex AI Studio)",
            "description": "Ambos acceden a la API de Gemini, pero cambian drásticamente en público objetivo, seguridad y escala.",
            "versus": ["Google AI Studio", "Agent Studio (en Agent Platform)"],
            "rule": "Prototipado rápido gratuito con Gmail y API key -> Google AI Studio. Producción empresarial a escala con IAM, VPC-SC y CMEK -> Agent Studio."
        },
        {
            "id": "enterprise-vs-notebook-vs-platform",
            "title": "Gemini Enterprise vs. Gemini Notebook vs. Agent Platform",
            "description": "Los tres nombres nuevos comparten la marca Gemini y suelen aparecer juntos como distractores.",
            "versus": ["Gemini Enterprise", "Gemini Notebook", "Agent Platform"],
            "rule": "Portal interno para buscar en Drive/Jira/CRM -> Gemini Enterprise. Investigar documentos propios subidos con citas -> Gemini Notebook. Construir/entrenar/desplegar modelos ML -> Agent Platform."
        },
        {
            "id": "rag-vs-finetuning",
            "title": "Fundamentación (RAG) vs. Ajuste Fino (Fine-tuning)",
            "description": "Ambas técnicas mejoran la salida de un modelo de base, pero atacan problemas distintos.",
            "versus": ["RAG / Fundamentación", "Ajuste fino (Fine-tuning)"],
            "rule": "Conocimiento reciente o cambiante sin reentrenar (políticas, catálogos) -> RAG. Enseñar un tono, formato complejo o jerga muy específica cuando el prompting no basta -> Fine-tuning."
        },
        {
            "id": "gems-vs-savedinfo",
            "title": "Gems vs. Información Guardada (Saved Info)",
            "description": "Dos funciones de personalización dentro de la app de Gemini / Gemini Advanced.",
            "versus": ["Gems", "Saved Info (Información guardada)"],
            "rule": "Expertos aislados por tarea o estilo donde cada chat arranca limpio (ej. escritor freelance o practicar pitches) -> Gems. Contexto global que aplica a TODAS tus conversaciones -> Saved Info."
        },
        {
            "id": "saif-vs-rai",
            "title": "IA Segura (SAIF) vs. IA Responsable / Explicable",
            "description": "Seguridad protege contra atacantes; Responsabilidad evita daños éticos, sesgos y opacidad.",
            "versus": ["IA Segura (SAIF / IAM / SCC)", "IA Responsable (Explainable AI / Equidad)"],
            "rule": "Ataques maliciosos (prompt injection, data poisoning, robo de modelo, acceso no autorizado) -> SAIF + IAM + SCC. Sesgo, privacidad (PII) o falta de transparencia en decisiones -> IA Responsable / Explainable AI."
        },
        {
            "id": "cx-suite",
            "title": "Paquete de Interacción con Clientes (CX): CCaaS vs. CX Agent Studio vs. Agent Assist vs. Insights",
            "description": "Los cuatro componentes del paquete CX resuelven etapas diferentes del centro de contacto.",
            "versus": ["CCaaS", "CX Agent Studio", "Agent Assist", "Conversational Insights"],
            "rule": "Unificar canales voz/email/chat -> CCaaS. Chatbot híbrido -> CX Agent Studio. Apoyar humanos en vivo -> Agent Assist. Analizar sentimiento/coaching de llamadas -> Conversational Insights."
        },
        {
            "id": "ml-approaches",
            "title": "Supervisado vs. No Supervisado vs. Aprendizaje por Refuerzo",
            "description": "Los tres enfoques clásicos del aprendizaje automático según tipo de datos y retroalimentación.",
            "versus": ["Supervisado", "No supervisado", "Por refuerzo"],
            "rule": "Datos etiquetados para predecir/clasificar -> Supervisado. Datos sin etiquetar para agrupar/hallar anomalías -> No supervisado. Entorno + prueba y error con recompensas/castigos -> Por refuerzo."
        },
        {
            "id": "agent-tools",
            "title": "Extensiones vs. Funciones vs. Almacenes de Datos vs. Complementos",
            "description": "Las cuatro herramientas que conectan a un agente de IA generativa con el entorno externo.",
            "versus": ["Extensiones", "Funciones", "Almacenes de datos", "Complementos"],
            "rule": "Conectar servicios externos vía API -> Extensiones. Definir acciones/tareas específicas -> Funciones. Acceder a conocimiento (RAG) -> Almacenes de datos. Agregar habilidades/integraciones -> Complementos."
        },
        {
            "id": "models-family",
            "title": "Gemini vs. Gemma vs. Imagen vs. Veo",
            "description": "La familia oficial de modelos de base de Google Cloud en la Sección 1.4.",
            "versus": ["Gemini", "Gemma", "Imagen", "Veo"],
            "rule": "Razonamiento multimodal propietario (Pro/Flash/Nano) -> Gemini. Pesos abiertos liviano/local -> Gemma. Difusión texto a imagen -> Imagen. Texto/foto fija a video (no live streams) -> Veo."
        }
    ]


def build_decision_matrix(base_matrix):
    extra_rules = [
        {
            "cat": "Términos Spanish-Modern",
            "trigger": "El examen pregunta por asignar un rol o persona ('Actúa como asesor financiero...') usando terminología Spanish-Modern",
            "pick": "Instrucciones basadas en funciones (Role prompting)",
            "trap": "No busques 'prompting por rol': en Spanish-Modern la traducción oficial es 'Instrucciones basadas en funciones'."
        },
        {
            "cat": "Desarrollo y Estudio",
            "trigger": "Diferenciar cuándo elegir prototipado rápido gratuito con API key vs. producción empresarial con IAM, VPC-SC y CMEK",
            "pick": "Google AI Studio (prototipo gratuito) vs. Agent Studio (producción en Agent Platform)",
            "trap": "Agent Studio corresponde al antiguo Vertex AI Studio y está pensado para escala empresarial, no solo pruebas de aficionado."
        },
        {
            "cat": "Productividad y Búsqueda Interna",
            "trigger": "Necesidad de analizar múltiples PDFs propios con citas exactas vs. portal central conectado a Drive, Jira, CRM y sistemas internos",
            "pick": "Gemini Notebook (documentos subidos) vs. Gemini Enterprise (portal central interno)",
            "trap": "Gemini Notebook se limita exclusivamente a las fuentes cargadas; Gemini Enterprise conecta agentes y búsqueda a toda la organización."
        },
        {
            "cat": "Parámetros de Muestreo",
            "trigger": "Controlar la probabilidad acumulada de los tokens candidatos más probables durante la generación de texto",
            "pick": "Top-P (muestreo de núcleo)",
            "trap": "No lo confundas con Temperatura (escala de aleatoriedad) ni con Longitud del resultado (límite de tokens)."
        },
        {
            "cat": "Experiencia del Cliente (CX)",
            "trigger": "La pregunta menciona unificar atención omnicanal con bots híbridos, apoyo a agentes humanos en vivo y análisis de sentimiento",
            "pick": "Paquete de interacción con los clientes de Google (CCaaS + CX Agent Studio + Agent Assist + Insights)",
            "trap": "En Spanish-Modern ya no se llama Customer Engagement Suite ni CCAI sino 'Paquete de interacción con los clientes de Google'."
        },
        {
            "cat": "Seguridad vs. Ética",
            "trigger": "Proteger contra ataques maliciosos (prompt injection, data poisoning) vs. resolver decisiones opacas o sesgos en créditos/RR. HH.",
            "pick": "SAIF + IAM + SCC (IA Segura) vs. Explainable AI + auditoría de datos diversos (IA Responsable)",
            "trap": "SAIF combate amenazas maliciosas; Explainable AI y equidad responden a transparencia ética y discriminación no intencional."
        }
    ]
    return base_matrix + extra_rules


def main():
    with open(QUESTIONS_SOURCE_PATH, encoding="utf-8") as f:
        source_data = json.load(f)

    svgs = build_svgs()
    topics = build_topics(svgs)

    # Sanity-validate every SVG before writing
    for t in topics:
        ET.fromstring(t["visualDiagramSvg"])

    library = {
        "examMeta": EXAM_META,
        "rebrandingDictionary": REBRANDING_DICTIONARY,
        "studyPlanWeeks": STUDY_PLAN_6_WEEKS,
        "officialChecklist": OFFICIAL_GUIDE_CHECKLIST,
        "decisionMatrix": build_decision_matrix(source_data["decision_matrix"]),
        "caseStudies": source_data["case_studies"],
        "confusionPairs": build_confusion_pairs(),
        "topics": topics,
    }

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        json.dump(library, out, ensure_ascii=False, indent=2)

    print(
        f"Generated {OUTPUT_PATH}: {len(topics)} topics, "
        f"{len(library['decisionMatrix'])} decision rules, "
        f"{len(library['confusionPairs'])} confusion pairs."
    )


if __name__ == "__main__":
    main()
