from ranking.reranker import rerank


def rank_context(query: str, documents):
    return rerank(query, documents)
