from ranking.reranker import rerank


class Doc:
    def __init__(self, text):
        self.page_content = text


def test_rerank():
    docs = [Doc("LangChain orquesta"), Doc("Python retrieval")]
    ranked = rerank("Python", docs)
    assert ranked[0].page_content == "Python retrieval"
