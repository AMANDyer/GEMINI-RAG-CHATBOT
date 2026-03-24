# build_index.py
from src.loader import load_and_chunk_pdf
from src.indexer import build_indexes
import pickle
import os

print("🚀 Building indexes for The State of Agentic Commerce Adoption PDF...")

chunks = load_and_chunk_pdf()

if not chunks:
    raise ValueError("No chunks created — something went wrong with text extraction.")

collection, bm25, _ = build_indexes(chunks)

# Save BM25 permanently
os.makedirs("indexes", exist_ok=True)
with open("indexes/bm25.pkl", "wb") as f:
    pickle.dump((bm25, chunks), f)

print("✅ Indexes built successfully! (Chroma vector DB + BM25 saved)")
print("You can now run: streamlit run app.py")
print("Your chatbot is now using the real 2026 Agentic Commerce survey!")