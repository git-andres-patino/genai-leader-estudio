# -*- coding: utf-8 -*-
import json

EXAM_META = {
    "code": "PR000309",
    "name": "Google Cloud Certified - Generative AI Leader",
    "language": "Spanish-Modern (Español Moderno)",
    "date_iso": "2027-01-19T08:45:00-05:00",
    "date_label": "Martes, 19 de enero de 2027",
    "checkin_time": "8:45 AM (America/Bogota - COT)",
    "start_time": "9:15 AM (America/Bogota - COT)",
    "length_minutes": 105,
    "questions_range": "50 a 60 preguntas de opción múltiple",
    "registration_id": "554638420",
    "order_number": "0082-2031-7990"
}

REBRANDING_DICTIONARY = [
    {"old": "Vertex AI (Plataforma unificada ML)", "exam_es": "Gemini Enterprise Agent Platform / Agent Platform", "tip": "En la Guía Oficial en español aparece como 'Agent Platform' o 'Gemini Enterprise Agent Platform'."},
    {"old": "Vertex AI Studio", "exam_es": "Agent Studio", "tip": "Producción empresarial a escala con IAM (distinto de Google AI Studio que es para prototipado rápido gratuito)."},
    {"old": "Vertex AI Search", "exam_es": "Agent Search (en Gemini Enterprise Agent Platform)", "tip": "Motor de búsqueda empresarial y RAG prediseñada ('RAG prediseñada con Agent Search')."},
    {"old": "Google Agentspace", "exam_es": "Gemini Enterprise", "tip": "Portal central de búsqueda multimodal y agentes internos conectados a datos de la empresa."},
    {"old": "NotebookLM / NotebookLM Enterprise", "exam_es": "Gemini Notebook / API de Gemini Notebook", "tip": "Asistente de investigación anclado exclusivamente en los documentos subidos por el usuario."},
    {"old": "Vertex AI AutoML / Feature Store", "exam_es": "Agent Platform AutoML / Agent Platform Feature Store", "tip": "Entrenamiento sin código y almacén de características dentro de Agent Platform."},
    {"old": "Google Customer Engagement Suite / Contact Center AI", "exam_es": "Paquete de interacción con los clientes de Google", "tip": "Incluye: Agentes conversacionales (CX Agent Studio), Agent Assist, Conversational Insights y Centro de contacto como servicio (CCaaS)."},
    {"old": "Prompt Engineering / Prompt Tuning", "exam_es": "Ingeniería de instrucciones / Ajuste de instrucciones", "tip": "En Spanish-Modern 'Prompt' se traduce consistentemente como 'Instrucción'."},
    {"old": "Zero-shot / One-shot / Few-shot / Role prompting", "exam_es": "Sin ejemplos / Con un solo ejemplo / Con varios ejemplos / Instrucciones basadas en funciones", "tip": "¡Ojo! 'Role prompting' en el examen en español aparece como 'Instrucciones basadas en funciones'."},
    {"old": "Prompt Chaining / Chain-of-Thought (CoT)", "exam_es": "Encadenamiento de instrucciones / Cadena de pensamientos", "tip": "Y ReAct aparece como 'Escritura de instrucciones ReAct'."},
    {"old": "Grounding / Retrieval-Augmented Generation (RAG)", "exam_es": "Fundamentación / Generación mejorada por recuperación (RAG)", "tip": "Las 3 ofertas oficiales en el examen: 1) RAG prediseñada con Agent Search, 2) APIs de RAG, 3) Fundamentación en la Búsqueda de Google."},
    {"old": "First-party data / Third-party data / World data", "exam_es": "Datos empresariales de origen / Datos de terceros / Datos mundiales", "tip": "Términos exactos de la Sección 3.3 para diferenciar tipos de fundamentación."},
    {"old": "Top-P (Nucleus sampling) / Edge cases / Drift", "exam_es": "Top-P (muestreo de núcleo) / Casos extremos / Monitoreo de las desviaciones", "tip": "Y Human-in-the-loop (HITL) se traduce como 'Interacción humana (HITL)'."},
    {"old": "Foundation Models / Data Ingestion", "exam_es": "Modelos de base / Transferencia de datos", "tip": "'Data ingestion' en la Sección 1.1 se traduce como 'Transferencia de datos'."}
]

