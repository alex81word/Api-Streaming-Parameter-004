"""Ejemplo de chat con Anthropic Messages API: contexto y streaming.

Requisitos:
    python -m pip install anthropic python-dotenv

Configuración:
    Define ANTHROPIC_API_KEY en el entorno o en un archivo .env junto a este script.

Ejecución:
    python Anthropic_API_Streaming_Parametros.py

Nota sobre temperature:
    El notebook de origen pasa temperature a Messages.create(). El SDK de
    Anthropic instalado en este entorno (2.6.0) no acepta ese argumento y
    produce TypeError. Este ejemplo usa los parámetros admitidos y documenta
    el hallazgo en vez de presentar una llamada rota como código funcional.

Cada mensaje enviado genera una solicitud a la API y puede generar cargos.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from anthropic import APIError, Anthropic
from dotenv import load_dotenv

DEFAULT_MODEL = "claude-sonnet-5-6"
MAX_TOKENS = 500
SYSTEM_PROMPT = "Responde en español, con claridad y de forma concisa."


def selected_model() -> str:
    """Devuelve el modelo configurado, o el valor predeterminado vigente."""
    return os.getenv("ANTHROPIC_MODEL", DEFAULT_MODEL)


def create_client() -> Anthropic:
    """Carga la clave localmente y crea el cliente sin exponer credenciales."""
    load_dotenv()
    load_dotenv(Path(__file__).resolve().with_name(".env"), override=False)

    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError(
            "Falta ANTHROPIC_API_KEY. Configúrala en el entorno o en un .env local."
        )

    return Anthropic()


def stream_reply(
    client: Anthropic,
    messages: list[dict[str, str]],
    *,
    system: str = SYSTEM_PROMPT,
) -> str:
    """Imprime una respuesta progresivamente y devuelve el texto completo."""
    with client.messages.stream(
        model=selected_model(),
        max_tokens=MAX_TOKENS,
        system=system,
        messages=messages,
    ) as stream:
        for text_chunk in stream.text_stream:
            print(text_chunk, end="", flush=True)
        final_message = stream.get_final_message()

    return "".join(
        block.text
        for block in final_message.content
        if getattr(block, "type", None) == "text"
    )


def run_chat() -> None:
    """Ejecuta un chat por terminal y conserva el historial entre turnos."""
    client = create_client()
    messages: list[dict[str, str]] = []
    print(f"Chat Anthropic ({selected_model()}). Escribe 'salir' para terminar.\n")

    while True:
        try:
            user_text = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChat finalizado.")
            return

        if user_text.lower() in {"salir", "exit", "quit"}:
            print("Chat finalizado.")
            return
        if not user_text:
            continue

        messages.append({"role": "user", "content": user_text})
        print("Claude: ", end="", flush=True)
        try:
            answer = stream_reply(client, messages)
        except APIError as error:
            messages.pop()
            print(f"\nError de la API: {error}\n")
            continue

        messages.append({"role": "assistant", "content": answer})
        print("\n")


if __name__ == "__main__":
    try:
        run_chat()
    except RuntimeError as error:
        raise SystemExit(str(error)) from error
