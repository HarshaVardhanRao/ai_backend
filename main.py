from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq
import os
from dotenv import load_dotenv

app = FastAPI()

load_dotenv()

client = Groq(api_key = os.getenv("Groq_API_KEY"))

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message":"AI backend running -->>"}

@app.post("/chat")
def chat(req:ChatRequest):
    completion = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages = [
            {"role": "system", "content": "You are a helpful AI teacher assisting highschool student"},
            {"role":"user", "content": req.message}
        ]
    )

    return {
        "message":completion.choices[0].message.content
    }
