# Arquitectura

El sistema está dividido en módulos para facilitar mantenimiento y escalabilidad.

## Capas

- Retrieval: carga, chunking, embeddings y búsqueda
- Ranking: reordenamiento de resultados
- Orquestación: prompts, cadenas y pipeline con LangChain
- Agente: estado y flujo cíclico con LangGraph
- MCP: integración segura de herramientas externas
- Observabilidad: trazas, métricas y evaluación
- Despliegue: Docker, Kubernetes y serverless

## Flujo lógico

Usuario → API → Retrieval → Ranking → LangChain → LangGraph → MCP Tools → Observabilidad → Respuesta