STUDY_PLAN_6_WEEKS = [
    {
        "week": "Semana 1 (8 – 14 Dic)",
        "focus": "Sección 1 Oficial (~30%): Aspectos Básicos, Datos, ML y Modelos de Base",
        "goal": "Dominar jerarquía IA/AA/PLN/Modelos de base, datos estructurados vs. no estructurados, supervisado/no supervisado/refuerzo, ciclo de vida AA y familia Gemini, Gemma, Imagen y Veo.",
        "daily": "15–20 min/día: Leer Micro-Lecciones 1 y 2 + 1 Sprint Inteligente diario (10 preguntas) + revisar Diccionario Spanish-Modern."
    },
    {
        "week": "Semana 2 (15 – 21 Dic)",
        "focus": "Sección 2A Oficial (~18%): Infraestructura, Productividad y Gemini Enterprise",
        "goal": "Dominar las 5 capas del panorama, Hypercomputer/TPU/GPU, LiteRT + Gemini Nano en el borde, Gemini App/Advanced (Gems), Gemini para Workspace y Gemini Enterprise (Gemini Notebook).",
        "daily": "15–20 min/día: Leer Micro-Lecciones 4 y 5 + 1 Sprint Inteligente diario + modo autoevaluación en Matriz 'Si dice X → Elige Y'."
    },
    {
        "week": "Semana 3 (22 – 28 Dic)",
        "focus": "Sección 2B Oficial (~17%): Agent Platform, Agent Search, Paquete CX y APIs",
        "goal": "Diferenciar sin dudar Google AI Studio vs. Agent Studio, Model Garden vs. AutoML, las 4 herramientas de agentes (Extensiones, Funciones, Almacenes de datos, Complementos), Paquete CX (CCaaS, Agent Assist, Insights) y APIs prediseñadas (Document AI, Vision, Speech, Video, Natural Language).",
        "daily": "15 min/día (ritmo ligero navideño): Micro-Lección 6 + repaso de las 78 Flashcards 3D."
    },
    {
        "week": "Semana 4 (29 Dic – 4 Ene)",
        "focus": "Sección 3 Oficial (~20%): Ingeniería de Instrucciones, Fundamentación (RAG) y Muestreo",
        "goal": "Dominar limitaciones (fecha límite, alucinaciones, casos extremos), sin/un/varios ejemplos, instrucciones basadas en funciones, cadena de pensamientos vs. ReAct, las 3 ofertas de fundamentación en GCP y parámetros (Temperatura, Top-P muestreo de núcleo, Tokens, Seguridad).",
        "daily": "15–20 min/día: Micro-Lección 3 + Sprint de las 25 Sample Questions Oficiales hasta lograr 25/25."
    },
    {
        "week": "Semana 5 (5 – 11 Ene)",
        "focus": "Sección 4 Oficial (~15%) + Limpieza Total de Caja 1 (Leitner)",
        "goal": "Dominar estrategia Top-Down + Bottom-Up, medición de impacto/KPIs, IA Segura (SAIF, IAM, Security Command Center) e IA Responsable (anonimización/seudonimización, sesgo, equidad, explicabilidad, HITL). Vaciar la Caja 1 (Falladas).",
        "daily": "20 min/día: Filtrar en el Simulador únicamente '🔴 Por aprender / Falladas' hasta llevar Dominadas ≥ 85% (146+/172)."
    },
    {
        "week": "Semana 6 (12 – 18 Ene) + Día D (19 Ene)",
        "focus": "Simulacros Cronometrados Reales (105 min / 55 preguntas) y Check-in",
        "goal": "Hacer 2 simulacros completos con el cronómetro de 105 min obteniendo ≥ 90%. El lunes 18 de enero dejar listo escritorio despejado, documento físico oficial y prueba de sistema Pearson VUE.",
        "daily": "Martes 19 de enero de 2027: Check-in 8:45 AM COT • Inicio de examen 9:15 AM COT (105 minutos disponibles)."
    }
]

