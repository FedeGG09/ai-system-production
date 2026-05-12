from orquestacion.pipeline import ask


def agent_node(state):
    answer = ask(state["question"])
    return {
        "question": state["question"],
        "answer": answer,
        "iterations": state["iterations"] + 1,
    }
