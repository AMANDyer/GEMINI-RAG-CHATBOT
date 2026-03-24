# 🧠 Dynamic Gemini RAG Chatbot

**Upload any PDF(s) → Instant hybrid RAG chatbot with live token pricing**

A modern, fast, and fully dynamic Retrieval-Augmented Generation (RAG) chatbot built with Google Gemini. Upload any number of PDFs in the UI, click "Build", and start chatting with perfect context retrieval.

---

## ✨ Features

- **Dynamic Multi-PDF Upload** — Upload 1 or many PDFs directly in the Streamlit sidebar
- **Smart Hybrid Retrieval** (Latest sequence):
  - BM25 → Top **50** candidates (high recall)
  - Vector Search → Top **10** candidates (semantic match)
  - CrossEncoder Re-ranker → Scores all candidates
  - **Final Top 3** chunks sent to Gemini (best quality + low cost)
- **Live Token Pricing** — Shows exact input/output tokens + real cost in USD
- **Session Caching** — Blazing fast reloads (under 2 seconds)
- **Clean Modular Code** — Easy to learn and extend
- **Handles Heavy PDFs** — Tested with 108-page McKinsey report and 457-page Stanford AI Index

---

## 🛠 Tech Stack

| Component              | Technology                          |
|------------------------|-------------------------------------|
| LLM                    | Gemini 2.5 Flash                   |
| Frontend               | Streamlit                          |
| Vector DB              | Chroma (Ephemeral)                 |
| Sparse Retrieval       | BM25 (rank-bm25)                   |
| Re-ranker              | CrossEncoder (ms-marco-MiniLM-L-6-v2) |
| Embeddings             | all-MiniLM-L6-v2                   |
| PDF Extraction         | PyMuPDF (fitz)                     |
| Secrets                | python-dotenv                      |

---

## 📁 Project Structure

```
gemini-rag-chatbot/
├── app.py                     # Main Streamlit UI
├── requirements.txt
├── .env                       # ← Your GEMINI_API_KEY here
├── data/
│   └── uploaded/              # Temporarily saved PDFs
├── src/
│   ├── config.py
│   ├── loader.py
│   ├── indexer.py
│   ├── retriever.py           # ← 50→10→Top3 re-ranking logic
│   ├── llm.py
│   └── utils.py
└── README.md
```

---

## 🚀 Installation & Setup

### 1. Clone / Download the project
```bash
git clone <your-repo>
cd gemini-rag-chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your Gemini API key
Create `.env` file:
```env
GEMINI_API_KEY=AIzaSyYourRealKeyHere
```

### 4. Run the app
```bash
streamlit run app.py
```

---

## 📖 How to Use

1. Open the app in browser
2. Go to **sidebar** → Upload one or more PDFs
3. Click **"🚀 Build Knowledge Base"** (takes 5–30 seconds depending on PDF size)
4. Start chatting!
5. Use **"🗑️ Clear Knowledge Base"** to switch topics

**Example questions** (after uploading McKinsey report):
- "What is the adoption score for Agentic AI?"
- "How much equity investment went into AI in 2024?"
- "Summarize the three main categories of trends"

---

## 🔧 How Retrieval Works (Latest Flow)

```
User Query
   ↓
1. BM25 → Top 50 candidates
2. Vector Search → Top 10 candidates
3. Combine + Deduplicate
4. CrossEncoder Re-ranker → Score all
5. Return ONLY Top 3 best chunks
   ↓
Sent to Gemini 2.5 Flash + live pricing
```

This gives **maximum precision** while keeping prompts short and cheap.

---

## 🛠 Troubleshooting

| Issue                              | Solution |
|------------------------------------|--------|
| `bm25.pkl not found`               | Delete `indexes/` folder and rebuild |
| Slow first build                   | Normal — happens only once per upload |
| No text extracted from PDF         | Use clean text PDFs (McKinsey works perfectly) |
| Model not found                    | Use `gemini-2.5-flash` in `config.py` |

---

## 🎯 Future Improvements (Optional)

- Add persistent Chroma DB
- Progress bar for very large PDFs
- Export chat history
- Multi-model selector (Gemini 2.5 Pro / Flash)
- Docker support

---

**Made with ❤️ for learning RAG + Gemini**
