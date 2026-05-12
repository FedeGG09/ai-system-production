from pathlib import Path

from retrieval.chunking import split_text
from retrieval.vector_store import create_vector_store


def main():
    knowledge_path = Path("data/raw/knowledge.txt")
    if not knowledge_path.exists():
        raise FileNotFoundError("No existe data/raw/knowledge.txt")

    text = knowledge_path.read_text(encoding="utf-8")
    chunks = split_text(text)
    create_vector_store(chunks)
    print("Ingestión completada.")


if __name__ == "__main__":
    main()
