# Medical AI Assistant

Sistema de **Retrieval-Augmented Generation (RAG)** desarrollado como proyecto final de **AI Engineering**.

El proyecto implementa un sistema de Inteligencia Artificial preparado para producción utilizando recuperación híbrida (Dense Retrieval + BM25), re-ranking, un agente cíclico con LangGraph, observabilidad mediante LangSmith y Arize Phoenix, despliegue con Docker y Kubernetes, y un servidor MCP para exponer herramientas externas.

---

# Objetivo

Construir un asistente médico capaz de responder preguntas utilizando artículos científicos de **PubMed**.

El sistema recupera información desde una base vectorial, combina recuperación semántica y léxica, prioriza los documentos mediante un re-ranker y genera respuestas utilizando un modelo de lenguaje (LLM).

---

# Arquitectura General

```
                             Usuario
                                │
                                ▼
                           main.py
                                │
                                ▼
                          pipeline.py
                                │
                                ▼
                        MedicalAIAgent
                                │
                                ▼
                           LangGraph
                                │
                                ▼
                            Consulta
                                │
               ┌────────────────┴────────────────┐
               ▼                                 ▼
      Dense Retrieval                     BM25 Retrieval
          (Qdrant)                          (Léxico)
               └──────────────┬───────────────┘
                              ▼
                 Reciprocal Rank Fusion (RRF)
                              ▼
                     CrossEncoder Re-ranking
                              ▼
                    Construcción de contexto
                              ▼
                       Gemini (LLM)
                              ▼
                  Evaluación de respuesta
                              │
                     Retry (si es necesario)
                              ▼
                     Respuesta final
```

---

# Estructura del proyecto

```
Medical_AI_Assistant/

├── retrieval/
├── ranking/
├── orquestacion/
├── agente/
├── adaptadores_mcp/
├── observabilidad/
├── despliegue/
├── data/
├── scripts/
├── test/

├── main.py
├── pipeline.py
├── requirements.txt
├── README.md
└── .env.example
```

---

# Tecnologías utilizadas

- Python 3.11
- LangChain
- LangGraph
- Google Gemini
- Sentence Transformers
- CrossEncoder (MS MARCO)
- Qdrant
- BM25
- LangSmith
- Arize Phoenix
- OpenTelemetry
- MCP (Model Context Protocol)
- Docker
- Kubernetes

---

# Componentes implementados

## Retrieval

El sistema implementa **búsqueda híbrida**, combinando dos estrategias de recuperación:

- Dense Retrieval mediante embeddings y Qdrant.
- Recuperación léxica mediante BM25.
- Fusión de resultados mediante Reciprocal Rank Fusion (RRF).
- Selección final mediante CrossEncoder.

Esta estrategia mejora la cobertura de documentos recuperados y aumenta la precisión del contexto enviado al LLM.

---

## Ranking

Re-ranking implementado mediante:

```
cross-encoder/ms-marco-MiniLM-L-6-v2
```

Su función es ordenar los documentos recuperados antes de construir el contexto final.

---

## Orquestación

Implementada mediante:

- LangChain

Responsabilidades:

- Construcción del contexto.
- Comunicación con el LLM.
- Gestión del prompt.

---

## Agente

Implementado mediante LangGraph.

El agente implementa un ciclo iterativo que:

```
Retrieval
      ↓
Re-ranking
      ↓
Context Builder
      ↓
LLM
      ↓
Evaluación
      ↓
Retry (si corresponde)
```

Cuando la respuesta utiliza conocimiento externo al contexto recuperado, el agente incrementa el Top-K y realiza un nuevo ciclo.

---

## Observabilidad

El proyecto integra:

- LangSmith
- Arize Phoenix (OpenTelemetry)

Se monitorean:

- ejecución completa del pipeline
- tiempos de Retrieval
- tiempos de Re-ranking
- tiempos del LLM
- trazabilidad del agente
- errores
- reintentos
- latencia

---

## MCP

Se implementó un servidor MCP utilizando FastMCP.

Herramienta disponible:

```
search_medical_documents()
```

