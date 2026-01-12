from fastapi import FastAPI, HTTPException
import ollama
from llama_index import load_index_from_disk
from llama_index.query_engine import QueryEngine
import os

app = FastAPI()

OLLAMA_MODEL = "allenai/tulu-7b-q4_K_M"
BOOK_INDEX_DIR = "books/book_index"

try:
    from llama_index import load_index_from_disk
    index = load_index_from_disk(BOOK_INDEX_DIR)
    query_engine = index.as_query_engine()
except Exception:
    index = None
    query_engine = None

def ask_tulu_with_context(question: str) -> str:
    context = ""
    if index and query_engine:
        book_context = query_engine.query(question)
        if book_context:
            context = f"[Book Context]: {book_context[:400]}..."
    prompt = f"""
You are an expert in React, TypeScript, TailwindCSS, Zustand, and Axios.
Context: {context}

Question: {question}
Answer:
"""
    try:
        response = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[
                {"role": "system", "content": prompt.split("\\n\\n", 1)[0]},
                {"role": "user", "content": prompt.split("\\n\\n", 1)[1]},
            ],
            stream=False
        )
        if response and response[0].get("content"):
            return response[0]["content"].strip()
        return "Sorry, I couldn't answer."
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/assistant")
def code_assistant(question: str):
    answer = ask_tulu_with_context(question)
    return {"answer": answer}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
