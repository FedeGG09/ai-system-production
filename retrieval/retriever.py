from pathlib import Path

DB_PATH = Path("data/chroma")


def get_retriever():
    try:
        from langchain_community.vectorstores import Chroma
    except Exception as exc:
        raise RuntimeError("Falta langchain-community o Chroma.") from exc

    from retrieval.embeddings import get_embeddings

    if not DB_PATH.exists():
        raise RuntimeError("La base vectorial no fue inicializada.")

    db = Chroma(
        persist_directory=str(DB_PATH),
        embedding_function=get_embeddings(),
    )
    return db.as_retriever(search_kwargs={"k": 5})
