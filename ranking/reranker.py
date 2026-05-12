def rerank(query: str, documents):
    scored = []
    for doc in documents:
        content = getattr(doc, "page_content", str(doc))
        score = sum(1 for token in query.lower().split() if token in content.lower())
        scored.append((doc, score))

    scored.sort(key=lambda x: x[1], reverse=True)
    return [doc for doc, _ in scored]
