# search_engine.py: finds clauses by meaning. It has no screen of its own.
# The Search, Ask and Agent pages all borrow the functions in here.
import json
import numpy as np
import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"
EMBED_MODEL = "gemini-embedding-001"
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def load_clauses():
    with open("clauses.json", encoding="utf-8") as f:
        return json.load(f)

def embed(texts):
    """Turn each text into a list of numbers that captures its meaning."""
    result = client.models.embed_content(model=EMBED_MODEL, contents=texts)
    vectors = np.array([e.values for e in result.embeddings], dtype=float)
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

@st.cache_data(show_spinner="Indexing the clauses...")
def index_clauses(texts):
    return embed(texts)

def search(question, top=3):
    """Return the clauses closest in meaning to the question, best first."""
    clauses = load_clauses()
    vectors = index_clauses([c["title"] + ". " + c["text"] for c in clauses])
    scores = vectors @ embed([question])[0]
    best = np.argsort(scores)[::-1][:top]
    return [{**clauses[i], "score": round(float(scores[i]), 3)} for i in best]
