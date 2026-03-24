# src/retriever.py
from sentence_transformers import CrossEncoder

# Re-ranker loaded once (cached)
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def retrieve(query: str, collection, bm25, chunks):
    """Re-ranking sequence: BM25 top 50 + Vector top 10 → Re-rank → Top 3"""
    
    # 1. BM25 - top 50 (high recall)
    bm25_scores = bm25.get_scores(query.split())
    bm25_top_idx = bm25_scores.argsort()[-50:][::-1]
    bm25_docs = [chunks[i] for i in bm25_top_idx]
    
    # 2. Vector search - top 10 (semantic match)
    results = collection.query(query_texts=[query], n_results=10)
    vector_docs = results["documents"][0]
    
    # 3. Combine + remove duplicates
    candidates = list(dict.fromkeys(bm25_docs + vector_docs))
    
    # 4. Re-rank all candidates
    scores = reranker.predict([[query, doc] for doc in candidates])
    sorted_idx = scores.argsort()[::-1]
    
    # 5. Return ONLY top 3 (best precision)
    top_docs = [candidates[i] for i in sorted_idx[:3]]
    
    return "\n\n".join(top_docs)