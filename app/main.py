from fastapi import FastAPI

from app.analyzer import analyze_text
from app.models import TextRequest


app = FastAPI(
    title="Text Stats API",
    version="0.1.0",
    descripti="An API for analyzing text and calculating useful writing statistics."
)

@app.get("/")
def root():
    return {"message": "Text Stats API is running!"}


@app.post("/analyze")
def analyze(request: TextRequest):
    return analyze_text(request.text)

    