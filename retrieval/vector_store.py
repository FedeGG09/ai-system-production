from pathlib import Path

DB_PATH = Path("data/chroma")


def create_vector_store(texts):
    try:
        from langchain_community.vectorstores import Chroma
    except Exception as exc:
        raise RuntimeError("Falta langchain-community o Chroma.") from exc

    from retrieval.embeddings import get_embeddings

    DB_PATH.mkdir(parents=True, exist_ok=True)
    embeddings = get_embeddings()

    db = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        persist_directory=str(DB_PATH),
    )
    db.persist()
    return db