Permite consultar documentos almacenados en Qdrant desde clientes compatibles con Model Context Protocol.

---

## Despliegue

El proyecto incluye:

- Dockerfile
- Kubernetes Deployment
- Kubernetes Service
- Kubernetes Secrets

El Deployment incorpora:

- startupProbe
- readinessProbe
- livenessProbe

Los secretos se administran mediante Kubernetes Secrets evitando almacenar credenciales dentro del Deployment.

---

# Instalación

Crear el entorno:

```bash
conda create -n medical_ai python=3.11
```

Activarlo:

```bash
conda activate medical_ai
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Variables de entorno

Crear un archivo `.env`

```env
GEMINI_API_KEY=

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=medical-ai-assistant

PHOENIX_TRACING=true
PHOENIX_API_KEY=
PHOENIX_COLLECTOR_ENDPOINT=
PHOENIX_PROJECT_NAME=medical-ai-assistant
```

---

# Ejecución

```bash
python main.py
```

---

# Pruebas

Grafo

```bash
python -m test.test_graph
```

Servidor MCP

```bash
python -m test.test_mcp
```

LLM

```bash
python -m test.test_llm
```

Gemini

```bash
python -m test.test_gemini
```

---

# Métricas operacionales

El sistema registra métricas mediante LangSmith y Arize Phoenix.

## Métricas

| Métrica | Descripción |
|----------|-------------|
| Latencia total | Tiempo completo del pipeline |
| Latencia Retrieval | Tiempo de recuperación desde Qdrant |
| Latencia Re-ranking | Tiempo del CrossEncoder |
| Latencia LLM | Tiempo de generación |
| Error Rate | Errores durante la ejecución |
| Retry Count | Cantidad de ciclos del agente |
| Top-K Final | Documentos utilizados |
| Uso de conocimiento externo | Detección de respuestas fuera del contexto |
| CPU y Memoria | Recursos definidos en Kubernetes |

---

# SLOs

| Objetivo | Valor |
|----------|-------|
| Disponibilidad MCP | ≥ 99 % |
| Ejecuciones exitosas | ≥ 95 % |
| Latencia total p95 | < 30 s |
| Retrieval p95 | < 5 s |
| Re-ranking p95 | < 5 s |
| Error Rate LLM | < 5 % |
| Máximo de retries | 2 |
| Respuestas fuera del contexto | < 10 % |

---

# Runbooks

## Error 429 Gemini

- verificar cuota
- revisar API Key
- esperar recuperación de cuota
- consultar trazas

## Error 503

- verificar conectividad
- revisar LangSmith
- permitir reintentos

## Error Qdrant

- verificar colección
- comprobar embeddings
- ejecutar nuevamente la ingesta

## Kubernetes

- verificar Pods
- revisar logs
- validar readinessProbe
- validar livenessProbe
- validar startupProbe
- comprobar Secrets

## Observabilidad

- revisar API Keys
- validar endpoints
- verificar proyectos
- ejecutar consulta de prueba

## MCP

- verificar servidor
- validar transporte
- ejecutar:

```bash
python -m test.test_mcp
```

---

# Estado de implementación

| Componente | Estado |
|------------|--------|
| Dense Retrieval | ✅ |
| BM25 Retrieval | ✅ |
| Reciprocal Rank Fusion | ✅ |
| Re-ranking | ✅ |
| LangChain | ✅ |
| LangGraph | ✅ |
| MCP | ✅ |
| LangSmith | ✅ |
| Arize Phoenix | ✅ |
| Docker | ✅ |
| Kubernetes | ✅ |
| Kubernetes Secrets | ✅ |
| Health Checks | ✅ |

---

# Autor

**Gonzalo Matos**

Proyecto desarrollado como trabajo final de **AI Engineering**.

El sistema implementa una arquitectura modular preparada para producción basada en:

- Retrieval-Augmented Generation (RAG)
- Hybrid Search
- LangChain
- LangGraph
- Qdrant
- CrossEncoder
- MCP
- LangSmith
- Arize Phoenix
- Docker
- Kubernetes