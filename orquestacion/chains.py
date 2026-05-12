import os

from orquestacion.prompts import SYSTEM_PROMPT


def build_chain():
    try:
        from langchain_openai import ChatOpenAI
    except Exception as exc:
        raise RuntimeError("Falta langchain-openai.") from exc

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY no configurada.")

    llm = ChatOpenAI(model="gpt-4o-mini")
    return {
        "llm": llm,
        "system_prompt": SYSTEM_PROMPT,
    }
