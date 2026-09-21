import random

from fastapi import FastAPI

from app.analyzer import analyze_text
from app.models import TextRequest


app = FastAPI(
    title="Wobble",
    version="0.1.0",
    descripti="An API for analyzing text and calculating useful writing statistics."
)

# Default
@app.get("/")
def root():
    return {"message": "Hello...this is wobble. I received your signal."}

# Health
@app.get("/health")
def health():
    return {"status": "ok"}

# Analyze
@app.post("/analyze")
def analyze(request: TextRequest):
    return analyze_text(request.text)


WOBBLE_MESSAGES = [
    "what do you want",
    "i was busy doing nothing",
    "oh. it's you.",
    "you could have just said hi",
    "yes?",
    "i'm wobbling. give me a second.",
    "congratulations. you found the useless endpoint.",
    "please stop poking me",
    "200 OK. emotionally? debatable.",
    "request received. personality not included.",
    "hello from the part of the API nobody asked for",
    "I could analyze your text, but you came here instead.",
    "this is not a bug. i'm just like this.",
]

@app.get("/wobble")
def wobble():
    return {
        "message": random.choice(WOBBLE_MESSAGES)
    }

