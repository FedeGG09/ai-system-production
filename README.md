# AI System in Production

Repositorio base para un sistema de IA en producción con:

- RAG para recuperación de contexto
- LangChain para orquestación
- LangGraph para agentes con estado y flujos cíclicos
- MCP para integrar herramientas externas de forma segura
- LangSmith / Arize Phoenix para trazas, métricas y evaluación
- Docker / Kubernetes / Serverless para despliegue

## Qué hace este proyecto

Este repositorio organiza una arquitectura modular para construir un asistente de IA listo para producción. La idea es separar cada responsabilidad en una carpeta distinta para que el sistema sea más fácil de mantener, probar y escalar.

### Flujo general

1. Se cargan documentos o fuentes de datos.
2. Se generan chunks y embeddings.
3. Se recupera contexto con búsqueda semántica.
4. Se reordena el contexto con un reranker.
5. LangChain orquesta prompts, herramientas y llamadas al modelo.
6. LangGraph permite decisiones iterativas con estado.
7. MCP expone herramientas externas con control y validación.
8. LangSmith y Arize Phoenix registran trazas, métricas y evaluaciones.
9. El sistema se despliega en Docker, Kubernetes o serverless.

## Estructura

- `retrieval/`: ingestión, chunking, embeddings y búsqueda
- `ranking/`: re-ranking de resultados
- `orquestacion/`: cadenas, prompts y pipeline principal con LangChain
- `agente/`: estado y grafo del agente con LangGraph
- `adaptadores_mcp/`: servidor y políticas seguras para herramientas
- `observabilidad/`: LangSmith, Phoenix, métricas y alertas
- `despliegue/`: Docker, Kubernetes y serverless
- `api/`: API principal para exponer el sistema
- `docs/`: arquitectura, decisiones, métricas y runbook
- `scripts/`: setup, deploy y smoke tests
- `tests/`: pruebas básicas

## Cómo correrlo localmente

### 1) Crear entorno e instalar dependencias

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2) Configurar variables de entorno

Copiá `.env.example` a `.env` y completá tus claves.

### 3) Ejecutar la API

```bash
uvicorn api.main:app --reload
```

### 4) Ejecutar ingestión

```bash
python retrieval/ingest.py
```

### 5) Probar el sistema

```bash
pytest
```

## Endpoints

- `GET /health` → estado del servicio
- `POST /chat` → consulta principal del asistente

## Observabilidad

El proyecto deja preparado el espacio para:
- tracing de LangSmith
- evaluación y experimentación
- métricas de latencia, costo, uso de tokens y calidad
- integración con Arize Phoenix para análisis de comportamiento

## Despliegue

Se incluyen archivos de ejemplo para:
- Docker
- Kubernetes
- Serverless

## GitHub

Encontrás la guía para subirlo a GitHub en `GITHUB_UPLOAD.md`.
