from fastapi import FastAPI

from orquestacion.pipeline import ask

app = FastAPI(title="AI System in Production")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(payload: dict):
    question = payload.get("question", "")
    if not question:
        return {"error": "Missing question"}

    response = ask(question)
    return {"response": response}