OFFICIAL_GUIDE_CHECKLIST = [
    {
        "section": "Sección 1: Aspectos básicos de la IA generativa (~30% del examen)",
        "items": [
            "1.1 Conceptos básicos (IA, PLN, AA, IA generativa, modelos de base, multimodales, difusión, ajuste e ingeniería de instrucciones, LLM), enfoques (supervisado, no supervisado, por refuerzo), ciclo de vida del AA (transferencia, preparación, entrenamiento, implementación, administración), criterios de elección de modelo (modalidad, ventana de contexto, seguridad, disponibilidad, costo, rendimiento, ajuste) y 4 usos comerciales (crear, resumir, descubrir, automatizar).",
            "1.2 Datos en IA generativa: calidad y accesibilidad (integridad, coherencia, relevancia, disponibilidad, costo, formato), datos estructurados vs. no estructurados, y datos etiquetados vs. no etiquetados.",
            "1.3 Las 5 capas centrales del panorama de IA generativa: Infraestructura, Modelos, Plataformas, Agentes y Aplicaciones.",
            "1.4 Fortalezas y casos de uso de los modelos de base de Google: Gemini (multimodal), Gemma (abierto/local), Imagen (difusión texto a imagen) y Veo (texto/imagen a video)."
        ]
    },
    {
        "section": "Sección 2: Ofertas de IA generativa de Google Cloud (~35% del examen)",
        "items": [
            "2.1 Fortalezas de Google Cloud: enfoque centrado en IA, plataforma empresarial, enfoque abierto, infraestructura optimizada (Hypercomputer, TPU personalizadas, GPU, centros de datos), control de datos y desarrollo sin código/poco código.",
            "2.2 Ofertas prediseñadas para el trabajo: app de Gemini y Gemini Advanced (Gems), Gemini Enterprise (API de Gemini Notebook, búsqueda multimodal, agentes personalizados) y Gemini para Google Workspace.",
            "2.3 Experiencia del cliente: búsqueda externa con Agent Search en Gemini Enterprise Agent Platform y Búsqueda de Google; Paquete de interacción con los clientes (Agentes conversacionales, Agent Assist, Conversational Insights y Centro de contacto como servicio CCaaS).",
            "2.4 Herramientas para desarrolladores: Agent Platform (Model Garden, Agent Search, Agent Platform AutoML), ofertas de RAG (RAG prediseñada con Agent Search y APIs de RAG) y creación de agentes personalizados.",
            "2.5 Herramientas para agentes: Extensiones, Funciones, Almacenes de datos y Complementos; servicios y APIs prediseñadas (Cloud Storage, Cloud Functions/Run, Speech-to-Text, Text-to-Speech, Translation, Document Translation, Document AI, Cloud Vision, Video Intelligence, Natural Language); cuándo usar Agent Studio vs. Google AI Studio."
        ]
    },
    {
        "section": "Sección 3: Técnicas para mejorar el resultado del modelo (~20% del examen)",
        "items": [
            "3.1 Superar limitaciones de los modelos de base (dependencia de datos, fecha límite de conocimiento, sesgo, equidad, alucinaciones, casos extremos) con fundamentación, RAG, ingeniería de instrucciones, ajuste e interacción humana (HITL); supervisión continua (control de versiones, monitoreo de desviaciones, KPIs, Agent Platform Feature Store).",
            "3.2 Ingeniería de instrucciones: sin ejemplos (zero-shot), con un solo ejemplo (one-shot), con varios ejemplos (few-shot), instrucciones basadas en funciones (role prompting), encadenamiento de instrucciones (prompt chaining), cadena de pensamientos (CoT) y escritura de instrucciones ReAct.",
            "3.3 Fundamentación y parámetros de muestreo: datos empresariales de origen vs. datos de terceros vs. datos mundiales; las 3 ofertas (RAG prediseñada con Agent Search, APIs de RAG, Fundamentación en la Búsqueda de Google); recuento de tokens, temperatura, Top-P (muestreo de núcleo), configuración de seguridad y longitud del resultado."
        ]
    },
    {
        "section": "Sección 4: Estrategias comerciales para una solución exitosa (~15% del examen)",
        "items": [
            "4.1 Implementación estratégica: factores clave (escala, personalización, privacidad, latencia, conectividad, personas, presupuesto, tiempo), enfoque Top-Down + Bottom-Up, pasos de integración organizacional y medición de impacto/ROI.",
            "4.2 IA segura: seguridad en todo el ciclo de vida del AA, propósito y beneficios de Google Secure AI Framework (SAIF), infraestructura segura por diseño, Identity and Access Management (IAM), Security Command Center y supervisión de cargas de trabajo.",
            "4.3 IA responsable: transparencia, privacidad (anonimización y seudonimización de datos), calidad/sesgo/equidad de los datos, rendición de cuentas y explicabilidad."
        ]
    }
]
