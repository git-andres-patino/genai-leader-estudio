# -*- coding: utf-8 -*-
"""Build pwa-estudio/data/questions.json with official 1.1-4.3 taxonomy,
contrastive confusion pairs, Feynman mental rules, and trigger clues.
"""

import json
import os
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC_PATH = os.path.join(ROOT, "data-sources", "all_172_questions.json")
OUT_PATH = os.path.join(ROOT, "pwa-estudio", "data", "questions.json")

VALID_SUBTOPICS = {
    "1.1", "1.2", "1.3", "1.4",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
}

VALID_PAIRS = {
    "studio-vs-agent-studio",
    "enterprise-vs-notebook-vs-platform",
    "rag-vs-finetuning",
    "gems-vs-savedinfo",
    "saif-vs-rai",
    "cx-suite",
    "ml-approaches",
    "agent-tools",
    "models-family",
}

# Exact per-question neuro-pedagogical annotations:
# qid: {
#   "subtopicId": "1.1".."4.3",
#   "confusionPairId": str | None,
#   "triggerClue": str (>12 chars, specific cue in the prompt),
#   "mentalRule": str (>18 chars, 1-sentence Feynman rule),
#   (optional) "topic": str,
#   (optional) "exp": str,
# }
ANNOTATIONS = {
    # ===================== SAMPLE (S1-S25) =====================
    "S1": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«no da ninguna explicación» + «falta de transparencia»",
        "mentalRule": "Cuando el problema es no entender por qué la IA decidió algo, la solución es IA explicable y transparencia, no más datos.",
    },
    "S2": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«característica principal de los LLMs»",
        "mentalRule": "Los LLM se preentrenan con volúmenes masivos de texto diverso, lo que les da comprensión general y adaptabilidad multitarea.",
    },
    "S3": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«puntajes positivos» y «puntajes negativos» por retroalimentación",
        "mentalRule": "Si el modelo aprende por ensayo y error con recompensas y penalizaciones del entorno, es aprendizaje por refuerzo.",
    },
    "S4": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«función principal de un agente de IA» + «automatizar flujos»",
        "mentalRule": "Un agente no es hardware ni interfaz: es el sistema inteligente que razona, usa herramientas y decide para lograr un objetivo.",
    },
    "S5": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«imágenes fotorrealistas a partir de texto»",
        "mentalRule": "Para crear imágenes fotorrealistas desde descripciones de texto en Google, el modelo especializado es Imagen.",
    },
    "S6": {
        "subtopicId": "2.1",
        "confusionPairId": None,
        "triggerClue": "«dependiente de un único proveedor» (vendor lock-in)",
        "mentalRule": "Google Cloud combate el vendor lock-in con un enfoque abierto que integra modelos propios, abiertos y de terceros.",
    },
    "S7": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«múltiples informes extensos» + «vincular información entre fuentes»",
        "mentalRule": "Si el trabajo consiste en investigar, resumir y cruzar citas sobre un grupo cerrado de documentos propios, usa Gemini Notebook.",
    },
    "S8": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«datos repartidos en ventas, inventario y marketing» + «empleados»",
        "mentalRule": "Para dar a empleados acceso centralizado a múltiples sistemas internos de la empresa, la oferta es Gemini Enterprise.",
    },
    "S9": {
        "subtopicId": "2.4",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«equipos ML con herramientas distintas» + «desarrollo, despliegue y monitoreo»",
        "mentalRule": "Cuando equipos técnicos necesitan una plataforma unificada para construir, desplegar y monitorear ML, usa Agent Platform (Vertex AI).",
    },
    "S10": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«documentación más reciente» + «sin reentrenar todo el modelo»",
        "mentalRule": "Si necesitas datos nuevos o cambiantes sin reentrenar los pesos del modelo, la técnica exacta es RAG.",
    },
    "S11": {
        "subtopicId": "3.1",
        "confusionPairId": None,
        "triggerClue": "«responde con total seguridad» algo que «no existe»",
        "mentalRule": "Fabricar datos o fuentes inexistentes con tono seguro es la definición clásica de alucinación.",
    },
    "S12": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«respuestas confiables basadas en documentos oficiales recientes»",
        "mentalRule": "Anclar las salidas del modelo en fuentes verificables oficiales para evitar datos obsoletos se llama Fundamentación (Grounding).",
    },
    "S13": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«presentaciones en video dinámicas y personalizadas»",
        "mentalRule": "Para generar contenido de video a partir de texto o imágenes en Google Cloud, el modelo fundacional es Veo.",
    },
    "S14": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«soporte fragmentado entre teléfono, correo y chat» + «nube»",
        "mentalRule": "Para unificar todos los canales de atención al cliente en la nube bajo una sola plataforma escalable, usa Google Cloud CCaaS.",
    },
    "S15": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«beneficio clave de Gemini Enterprise» + «información interna dispersa»",
        "mentalRule": "Gemini Enterprise empodera a los empleados creando agentes conectados a múltiples fuentes internas para elevar su productividad.",
    },
    "S16": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "definición directa de «aprendizaje por refuerzo»",
        "mentalRule": "Aprendizaje por refuerzo = interacción continua con un entorno mediante recompensas y penalizaciones, sin etiquetas fijas.",
    },
    "S17": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«revisado manualmente y marcado con una categoría»",
        "mentalRule": "Todo dato histórico al que un humano o sistema ya asignó una etiqueta de respuesta conocida es dato etiquetado.",
    },
    "S18": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«definición de un modelo de IA generativa»",
        "mentalRule": "Un modelo de IA generativa es un algoritmo entrenado con grandes volúmenes de datos que aprende patrones para crear contenido nuevo.",
    },
    "S19": {
        "subtopicId": "1.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«interactuar de forma natural usando gestos y expresiones faciales»",
        "mentalRule": "Todo agente diseñado para dialogar de forma natural con usuarios —incluso con voz o gestos en VR— es un agente conversacional.",
    },
    "S20": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«escribir, revisar, depurar y generar código»",
        "mentalRule": "La categoría de agente especializada en asistir el ciclo de programación desde lenguaje natural es el agente de código (Code agent).",
    },
    "S21": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«imágenes fotorrealistas desde descripciones de texto»",
        "mentalRule": "Imagen transforma prompts de texto en fotografías e ilustraciones de alta calidad en segundos.",
    },
    "S22": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«flujos de datos fluctuantes en vivo» + «dashboard en tiempo real»",
        "mentalRule": "Veo crea clips de video desde entradas estáticas; no es un motor de visualización dinámica para telemetría en tiempo real.",
    },
    "S23": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«fundas personalizadas» + «usar Imagen de manera efectiva»",
        "mentalRule": "Imagen aporta valor generando vistas realistas de productos desde texto, no analizando sentimiento ni transcribiendo audio.",
    },
    "S24": {
        "subtopicId": "2.1",
        "confusionPairId": None,
        "triggerClue": "«carece de experiencia en ML» + «democratiza la IA»",
        "mentalRule": "Democratizar la IA significa bajar la barrera técnica con herramientas low-code/no-code, modelos preentrenados y APIs listas.",
    },
    "S25": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«lluvia de ideas rápida» + «sin configuración adicional»",
        "mentalRule": "Cuando necesitas idear o redactar al instante sin subir fuentes ni configurar instrucciones persistentes, usa la app de Gemini.",
    },

    # ===================== SLIDES & SKILLS (C1-C100) =====================
    "C1": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«define la IA generativa»",
        "mentalRule": "La IA generativa se distingue porque crea contenido nuevo (texto, imagen, audio, código) en lugar de solo clasificar datos existentes.",
    },
    "C2": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«cree que es solo una tecnología para construir chatbots»",
        "mentalRule": "El valor empresarial de la IA generativa va mucho más allá del chat: crea prototipos visuales, código, audio y automatiza flujos.",
    },
    "C3": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«aplicación multimodal» + «testimonios en video y encuestas»",
        "mentalRule": "Multimodal significa combinar y razonar simultáneamente sobre distintos tipos de entrada como video, audio, imagen y texto.",
    },
    "C4": {
        "subtopicId": "2.1",
        "confusionPairId": None,
        "triggerClue": "«ventaja clave del ecosistema de Google Cloud»",
        "mentalRule": "El ecosistema Google Cloud permite adoptar avances de frontera sin reinventar la rueda ni entrenar modelos base desde cero.",
    },
    "C5": {
        "subtopicId": "2.1",
        "confusionPairId": None,
        "triggerClue": "«beneficios de Google Cloud para GenAI» (Seleccione tres)",
        "mentalRule": "Google Cloud ofrece modelos preentrenados, actualizaciones/parches automáticos y seguridad empresarial, nunca perfección al 100 %.",
    },
    "C6": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«enfoque recomendado para implementar eficazmente»",
        "mentalRule": "La adopción exitosa combina dirección estratégica ejecutiva (top-down) con casos reales descubiertos por los equipos (bottom-up).",
    },
    "C7": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«gerentes de nivel medio y colaboradores individuales (ICs)»",
        "mentalRule": "Quienes ejecutan el trabajo diario ven mejor los cuellos de botella y proponen casos de uso de IA con mayor impacto.",
    },
    "C8": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«afirmación sobre la IA generativa es correcta»",
        "mentalRule": "A diferencia de reglas fijas o analítica descriptiva, la IA generativa sintetiza contenido original que no existía antes.",
    },
    "C9": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«modelos fundacionales vs. modelos de IA tradicionales»",
        "mentalRule": "Tradicional = datos acotados para una sola tarea; Fundacional = datos masivos y diversos adaptables a múltiples tareas.",
    },
    "C10": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«aumenta las capacidades humanas en pensamiento crítico»",
        "mentalRule": "La IA generativa actúa como copiloto que sintetiza información e insights para que el humano decida con criterio, no reemplaza su juicio.",
    },
    "C11": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«son un modelo fundacional (Seleccione tres)»",
        "mentalRule": "Modelos fundacionales abarcan deep learning generativo de imagen, visión/video y lenguaje/código; árboles y regresiones son ML clásico.",
    },
    "C12": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«relación entre modelos fundacionales y LLMs»",
        "mentalRule": "Todo LLM es un modelo fundacional especializado en lenguaje, pero no todo modelo fundacional es un LLM (existen Imagen, Veo, etc.).",
    },
    "C13": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«define un modelo fundacional»",
        "mentalRule": "Un modelo fundacional es un gran modelo entrenado con datos masivos que sirve de base adaptable para múltiples tareas posteriores.",
    },
    "C14": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«trabajan juntos modelos fundacionales e ingeniería de prompts»",
        "mentalRule": "El modelo fundacional aporta el conocimiento latente y la ingeniería de instrucciones dirige cómo aplicarlo en la respuesta.",
    },
    "C15": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«características clave de los modelos fundacionales (Seleccione tres)»",
        "mentalRule": "Los tres pilares de un modelo fundacional son entrenamiento con datos diversos, adaptabilidad a dominios nuevos y flexibilidad de uso.",
    },
    "C16": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«propósito de un prompt»",
        "mentalRule": "Un prompt es la instrucción de entrada que activa y orienta al modelo para producir la salida esperada.",
    },
    "C17": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«errores fácticos (fechas incorrectas, mal etiquetados)»",
        "mentalRule": "Cuando los datos contienen hechos falsos o etiquetas erróneas, el atributo de calidad comprometido es la exactitud (accuracy).",
    },
    "C18": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«matiz clave respecto a los grandes conjuntos de datos»",
        "mentalRule": "Más volumen ayuda, pero sin calidad, relevancia ni consistencia, un dataset gigante no garantiza mejor rendimiento.",
    },
    "C19": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«cómo afecta la consistencia al entrenamiento»",
        "mentalRule": "Formatos o etiquetas contradictorias confunden al algoritmo e impiden que aprenda patrones confiables.",
    },
    "C20": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«qué es un modelo en el contexto de machine learning»",
        "mentalRule": "En ML, un modelo es una estructura matemática aprendida de los datos que transforma entradas en predicciones o salidas.",
    },
    "C21": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«forma principal en que aprenden los agentes en aprendizaje por refuerzo»",
        "mentalRule": "El agente de aprendizaje por refuerzo mejora ajustando sus acciones según recompensas y penalizaciones del entorno.",
    },
    "C22": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«aprender de los datos sin programación explícita»",
        "mentalRule": "El aprendizaje automático (ML) es el subconjunto de la IA donde las máquinas aprenden patrones desde datos sin reglas escritas a mano.",
    },
    "C23": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«campo amplio enfocado en tareas que requieren inteligencia humana»",
        "mentalRule": "La Inteligencia Artificial (IA) es la disciplina paraguas más amplia que engloba ML, deep learning e IA generativa.",
    },
    "C24": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«redes neuronales artificiales con múltiples capas»",
        "mentalRule": "El aprendizaje profundo (Deep Learning) usa redes neuronales multicapa para extraer patrones complejos en texto, imagen o audio.",
    },
    "C25": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«tipo de modelo fundacional para generar imágenes fotorrealistas»",
        "mentalRule": "Los modelos de difusión refinan ruido paso a paso para sintetizar imágenes fotorrealistas guiadas por texto.",
    },
    "C26": {
        "subtopicId": "3.1",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«rol principal de los humanos en el ciclo (HITL)»",
        "mentalRule": "La interacción humana (HITL) inyecta criterio experto, validación y contexto en decisiones sensibles donde la IA no debe operar sola.",
    },
    "C27": {
        "subtopicId": "3.1",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«técnicas para superar limitaciones de rendimiento»",
        "mentalRule": "Las 4 palancas oficiales contra limitaciones de modelos base son: fundamentación, ingeniería de instrucciones, ajuste fino y HITL.",
    },
    "C28": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«evaluar solicitudes de préstamos» + «éticamente sólido (Seleccione dos)»",
        "mentalRule": "La equidad en créditos exige entrenar con datos representativos diversos y auditar el modelo periódicamente contra sesgos.",
    },
    "C29": {
        "subtopicId": "4.2",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«objetivo principal del Secure AI Framework (SAIF)»",
        "mentalRule": "SAIF es el marco conceptual de seguridad de Google para proteger sistemas de IA frente a amenazas propias del ciclo de ML.",
    },
    "C30": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«objetivo principal del desarrollo ético de la IA»",
        "mentalRule": "La IA ética busca ante todo garantizar un uso responsable que beneficie a las personas y evite daños o discriminación.",
    },
    "C31": {
        "subtopicId": "4.2",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«asegurar la fase de entrenamiento del modelo»",
        "mentalRule": "En la fase de entrenamiento, la prioridad de seguridad es blindar los datos y pesos del modelo frente a accesos no autorizados o envenenamiento.",
    },
    "C32": {
        "subtopicId": "4.3",
        "confusionPairId": None,
        "triggerClue": "«consecuencia de utilizar datos inexactos o incompletos»",
        "mentalRule": "Datos defectuosos o incompletos producen salidas sesgadas e injustas porque el modelo amplifica los vacíos del entrenamiento.",
    },
    "C33": {
        "subtopicId": "3.1",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«cuándo es el fine-tuning particularmente útil»",
        "mentalRule": "Usa ajuste fino (fine-tuning) cuando las instrucciones no alcanzan y necesitas enseñar un formato, tono o dominio específico con ejemplos propios.",
    },
    "C34": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«responsabilidad legal clave al desarrollar o desplegar IA»",
        "mentalRule": "Cumplir leyes de privacidad, principios de no discriminación y licencias de modelos es obligación legal continua, no opcional.",
    },
    "C35": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«propósito principal de un agente de IA generativa»",
        "mentalRule": "Un agente observa el entorno, razona y actúa con herramientas para cumplir una meta, no se limita a generar texto pasivo.",
    },
    "C36": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«relación entre agentes y aplicaciones impulsadas por IA»",
        "mentalRule": "La aplicación es el contenedor e interfaz para el usuario; el agente es el motor inteligente interno que ejecuta acciones.",
    },
    "C37": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«guíe en configuración de cuenta, tutoriales e incorporación (onboarding)»",
        "mentalRule": "Cuando el agente conduce procesos paso a paso como onboarding de clientes, corresponde a un agente de flujo de trabajo (Workflow agent).",
    },
    "C38": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«dos elementos clave que distinguen agentes de LLMs independientes»",
        "mentalRule": "LLM solo = texto; Agente = LLM + bucle de razonamiento iterativo + herramientas externas para actuar.",
    },
    "C39": {
        "subtopicId": "2.4",
        "confusionPairId": None,
        "triggerClue": "«rastrear experimentos, gestionar versiones y mantener registro»",
        "mentalRule": "Model Registry es el repositorio central de MLOps en Agent Platform para versionar y auditar modelos.",
    },
    "C40": {
        "subtopicId": "3.1",
        "confusionPairId": None,
        "triggerClue": "«rendimiento del modelo desplegado está disminuyendo»",
        "mentalRule": "Model Monitoring detecta desviaciones de datos o caída de rendimiento en producción para activar reentrenamientos a tiempo.",
    },
    "C41": {
        "subtopicId": "2.4",
        "confusionPairId": None,
        "triggerClue": "«automatizar todo tu pipeline de machine learning»",
        "mentalRule": "Workflow orchestrations (Agent Platform Pipelines) automatiza de punta a punta desde el preprocesamiento hasta el despliegue.",
    },
    "C42": {
        "subtopicId": "2.4",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«solución lista para usar» + «presupuesto moderado»",
        "mentalRule": "Si existe un modelo probado listo para usar con presupuesto moderado, el primer paso es elegirlo en Model Garden, no crearlo desde cero.",
    },
    "C43": {
        "subtopicId": "2.4",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«plegamiento de proteínas» + «control total sobre la arquitectura»",
        "mentalRule": "Investigación científica única que exige control total de arquitectura y entrenamiento requiere Custom Model en Agent Platform.",
    },
    "C44": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«NO estás construyendo sobre una plataforma que gestione infraestructura»",
        "mentalRule": "Sin plataforma administrada, debes dimensionar hardware e infraestructura en TODAS las etapas: datos, entrenamiento, despliegue, monitoreo y refinamiento.",
    },
    "C45": {
        "subtopicId": "2.1",
        "confusionPairId": None,
        "triggerClue": "«qué son las GPUs y las TPUs»",
        "mentalRule": "Las GPU y las TPU (diseñadas por Google) son aceleradores de cómputo paralelo optimizados para entrenar y ejecutar modelos de IA.",
    },
    "C46": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«por qué es importante el almacenamiento de alto rendimiento»",
        "mentalRule": "Sin almacenamiento veloz y masivo, las TPU/GPU quedan ociosas esperando datos durante el entrenamiento.",
    },
    "C47": {
        "subtopicId": "4.1",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«determinar qué tan personalizada debe ser tu solución»",
        "mentalRule": "Evalúa siempre de menor a mayor esfuerzo: primero prompting/grounding, luego fine-tuning y solo al final modelo desde cero.",
    },
    "C48": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«responsabilidad principal de los profesionales de IA (AI practitioners)»",
        "mentalRule": "Los AI practitioners personalizan, despliegan y optimizan modelos velando por la IA responsable.",
    },
    "C49": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«costo principal asociado con la construcción de soluciones GenAI»",
        "mentalRule": "El entrenamiento (cómputo intensivo en GPU/TPU y datos) concentra el mayor costo frente a configurar servidores o UI.",
    },
    "C50": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«generar imágenes realistas» + «muy poco tiempo»",
        "mentalRule": "Con poco tiempo y necesidad de imágenes realistas, usa una API preentrenada como Imagen (Nano Banana) sin entrenar ni ajustar modelos.",
    },
    "C51": {
        "subtopicId": "2.4",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«ninguna experiencia en programación» + «chatbot de recomendaciones»",
        "mentalRule": "Sin experiencia en código, la vía recomendada para construir un agente conversacional es usar AI Applications (sin código).",
    },
    "C52": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«construir y desplegar agentes personalizados e integrar IA en aplicaciones»",
        "mentalRule": "Integrar APIs y desplegar agentes personalizados dentro del software es responsabilidad directa de los desarrolladores.",
    },
    "C53": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«generar rápidamente descripciones de productos» + «enfoque más eficiente»",
        "mentalRule": "Para tareas cotidianas de redacción empresarial rápida, la opción más eficiente es una app prediseñada como Gemini para Google Workspace.",
    },
    "C54": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«distinguen a los agentes de los modelos de IA independientes»",
        "mentalRule": "Un modelo aislado solo responde un turno; un agente suma bucle de razonamiento y herramientas para resolver metas complejas.",
    },
    "C55": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«ventaja principal del cómputo en el borde (edge computing)»",
        "mentalRule": "Ejecutar modelos en el borde (dispositivo local) reduce la latencia de red y habilita respuestas en tiempo real.",
    },
    "C56": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«paso importante al tomar decisiones sobre soluciones GenAI»",
        "mentalRule": "Una decisión estratégica sólida compara múltiples proveedores, modelos, costos y mantenimiento a largo plazo.",
    },
    "C57": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«poder de cómputo y almacenamiento necesarios para entrenamiento intensivo»",
        "mentalRule": "En las 5 capas del panorama GenAI, hardware, TPU/GPU, redes y almacenamiento pertenecen a la capa de Infraestructura.",
    },
    "C58": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«definir los comportamientos y capacidades de estos NPCs»",
        "mentalRule": "Cuando un personaje debe dialogar, reaccionar al entorno y decidir acciones autónomas, la capa crítica es Agentes.",
    },
    "C59": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«trabajarían juntas la capa de agentes y la capa de aplicaciones»",
        "mentalRule": "Agentes ejecuta la lógica y herramientas (buscar, reservar); Aplicaciones ofrece el sitio web o app donde interactúa el usuario.",
    },
    "C60": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«contribuiría la capa de agentes en un lector de noticias»",
        "mentalRule": "La capa de agentes orquesta las tareas inteligentes (filtrar, resumir, recomendar), mientras el modelo provee el razonamiento base.",
    },
    "C61": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«factor puede incrementar el costo de utilizar un modelo»",
        "mentalRule": "Una ventana de contexto más grande procesa más tokens por llamada, elevando directamente el costo y cómputo.",
    },
    "C62": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«sin proporcionar ningún ejemplo»",
        "mentalRule": "Zero-shot prompting pide la tarea directamente sin ejemplos; One-shot da 1 ejemplo; Few-shot da varios.",
    },
    "C63": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«prompt de rol (role-prompt) más efectivo para un tutor»",
        "mentalRule": "Un buen role prompt asigna identidad humana clara, tono deseado y objetivo específico de la interacción.",
    },
    "C64": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«función principal de la generación aumentada por recuperación (RAG)»",
        "mentalRule": "RAG conecta el LLM con bases de conocimiento externas actualizadas para enriquecer y verificar sus respuestas.",
    },
    "C65": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«afirmaciones son verdaderas sobre Grounding y Gemini Notebook» (Seleccione dos)",
        "mentalRule": "Grounding ancla salidas a fuentes específicas (no es exclusivo de Notebook), y Gemini Notebook solo usa tus fuentes subidas (ideal para quizzes).",
    },
    "C66": {
        "subtopicId": "2.2",
        "confusionPairId": None,
        "triggerClue": "«Google Meet» + «barreras de idioma»",
        "mentalRule": "Gemini en Google Meet derriba barreras idiomáticas generando subtítulos traducidos en vivo con identificación de hablante.",
    },
    "C67": {
        "subtopicId": "2.2",
        "confusionPairId": "gems-vs-savedinfo",
        "triggerClue": "«cambias frecuentemente entre diferentes estilos y tonos según el proyecto»",
        "mentalRule": "Usa Gems cuando necesites múltiples personas o perfiles especializados separados (uno para blog, otro para redes), no un perfil único global.",
    },
    "C68": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«informes, análisis y encuestas en Drive» + «prepararse para reunión»",
        "mentalRule": "Gemini Notebook sintetiza hallazgos cruzados y riesgos entre tus documentos de Drive para preparar reuniones ejecutivas.",
    },
    "C69": {
        "subtopicId": "2.4",
        "confusionPairId": None,
        "triggerClue": "«equipo de desarrolladores quiere mejorar eficiencia de programación»",
        "mentalRule": "Dentro de Gemini for Google Cloud, el copiloto especializado en escribir, completar y revisar código es Gemini Code Assist.",
    },
    "C70": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«ventaja principal de utilizar el prompting por rol»",
        "mentalRule": "Asignar un rol específico moldea el estilo, vocabulario, tono y perspectiva profesional de la respuesta.",
    },
    "C71": {
        "subtopicId": "2.2",
        "confusionPairId": "gems-vs-savedinfo",
        "triggerClue": "«retroalimentación adaptada sin interferencia de sesiones anteriores»",
        "mentalRule": "Saved info contamina todas tus charlas con el mismo contexto global; un Gem encapsula instrucciones limpias por caso de uso.",
    },
    "C72": {
        "subtopicId": "2.5",
        "confusionPairId": "agent-tools",
        "triggerClue": "«conectarte a servicios externos (mediante APIs)»",
        "mentalRule": "En herramientas de agentes: Extensions conecta APIs externas directamente; Functions define acciones locales/controladas.",
    },
    "C73": {
        "subtopicId": "2.5",
        "confusionPairId": "agent-tools",
        "triggerClue": "«definir acciones o tareas específicas»",
        "mentalRule": "Functions permite describir acciones concretas (firma y lógica controlada del lado del desarrollador) que el agente invoca.",
    },
    "C74": {
        "subtopicId": "2.5",
        "confusionPairId": "agent-tools",
        "triggerClue": "«acceso a fuentes de información»",
        "mentalRule": "Data stores conecta al agente con repositorios documentales y bases estructuradas o no estructuradas para consultar conocimiento.",
    },
    "C75": {
        "subtopicId": "2.5",
        "confusionPairId": "agent-tools",
        "triggerClue": "«agregar nuevas habilidades e integraciones al agente»",
        "mentalRule": "Los Plugins empaquetan integraciones y capacidades adicionales listas para ampliar lo que el agente puede hacer.",
    },
    "C76": {
        "subtopicId": "3.3",
        "confusionPairId": None,
        "triggerClue": "«controlar la aleatoriedad y creatividad de la salida»",
        "mentalRule": "Temperatura baja (cerca de 0) = respuestas deterministas y precisas; temperatura alta = mayor creatividad y variación.",
    },
    "C77": {
        "subtopicId": "2.5",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«distinción entre Google AI Studio y Agent Studio por usuarios objetivo»",
        "mentalRule": "Google AI Studio es ideal para prototipado rápido y principiantes; Agent Studio (Vertex AI) es para equipos profesionales y escala empresarial.",
    },
    "C78": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«función de un bucle de razonamiento (reasoning loop)»",
        "mentalRule": "El bucle de razonamiento permite al agente observar, pensar en pasos, elegir herramientas y evaluar el resultado hasta cumplir la meta.",
    },
    "C79": {
        "subtopicId": "2.5",
        "confusionPairId": "agent-tools",
        "triggerClue": "«acceder a calendarios y enviar invitaciones»",
        "mentalRule": "Conectar con servicios externos como calendarios y mensajería requiere Extensions (APIs) y Plugins (habilidades/integraciones).",
    },
    "C80": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«etapa de RAG» + «buscar y extraer documentos relevantes»",
        "mentalRule": "Las 3 fases de RAG en orden son: Recuperación (buscar docs) → Aumentación (inyectar contexto al prompt) → Generación (redactar).",
    },
    "C81": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«etapa de RAG» + «crear una respuesta en lenguaje natural»",
        "mentalRule": "La etapa final de RAG es Generación: el LLM redacta la respuesta usando la pregunta original más el contexto recuperado.",
    },
    "C82": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«etapa de RAG» + «agregar contexto a la consulta»",
        "mentalRule": "Aumentación es el puente intermedio de RAG: combina la consulta del usuario con los fragmentos extraídos antes de enviarlos al LLM.",
    },
    "C83": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«cómo interactúa un LLM con los data stores en RAG»",
        "mentalRule": "En RAG, el LLM consulta dinámicamente los almacenes de datos en tiempo de inferencia sin modificar sus pesos permanentes.",
    },
    "C84": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«capacidad central de Agent Search que mitiga alucinaciones»",
        "mentalRule": "Agent Search reduce alucinaciones mediante Fundamentación (Grounding) en documentos empresariales verificables.",
    },
    "C85": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«propósito principal de Gemini Enterprise dentro de una organización»",
        "mentalRule": "Gemini Enterprise centraliza agentes de IA conectados a datos internos para asistir a los empleados (no es cliente externo ni storage crudo).",
    },
    "C86": {
        "subtopicId": "4.1",
        "confusionPairId": None,
        "triggerClue": "«pasos clave al planificar el impacto (Planning for Impact)»",
        "mentalRule": "Medir impacto en GenAI sigue un ciclo continuo: definir KPIs claros → recolectar y analizar datos → iterar y mejorar.",
    },
    "C87": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«componentes clave de un agente de IA»",
        "mentalRule": "La tríada anatómica de todo agente de IA es: Modelo fundacional (cerebro) + Bucle de razonamiento (plan) + Herramientas (manos).",
    },
    "C88": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«escenario que ilustra un sistema multiagente»",
        "mentalRule": "Un sistema multiagente coordina varios agentes especializados distintos que colaboran entre sí para completar un flujo complejo.",
    },
    "C89": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«enfoque híbrido (determinista + generativa) en agentes CX»",
        "mentalRule": "Combinar reglas deterministas en pasos críticos (pagos, políticas) con IA generativa da control estricto sin perder naturalidad.",
    },
    "C90": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«ejemplo claro de dato no estructurado»",
        "mentalRule": "Tablas SQL y hojas de cálculo tienen esquema fijo (estructurado); texto libre, correos, audio y video son no estructurados.",
    },
    "C91": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«propósito de las etapas de ingesta y preparación de datos»",
        "mentalRule": "La ingesta y preparación limpian, transforman y etiquetan datos crudos para que el modelo pueda entrenarse con calidad.",
    },
    "C92": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«orden secuencial correcto de las etapas del ciclo de vida de ML»",
        "mentalRule": "El ciclo de vida de ML sigue un flujo lógico: Datos (ingesta/prep) → Entrenamiento → Despliegue → Gestión y monitoreo.",
    },
    "C93": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«propósito fundamental del Grounding (anclaje)»",
        "mentalRule": "Fundamentar significa obligar al modelo a basar sus respuestas en fuentes confiables y verificables para frenar alucinaciones.",
    },
    "C94": {
        "subtopicId": "1.1",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«importancia de evaluar fine-tuning y personalización al elegir modelo»",
        "mentalRule": "Al seleccionar un modelo base debes verificar si permite ajuste fino para adaptarlo luego a dominios y estilos propios.",
    },
    "C95": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«diseñado para comprender, predecir y generar lenguaje humano»",
        "mentalRule": "El modelo fundacional especializado en lenguaje humano es el LLM (Large Language Model).",
    },
    "C96": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«redactar propuesta comercial en Google Docs»",
        "mentalRule": "Dentro de Google Docs, Gemini para Google Workspace («Help me write») asiste en estilo, tono y redacción en tiempo real.",
    },
    "C97": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«ventaja de Gemini Notebook Enterprise frente a versión estándar»",
        "mentalRule": "La versión Enterprise agrega gobernanza corporativa: permisos con roles IAM, privacidad y cumplimiento empresarial.",
    },
    "C98": {
        "subtopicId": "2.2",
        "confusionPairId": "gems-vs-savedinfo",
        "triggerClue": "«función Saved info» + «en lugar de copiar y pegar contexto»",
        "mentalRule": "Saved info memoriza tu contexto personal permanente (rol, empresa, preferencias) y lo aplica automáticamente en futuros chats.",
    },
    "C99": {
        "subtopicId": "2.2",
        "confusionPairId": "gems-vs-savedinfo",
        "triggerClue": "«subir archivos de referencia al configurar un Gem»",
        "mentalRule": "Adjuntar guías o manuales a un Gem aplica fundamentación (grounding) para que cada respuesta respete tus reglas de marca.",
    },
    "C100": {
        "subtopicId": "4.2",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«garantía de seguridad empresarial respecto a datos y prompts»",
        "mentalRule": "En Google Cloud empresarial los datos viajan y reposan cifrados con IAM, y nunca se usan para entrenar modelos públicos.",
    },

    # ===================== MENTORÍA (M1-M47) =====================
    "M1": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«función de un agente de IA en gen AI»",
        "mentalRule": "Un agente de IA analiza la situación, usa herramientas y decide acciones hacia una meta con autonomía supervisada.",
        "topic": "Función de un Agente de IA",
        "exp": "Un agente de IA combina razonamiento con el uso de herramientas externas para analizar contextos, ejecutar tareas y tomar decisiones hacia un objetivo sin requerir microgestión humana constante. Almacenar datos crudos corresponde a Data Stores o Cloud Storage, no al agente.",
    },
    "M2": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«por qué importa el almacenamiento de alto rendimiento»",
        "mentalRule": "Los modelos fundacionales entrenan con terabytes o petabytes; sin almacenamiento ultrarrápido el entrenamiento se vuelve un cuello de botella.",
        "topic": "Almacenamiento de Alto Rendimiento en GenAI",
        "exp": "El entrenamiento de modelos de IA generativa procesa volúmenes masivos de datos en paralelo sobre GPUs y TPUs. Se requiere almacenamiento de alto rendimiento para leer, escribir y servir esos conjuntos de datos de forma continua y eficiente.",
    },
    "M3": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«qué son los modelos fundacionales»",
        "mentalRule": "Los modelos fundacionales son modelos de gran escala preentrenados con datos masivos que sirven de base para muchas tareas distintas.",
        "topic": "Definición de Modelos Fundacionales",
        "exp": "Los modelos fundacionales (foundation models) se entrenan con grandes cantidades de datos diversos y aprenden representaciones generales del lenguaje, imágenes o código, lo que permite adaptarlos después a múltiples casos de uso.",
    },
    "M4": {
        "subtopicId": "3.1",
        "confusionPairId": None,
        "triggerClue": "«respuestas plausibles pero incorrectas»",
        "mentalRule": "Cuando un modelo suena muy convincente pero dice algo falso o inventado, está sufriendo una alucinación.",
        "topic": "Alucinaciones en Modelos Fundacionales",
        "exp": "Las alucinaciones ocurren cuando un modelo generativo produce información falsa, inventada o inexacta presentada con apariencia lógica y tono seguro, debido a que predice tokens probables en lugar de verificar hechos.",
    },
    "M5": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«qué distingue a la IA generativa de otras formas de IA»",
        "mentalRule": "Mientras la IA predictiva clasifica o estima números, la IA generativa crea contenido nuevo y original.",
        "topic": "Diferencia de la IA Generativa frente a IA Tradicional",
        "exp": "La característica distintiva de la IA generativa es su capacidad para sintetizar contenido completamente nuevo (texto, código, imágenes, audio o video) a partir de patrones aprendidos, en lugar de limitarse a analizar o clasificar entradas.",
    },
    "M6": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«usuario escribe 'genera un poema...'»",
        "mentalRule": "Cualquier instrucción o entrada en lenguaje natural enviada a un modelo para obtener una respuesta se llama prompt (prompting).",
        "topic": "Concepto de Prompt e Instrucción",
        "exp": "Dar instrucciones en lenguaje natural para guiar qué debe generar el modelo se conoce como prompting. La calidad y claridad de esa instrucción determinan directamente la utilidad del resultado.",
    },
    "M7": {
        "subtopicId": "1.1",
        "confusionPairId": "models-family",
        "triggerClue": "«informes (texto), radiografías (imágenes) y notas de voz (audio)»",
        "mentalRule": "Procesar e integrar múltiples formatos (texto + imagen + audio) en un mismo sistema define a la IA multimodal.",
        "topic": "Capacidades de IA Multimodal",
        "exp": "La IA multimodal permite que un modelo comprenda y relacione información proveniente de múltiples modalidades simultáneas —como texto clínico, imágenes médicas y audio— para producir diagnósticos o análisis integrados.",
    },
    "M8": {
        "subtopicId": "3.1",
        "confusionPairId": None,
        "triggerClue": "«evento de ayer» + «entrenó hasta el año pasado»",
        "mentalRule": "Si el modelo falla en hechos recientes porque ocurrieron tras su entrenamiento, la limitación es la fecha límite de conocimiento.",
        "topic": "Fecha Límite de Conocimiento (Knowledge Cutoff)",
        "exp": "Los modelos preentrenados solo conocen hechos hasta la fecha de cierre de sus datos de entrenamiento (knowledge cutoff). Para responder sobre eventos posteriores se requiere Fundamentación (RAG o Búsqueda de Google).",
    },
    "M9": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«diferencia de fondo entre modelo tradicional y fundacional»",
        "mentalRule": "Modelo tradicional = especialista de una sola tarea; Modelo fundacional = generalista multitarea entrenado a gran escala.",
        "topic": "Modelo Tradicional vs. Modelo Fundacional",
        "exp": "Un modelo tradicional se entrena con datos acotados para resolver un problema único (como predecir abandono). Un modelo fundacional se entrena con datos masivos y diversos para adaptarse a múltiples tareas mediante instrucciones o ajuste.",
    },
    "M10": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«cada transacción está etiquetada como 'fraudulenta' o 'legítima'»",
        "mentalRule": "Siempre que el conjunto de entrenamiento ya traiga etiquetas correctas de ejemplo, es aprendizaje supervisado.",
        "topic": "Aprendizaje Supervisado (Detección de Fraude)",
        "exp": "El aprendizaje supervisado entrena modelos usando pares de entrada y etiqueta conocida (por ejemplo, transacción → fraudulenta/legítima) para que el modelo aprenda a predecir la etiqueta en casos nuevos.",
    },
    "M11": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«recibe recompensa si se acerca y castigo si choca»",
        "mentalRule": "Aprender navegando un entorno con premios y castigos (sin ejemplos etiquetados previos) es aprendizaje por refuerzo.",
        "topic": "Aprendizaje por Refuerzo en Navegación",
        "exp": "En el aprendizaje por refuerzo, un agente explora un entorno y recibe señales de recompensa o penalización tras cada acción, ajustando su política hasta encontrar la estrategia óptima.",
    },
    "M12": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«en el borde (edge), por ejemplo en un teléfono»",
        "mentalRule": "Ejecutar modelos localmente en el dispositivo elimina viajes a la nube, bajando latencia y manteniendo datos privados.",
        "topic": "Despliegue en el Borde (Edge Computing)",
        "exp": "Desplegar modelos livianos (como Gemini Nano) en el borde o dispositivo del usuario reduce drásticamente la latencia para traducción o asistencia en tiempo real y mejora la privacidad al no enviar datos sensibles a servidores externos.",
    },
    "M13": {
        "subtopicId": "1.4",
        "confusionPairId": "models-family",
        "triggerClue": "«¿Qué es Gemma?» (familia de modelos)",
        "mentalRule": "Gemma es la familia de modelos abiertos y livianos de Google (derivada de la tecnología de Gemini) para correr localmente o personalizar.",
        "topic": "Familia de Modelos Abiertos Gemma",
        "q": "¿Qué es Gemma en Google?",
        "exp": "Gemma es una familia de modelos abiertos y livianos construidos con la misma investigación que Gemini, pensados para desarrolladores que requieren portabilidad, ejecución local o personalización abierta.",
    },
    "M14": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«texto, imágenes y código para aprender patrones generales para muchas tareas»",
        "mentalRule": "Un modelo entrenado a gran escala con datos diversos para adaptarse a múltiples tareas es, por definición, un modelo fundacional.",
        "topic": "Identificación de Modelo Fundacional Multimodal",
        "exp": "Entrenar un modelo con enormes volúmenes de texto, imágenes y código para adquirir capacidades generales reutilizables en múltiples tareas corresponde exactamente al concepto de modelo fundacional.",
    },
    "M15": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«sin etiquetas» + «hallar anomalías o agrupaciones naturales»",
        "mentalRule": "Buscar grupos naturales o anomalías dentro de datos sin etiquetas es aprendizaje no supervisado.",
        "topic": "Aprendizaje No Supervisado en Sensores",
        "exp": "El aprendizaje no supervisado descubre estructuras ocultas, segmentos (clustering) o anomalías directamente sobre datos no etiquetados, sin necesitar respuestas previas marcadas por humanos.",
    },
    "M16": {
        "subtopicId": "1.1",
        "confusionPairId": "ml-approaches",
        "triggerClue": "«puntaje positivo si logra algo, negativo si choca»",
        "mentalRule": "Cuando un personaje aprende por prueba y error con puntajes positivos y negativos, usa aprendizaje por refuerzo.",
        "topic": "Aprendizaje por Refuerzo en Videojuegos",
        "exp": "El aprendizaje por refuerzo guía al personaje del videojuego mediante recompensas y penalizaciones acumuladas al interactuar con el entorno, optimizando sus decisiones secuenciales.",
    },
    "M17": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«entiende preferencias, busca con APIs externas y reserva»",
        "mentalRule": "Cuando un sistema razona sobre tus preferencias y usa APIs externas para ejecutar acciones reales (reservar), es un Agente de IA.",
        "topic": "Clasificación de Agente de IA con APIs",
        "exp": "Un LLM simple solo sugeriría hoteles en texto; al conectarse con APIs externas para buscar disponibilidad y ejecutar reservas según metas del usuario, actúa como un Agente de IA.",
    },
    "M18": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«agente conversacional como chatbot de servicio al cliente»",
        "mentalRule": "Los agentes conversacionales están pensados para dialogar en lenguaje natural con clientes y consultar información útil.",
        "topic": "Propósito de los Agentes Conversacionales",
        "exp": "Los agentes conversacionales dentro del Paquete de interacción con los clientes de Google permiten atender usuarios en lenguaje natural, resolver preguntas frecuentes y consultar sistemas empresariales.",
    },
    "M19": {
        "subtopicId": "2.4",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«poca experiencia en ML» + «clasificación de imágenes» + «mínimo de código»",
        "mentalRule": "Para entrenar un clasificador propio con datos propios sin escribir código complejo de ML, usa AutoML en Agent Platform.",
        "topic": "AutoML en Agent Platform para Equipos sin Código",
        "exp": "Agent Platform AutoML automatiza la selección de arquitectura, entrenamiento y evaluación de modelos personalizados (por ejemplo, clasificación de imágenes) con mínimo esfuerzo de programación.",
    },
    "M20": {
        "subtopicId": "2.2",
        "confusionPairId": "enterprise-vs-notebook-vs-platform",
        "triggerClue": "«diferencia Gemini Notebook de app de Gemini de propósito general»",
        "mentalRule": "App de Gemini responde con conocimiento amplio/web; Gemini Notebook se ciñe estrictamente a los documentos que tú subiste.",
        "topic": "Gemini Notebook vs. App de Gemini",
        "exp": "Gemini Notebook (NotebookLM) ancla sus respuestas y citas exclusivamente en las fuentes cargadas por el usuario, lo que maximiza la precisión y trazabilidad frente a un chat de propósito general.",
    },
    "M21": {
        "subtopicId": "2.2",
        "confusionPairId": "gems-vs-savedinfo",
        "triggerClue": "«varios asistentes personalizados, cada uno para una tarea recurrente»",
        "mentalRule": "Si necesitas múltiples especialistas reutilizables con instrucciones propias (uno para código, otro para marketing), crea Gems.",
        "topic": "Múltiples Asistentes Especializados con Gems",
        "exp": "Las Gems permiten guardar instrucciones y contexto dedicados para cada flujo de trabajo recurrente, evitando mezclar contextos distintos en la aplicación de Gemini.",
    },
    "M22": {
        "subtopicId": "2.4",
        "confusionPairId": None,
        "triggerClue": "«herramienta en su IDE que sugiera, genere y explique código»",
        "mentalRule": "El asistente de programación integrado directamente en el IDE del desarrollador es Gemini Code Assist.",
        "topic": "Asistencia en el IDE con Gemini Code Assist",
        "exp": "Gemini Code Assist se integra en el entorno de desarrollo (IDE) para autocompletar, generar bloques desde lenguaje natural, explicar código heredado y ayudar a depurar más rápido.",
    },
    "M23": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«árbol de decisión fijo, sin adaptar su estilo»",
        "mentalRule": "Flujos rígidos paso a paso con respuestas predefinidas corresponden a un agente determinista (basado en reglas).",
        "topic": "Agente Determinista en Servicio al Cliente",
        "exp": "Un agente determinista sigue árboles de decisión y reglas preprogramadas de forma predecible, útil para procesos estrictos o regulados, aunque sin la flexibilidad conversacional de la IA generativa.",
    },
    "M24": {
        "subtopicId": "2.5",
        "confusionPairId": "studio-vs-agent-studio",
        "triggerClue": "«prototipar rápido en interfaz web fácil» + «sin integración GCP»",
        "mentalRule": "Google AI Studio es la puerta rápida y gratuita/sencilla para experimentar con prompts de Gemini antes de pasar a producción en GCP.",
        "topic": "Prototipado Rápido con Google AI Studio",
        "exp": "Google AI Studio está orientado a la experimentación ágil con modelos Gemini desde una interfaz web simple, sin requerir configurar un proyecto complejo de Agent Platform en Google Cloud.",
    },
    "M25": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«tienda en línea» + «búsqueda multimodal» + «beneficio de negocio»",
        "mentalRule": "La búsqueda multimodal permite buscar por foto, voz o texto, mejorando el descubrimiento de productos y las ventas.",
        "topic": "Valor Comercial de Búsqueda Multimodal en E-commerce",
        "exp": "Al permitir que los clientes busquen mediante imágenes, voz o texto natural, una tienda en línea reduce la fricción de búsqueda, eleva el descubrimiento de catálogo y aumenta la satisfacción y conversión.",
    },
    "M26": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«e-commerce con catálogo enorme» + «bajar costos de soporte»",
        "mentalRule": "Para modernizar la búsqueda externa de catálogo y soporte en un sitio web, usa Agent Search en Agent Platform.",
        "topic": "Búsqueda Externa Empresarial con Agent Search",
        "exp": "Agent Search ofrece búsqueda semántica y multimodal con calidad de Google sobre catálogos extensos y bases de soporte, ayudando a los clientes a autoservirse y reduciendo tickets.",
    },
    "M27": {
        "subtopicId": "2.4",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«catálogo muy cambiante» + «precisión y eficiencia de búsqueda»",
        "mentalRule": "Cuando el catálogo cambia constantemente, la solución prediseñada sin reentrenamiento es RAG prediseñada con Agent Search.",
        "topic": "RAG Prediseñada con Agent Search",
        "exp": "RAG prediseñada con Agent Search indexa y recupera información cambiante en tiempo real (precios, stock, especificaciones) para entregar respuestas fundamentadas tanto a clientes como al equipo de soporte.",
    },
    "M28": {
        "subtopicId": "1.3",
        "confusionPairId": None,
        "triggerClue": "«hardware central de la capa de infraestructura»",
        "mentalRule": "En la capa de infraestructura de IA generativa, el cómputo pesado recae en GPUs y TPUs (procesadores paralelos).",
        "topic": "Hardware Central: TPUs y GPUs",
        "exp": "Las TPUs (unidades de procesamiento tensorial diseñadas por Google) y las GPUs constituyen el hardware especializado central en la capa de infraestructura para entrenar e inferir modelos a gran escala.",
    },
    "M29": {
        "subtopicId": "4.2",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«para qué sirve el Secure AI Framework (SAIF)»",
        "mentalRule": "SAIF brinda estándares y controles de ciberseguridad diseñados específicamente para proteger sistemas de IA de punta a punta.",
        "topic": "Propósito del Secure AI Framework (SAIF)",
        "exp": "El Secure AI Framework (SAIF) de Google define buenas prácticas y estándares de seguridad para construir, desplegar y operar sistemas de IA protegiéndolos contra amenazas y usos maliciosos.",
    },
    "M30": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«datos de voz poco diversos, de pocas regiones»",
        "mentalRule": "Datos poco representativos de distintas regiones o grupos introducen inevitablemente sesgo (bias) en el modelo.",
        "topic": "Riesgo de Sesgo por Datos Poco Diversos",
        "exp": "Si un modelo de reconocimiento de voz solo entrena con acentos de pocas regiones, fallará sistemáticamente con otros hablantes, generando un problema directo de sesgo y falta de equidad.",
    },
    "M31": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«datos personales identificables» + «reducir riesgo de privacidad antes de entrenar»",
        "mentalRule": "Antes de entrenar con datos que identifican personas, debes anonimizar o seudonimizar la información sensible.",
        "topic": "Privacidad mediante Anonimización de Datos",
        "exp": "Aplicar técnicas de anonimización o seudonimización elimina u oculta los datos personales identificables (PII) antes del entrenamiento, reduciendo el riesgo de exposición o filtración de privacidad.",
    },
    "M32": {
        "subtopicId": "4.2",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«reúne datos para entrenar» + «mantener seguridad en el ciclo de ML»",
        "mentalRule": "Asegurar los datos en la fase de recolección implica controles de acceso estrictos (IAM) y protección contra manipulación.",
        "topic": "Seguridad en la Recolección de Datos de Entrenamiento",
        "exp": "Durante la recolección y preparación de datos en el ciclo de ML es crítico aplicar controles de acceso granulares (como IAM) y cifrado para proteger datos sensibles frente a accesos no autorizados.",
    },
    "M33": {
        "subtopicId": "3.3",
        "confusionPairId": None,
        "triggerClue": "«función del parámetro de ajustes de seguridad (safety settings)»",
        "mentalRule": "Los ajustes de seguridad configuran umbrales para bloquear o filtrar salidas dañinas, ofensivas o inapropiadas.",
        "topic": "Parámetros de Configuración de Seguridad (Safety Settings)",
        "exp": "Los safety settings permiten ajustar la sensibilidad del filtro en dimensiones como discurso de odio, acoso o contenido peligroso para controlar qué respuestas puede emitir el modelo.",
    },
    "M34": {
        "subtopicId": "3.3",
        "confusionPairId": None,
        "triggerClue": "«cambiar la temperatura de un modelo afecta…»",
        "mentalRule": "La temperatura regula qué tan predecible o creativa/aleatoria es la elección de palabras del modelo.",
        "topic": "Efecto del Parámetro Temperatura",
        "exp": "La temperatura controla el grado de aleatoriedad en el muestreo de tokens: valores bajos generan respuestas conservadoras y consistentes; valores altos fomentan mayor creatividad y diversidad.",
    },
    "M35": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«en qué consiste el grounding para mitigar alucinaciones»",
        "mentalRule": "Grounding = anclar la respuesta del modelo a una fuente externa confiable y verificable en tiempo real.",
        "topic": "Fundamentación (Grounding) contra Alucinaciones",
        "exp": "La fundamentación (grounding) vincula las respuestas generadas con fuentes verificables (documentos internos, APIs de RAG o Búsqueda de Google), aumentando la precisión factual y reduciendo invenciones.",
    },
    "M36": {
        "subtopicId": "1.2",
        "confusionPairId": None,
        "triggerClue": "«ejemplo de dato no estructurado»",
        "mentalRule": "Correos, transcripciones, audio, video e imágenes carecen de esquema tabular fijo: todos son datos no estructurados.",
        "topic": "Ejemplos de Datos No Estructurados",
        "exp": "Los datos no estructurados no encajan en filas y columnas rígidas; incluyen correos electrónicos, transcripciones de llamadas, documentos de texto libre y archivos multimedia (audio, imagen y video).",
    },
    "M37": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«una pregunta y un ejemplo de cómo responder»",
        "mentalRule": "0 ejemplos = Zero-shot; 1 solo ejemplo = One-shot; varios ejemplos = Few-shot.",
        "topic": "Ingeniería de Instrucciones: One-Shot Prompting",
        "exp": "Incluir exactamente un par de ejemplo pregunta-respuesta en la instrucción para mostrar el formato o estilo esperado se denomina one-shot prompting.",
    },
    "M38": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«Actúa como un asesor financiero con experiencia...»",
        "mentalRule": "Decirle al modelo «Actúa como X» define una persona y es la técnica de instrucciones basadas en funciones (role prompting).",
        "topic": "Instrucciones Basadas en Funciones (Role Prompting)",
        "exp": "Las instrucciones basadas en funciones (role prompting) asignan un perfil experto al modelo para orientar su vocabulario, tono, nivel técnico y enfoque de respuesta hacia la audiencia deseada.",
    },
    "M39": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«primero pides A y luego, en la misma conversación, B usando A»",
        "mentalRule": "Dividir una tarea grande en pasos secuenciales encadenados donde cada salida alimenta el siguiente prompt es prompt chaining.",
        "topic": "Encadenamiento de Instrucciones (Prompt Chaining)",
        "exp": "El encadenamiento de instrucciones (prompt chaining) descompone un objetivo complejo en varios prompts consecutivos, aprovechando el resultado de cada paso como contexto del siguiente.",
    },
    "M40": {
        "subtopicId": "3.3",
        "confusionPairId": "rag-vs-finetuning",
        "triggerClue": "«principal ventaja de usar RAG con un modelo fundacional»",
        "mentalRule": "RAG inyecta conocimiento externo actualizado y verificable en el momento de responder, elevando la exactitud sin reentrenar.",
        "topic": "Ventaja Principal de RAG en Modelos Fundacionales",
        "exp": "La generación mejorada por recuperación (RAG) permite que el modelo consulte fuentes externas autorizadas al momento de la consulta, reduciendo alucinaciones y manteniendo las respuestas actualizadas.",
    },
    "M41": {
        "subtopicId": "3.2",
        "confusionPairId": "agent-tools",
        "triggerClue": "«por qué es potente la técnica ReAct (Reason and Act)»",
        "mentalRule": "ReAct une pensamiento paso a paso (Reason) con llamadas a herramientas externas (Act) para obtener datos reales antes de concluir.",
        "topic": "Técnica Avanzada ReAct (Reason and Act)",
        "exp": "A diferencia de razonar solo con memoria interna, ReAct intercala pasos de razonamiento lógico con acciones mediante herramientas (búsquedas, APIs, cálculos) para verificar e incorporar información nueva.",
    },
    "M42": {
        "subtopicId": "1.3",
        "confusionPairId": "agent-tools",
        "triggerClue": "«qué componente del agente es más crucial para decidir sus acciones»",
        "mentalRule": "El motor que evalúa el estado y decide qué paso o herramienta sigue en un agente es su bucle de razonamiento.",
        "topic": "Bucle de Razonamiento en Agentes Dinámicos",
        "exp": "El bucle de razonamiento (reasoning loop) gobierna cómo un agente observa las acciones del entorno o del jugador, razona internamente y decide su próxima respuesta o acción adaptativa.",
    },
    "M43": {
        "subtopicId": "4.3",
        "confusionPairId": "saif-vs-rai",
        "triggerClue": "«rechazos inesperados de préstamo y posible sesgo»",
        "mentalRule": "En decisiones críticas sobre personas, la IA responsable exige explicabilidad para auditar motivos y rendir cuentas.",
        "topic": "Explicabilidad y Rendición de Cuentas en Créditos",
        "exp": "Para garantizar equidad y responsabilidad en decisiones financieras automatizadas, los sistemas de IA deben ser explicables, permitiendo entender qué factores causaron un rechazo y corregir sesgos.",
    },
    "M44": {
        "subtopicId": "3.2",
        "confusionPairId": None,
        "triggerClue": "«pide primero identificar X, luego revisar Y, luego explicar o escalar»",
        "mentalRule": "Guiar al modelo a desglosar su análisis paso a paso antes de dar la conclusión final es cadena de pensamientos (Chain-of-Thought).",
        "topic": "Cadena de Pensamientos (Chain-of-Thought)",
        "exp": "La técnica de cadena de pensamientos (Chain-of-Thought) pide al modelo explicitar los pasos intermedios de razonamiento antes de concluir, mejorando notablemente la precisión en tareas lógicas o de soporte.",
    },
    "M45": {
        "subtopicId": "2.3",
        "confusionPairId": "cx-suite",
        "triggerClue": "«entender tendencias, problemas recurrentes y sentimiento en conversaciones»",
        "mentalRule": "Para analizar tendencias y sentimiento histórico de llamadas y chats en Customer Engagement Suite, usa Conversational Insights.",
        "topic": "Analítica Conversacional con Conversational Insights",
        "exp": "Conversational Insights analiza grandes volúmenes de conversaciones (de chatbots y agentes humanos) para detectar motivos de contacto, temas emergentes, sentimiento del cliente y oportunidades de mejora.",
    },
    "M46": {
        "subtopicId": "1.1",
        "confusionPairId": None,
        "triggerClue": "«servicio GCP para análisis, gobierno y preparación de datos»",
        "mentalRule": "En el ciclo de vida de ML en Google Cloud, el almacén analítico central para gobernar y preparar datos es BigQuery.",
        "topic": "BigQuery en la Preparación y Gobierno de Datos de ML",
        "exp": "BigQuery es el almacén de datos analítico sin servidor de Google Cloud, clave en las etapas iniciales del ciclo de vida de ML para consolidar, gobernar, limpiar y preparar datos antes del entrenamiento.",
    },
    "M47": {
        "subtopicId": "2.4",
        "confusionPairId": None,
        "triggerClue": "«MLOps» + «gestionar versiones de modelos y seguir cambios»",
        "mentalRule": "Si necesitas control de versiones e historial de modelos en producción dentro de Agent Platform, la herramienta es Model Registry.",
        "topic": "Control de Versiones con Model Registry",
        "exp": "Model Registry centraliza las versiones de modelos entrenados en Agent Platform, facilitando el seguimiento de cambios, la comparación de artefactos y la promoción ordenada a producción.",
    },
}


