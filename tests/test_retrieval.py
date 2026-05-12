from retrieval.chunking import split_text


def test_split_text():
    chunks = split_text("hola mundo")
    assert len(chunks) >= 1
