# src/indexer.py
from sentence_transformers import SentenceTransformer
import chromadb
from rank_bm25 import BM25Okapi

def build_indexes(chunks):
    chroma_client = chromadb.EphemeralClient()
    
    # 🔥 FIXED: Delete old collection if it exists (allows unlimited re-builds)
    try:
        chroma_client.delete_collection("dynamic_rag")
    except:
        pass  # first time — no collection yet
    
    collection = chroma_client.create_collection("dynamic_rag")
    
    # Build vector index
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = embedder.encode(chunks, normalize_embeddings=True).tolist()
    
    collection.add(
        documents=chunks,
        ids=[str(i) for i in range(len(chunks))],
        embeddings=embeddings
    )
    
    # Build BM25
    tokenized = [doc.split() for doc in chunks]
    bm25 = BM25Okapi(tokenized)
    
    return collection, bm25, chunks