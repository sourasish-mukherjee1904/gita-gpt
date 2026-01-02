# 🦚 Krishna GPT – Bhagavad Gita RAG Chatbot

Krishna GPT is a locally running AI chatbot that answers philosophical questions
using the **Bhagavad Gita** as its sole knowledge source.

It uses **Retrieval-Augmented Generation (RAG)** to ensure answers are grounded
directly in the Gita, not hallucinations.

---

## ✨ Features
- 📖 Answers strictly based on the Bhagavad Gita
- 🧠 Semantic search using sentence-transformer embeddings
- 🗂 Vector database powered by Qdrant
- 🤖 Gemini (Google) LLM for natural responses
- 💬 ChatGPT-style UI (local Flask app)

---

## 🛠 Tech Stack
- Python 3.10+
- LangChain (Core + Community)
- HuggingFace Embeddings
- Qdrant Vector Database
- Gemini (Google Generative AI)
- Flask (local web UI)

---

## 🚀 How It Works (RAG Pipeline)
1. Gita PDF is chunked into passages
2. Each chunk is embedded into vectors
3. Stored in Qdrant vector DB
4. User query → semantic search
5. Relevant verses retrieved
6. Gemini generates answer using only retrieved context

---

## 🖥 Run Locally

### 1. Clone repository
```bash
git clone https://github.com/<your-username>/gita-gpt.git
cd gita-gpt