def main():
    with open(SRC_PATH, encoding="utf-8") as f:
        raw = json.load(f)
    src_qs = raw["questions"] if isinstance(raw, dict) else raw
    assert len(src_qs) == 172, f"Expected 172 source questions, got {len(src_qs)}"

    src_ids = {q["id"] for q in src_qs}
    ann_ids = set(ANNOTATIONS.keys())
    assert src_ids == ann_ids, (
        f"ID mismatch! Missing: {src_ids - ann_ids}, Extra: {ann_ids - src_ids}"
    )

    out_qs = []
    sub_counts = Counter()
    pair_counts = Counter()

    for q in src_qs:
        qid = q["id"]
        ann = ANNOTATIONS[qid]
        sub = ann["subtopicId"]
        pair = ann["confusionPairId"]
        assert sub in VALID_SUBTOPICS, f"Invalid subtopic {sub} on {qid}"
        assert pair is None or pair in VALID_PAIRS, f"Invalid pair {pair} on {qid}"

        sec = f"S{sub.split('.')[0]}"
        topic = ann.get("topic", q.get("topic", "")).strip()
        q_text = ann.get("q", q["q"])
        exp = ann.get("exp", q.get("exp", "")).strip()
        clue = ann["triggerClue"].strip()
        rule = ann["mentalRule"].strip()

        assert len(topic) > 3, f"Short topic on {qid}"
        assert len(q_text.strip()) > 15, f"Short q on {qid}"
        assert len(exp) > 20, f"Short exp on {qid}"
        assert len(clue) > 12, f"Short triggerClue on {qid}"
        assert len(rule) > 18, f"Short mentalRule on {qid}"

        item = {
            "id": qid,
            "num": q["num"],
            "source": q["source"],
            "mod": q["mod"],
            "sectionId": sec,
            "subtopicId": sub,
            "confusionPairId": pair,
            "topic": topic,
            "q": q_text,
            "options": q["options"],
            "triggerClue": clue,
            "mentalRule": rule,
            "exp": exp,
        }
        out_qs.append(item)
        sub_counts[sub] += 1
        if pair:
            pair_counts[pair] += 1

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out_qs, f, ensure_ascii=False, indent=2)

    print(f"Generated {len(out_qs)} questions -> {OUT_PATH}")
    print("Subtopic distribution:", dict(sorted(sub_counts.items())))
    print(f"Confusion pairs ({sum(pair_counts.values())} total):", dict(sorted(pair_counts.items())))


if __name__ == "__main__":
    main()
