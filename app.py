# app.py
import streamlit as st
import os
from src.loader import load_and_chunk_pdfs
from src.indexer import build_indexes
from src.retriever import retrieve
from src.llm import generate_answer
from src.config import MODEL_NAME

st.set_page_config(page_title="Dynamic RAG Chatbot", layout="wide")
st.title("🧠 Dynamic PDF RAG Chatbot (Upload Any PDF)")
st.caption(f"Using {MODEL_NAME} • Multi-PDF Support • Live Token Pricing • BM25 + Re-rank")

# Sidebar
with st.sidebar:
    st.header("📤 Upload Knowledge Base")
    uploaded_files = st.file_uploader(
        "Upload one or more PDF files", 
        type="pdf", 
        accept_multiple_files=True,
        help="You can upload multiple PDFs at once"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🚀 Build Knowledge Base", type="primary", use_container_width=True):
            if uploaded_files:
                with st.spinner("Extracting text and building indexes..."):
                    os.makedirs("data/uploaded", exist_ok=True)
                    pdf_paths = []
                    for file in uploaded_files:
                        save_path = f"data/uploaded/{file.name}"
                        with open(save_path, "wb") as f:
                            f.write(file.getbuffer())
                        pdf_paths.append(save_path)
                    
                    chunks = load_and_chunk_pdfs(pdf_paths)
                    collection, bm25, chunks = build_indexes(chunks)
                    
                    # Store in session state for super-fast reloading
                    st.session_state.collection = collection
                    st.session_state.bm25 = bm25
                    st.session_state.chunks = chunks
                    st.session_state.pdf_count = len(uploaded_files)
                    
                    st.success(f"✅ Successfully built from {len(uploaded_files)} PDF(s) ({len(chunks)} chunks)")
            else:
                st.error("Please upload at least one PDF file")
    
    with col2:
        if st.button("🗑️ Clear Knowledge Base", use_container_width=True):
            for key in ["collection", "bm25", "chunks", "pdf_count"]:
                st.session_state.pop(key, None)
            st.success("Knowledge base cleared. Upload new PDFs.")

# Main Chat Area
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask questions about your uploaded PDFs..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        if "collection" not in st.session_state:
            st.warning("⚠️ Please upload PDFs and click 'Build Knowledge Base' first!")
        else:
            with st.spinner("Searching documents + generating answer..."):
                context = context = retrieve(prompt, 
                   st.session_state.collection, 
                   st.session_state.bm25, 
                   st.session_state.chunks)
                history = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-6:]])
                answer, in_t, out_t, cost = generate_answer(prompt, context, history)
                
                st.markdown(answer)
                st.success(f"✅ Tokens: {in_t:,} in + {out_t:,} out | Cost: ${cost:.6f}")
                
                with st.expander("📑 Retrieved Context (Top 5 chunks)"):
                    st.text(context[:1800] + "..." if len(context) > 1800 else context)
    
    st.session_state.messages.append({"role": "assistant", "content": answer})