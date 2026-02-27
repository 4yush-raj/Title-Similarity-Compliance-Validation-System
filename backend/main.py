from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os
from pathlib import Path

from backend.rules import rule_check
from backend.similarity import string_similarity
from backend.embeddings import semantic_similarity

app = FastAPI()

# Enable CORS for frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get the path to titles.csv relative to this script
backend_dir = Path(__file__).parent
csv_path = backend_dir / "data" / "titles.csv"

# Load titles from CSV
titles = pd.read_csv(csv_path)["title"].tolist()

@app.get("/")
def root():
    return {
        "message": "Title Verification API",
        "endpoints": {
            "POST /verify": "Verify a title",
            "GET /docs": "Interactive API docs"
        },
        "status": "running"
    }

@app.post("/verify")
def verify_title(data: dict):
    title = data["title"]

    ok, msg = rule_check(title)
    if not ok:
        return {"status": "REJECTED", "reason": msg, "probability": 0}

    if not titles:
        return {
            "status": "ACCEPTABLE",
            "reason": "No existing titles to compare",
            "probability": 100
        }

    max_string = max(string_similarity(title, t) for t in titles)
    semantic = semantic_similarity(title, titles)

    max_similarity = max(max_string / 100, semantic)
    probability = int((1 - max_similarity) * 100)

    if max_similarity > 0.75:
        return {
            "status": "REJECTED",
            "reason": "Too similar to existing title",
            "probability": probability
        }

    return {
        "status": "ACCEPTABLE",
        "reason": "Title is unique",
        "probability": probability
    }