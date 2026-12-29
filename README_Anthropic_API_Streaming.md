# Anthropic Messages API: chat y streaming

Ejemplo de portafolio en Python que muestra configuración segura del cliente, una conversación con historial, streaming de texto y recuperación del mensaje completo.

## Requisitos y ejecución

- Python 3.10 o posterior.
- Instala `anthropic` y `python-dotenv`.
- Define `ANTHROPIC_API_KEY` en el entorno o en un archivo `.env` junto al script. **No publiques `.env`.**
- Ejecuta `Anthropic_API_Streaming_Parametros.py` desde terminal. Escribe `salir` para finalizar.
- Opcionalmente configura `ANTHROPIC_MODEL`; el ejemplo usa `claude-sonnet-5-6` por defecto.

Cada turno hace una solicitud a Anthropic y puede generar cargos. No se incluye clave de API ni es necesario publicar outputs del notebook.

## Qué demuestra

- `Anthropic` SDK y Messages API.
- Historial multi-turno en formato `user` / `assistant`.
- Streaming mediante `client.messages.stream()` y `text_stream`.
- Obtención del objeto final con `get_final_message()`.
- Manejo de errores de API sin contaminar el historial.
- Configuración de secretos vía entorno o `.env` local.

## Validación

La sintaxis y el flujo de streaming se verificaron con un cliente simulado, sin llamar a la API ni generar cargos. Una respuesta real requiere una clave activa y saldo/acceso habilitado en Anthropic.

## Nota técnica: temperatura

El notebook de origen incluía `temperature` en `messages.create()`. En el SDK Anthropic 2.6.0 instalado para esta revisión, `Messages.create()` no acepta ese argumento y arroja `TypeError`. El ejemplo funcional lo omite deliberadamente; no se presenta esa llamada incompatible como ejecutable.
