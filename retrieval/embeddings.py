import os


def get_embeddings():
    try:
        from langchain_openai import OpenAIEmbeddings
    except Exception as exc:
        raise RuntimeError("Falta langchain-openai.") from exc

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY no configurada.")

    return OpenAIEmbeddings()
