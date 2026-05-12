from orquestacion.chains import build_chain


def ask(question: str):
    chain = build_chain()
    llm = chain["llm"]
    system_prompt = chain["system_prompt"]

    prompt = f"{system_prompt}\n\nPregunta: {question}"
    response = llm.invoke(prompt)
    return getattr(response, "content", str(response))
