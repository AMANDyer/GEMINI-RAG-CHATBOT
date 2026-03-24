# src/loader.py
import fitz  # PyMuPDF
import os

def load_and_chunk_pdfs(pdf_paths):
    """Load multiple PDFs and create overlapping chunks"""
    text = ""
    total_pages = 0
    for path in pdf_paths:
        doc = fitz.open(path)
        for page in doc:
            text += page.get_text("text") + "\n"
            total_pages += 1
        doc.close()
    
    print(f"✅ Loaded {len(pdf_paths)} PDFs ({total_pages} pages) | {len(text)} characters")
    
    # Overlapping chunks
    words = text.split()
    chunks = []
    for i in range(0, len(words), 400):
        chunk = " ".join(words[i:i + 600])
        if chunk.strip():
            chunks.append(chunk)
    
    print(f"✅ Created {len(chunks)} chunks")
    return chunks