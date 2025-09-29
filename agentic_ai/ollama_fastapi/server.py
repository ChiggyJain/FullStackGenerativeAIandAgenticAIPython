
from fastapi import FastAPI
import ollama

app = FastAPI()

@app.get("/")
def read_root():
    return {"Message":"Hello World!"}

@app.get("/ollama_chat")
def ollama_chat(message:str):
    response = ollama.chat(
        model="gemma3",
        messages=[
            {
                "role":"user",
                "content":message
            }
        ]
    )
    return {"Response": response["message"]["content"]}

