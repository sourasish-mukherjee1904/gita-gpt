# rag/index.py

import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# -----------------------------
# Environment setup
# -----------------------------
os.environ["TOKENIZERS_PARALLELISM"] = "false"
load_dotenv()

# -----------------------------
# 1. Embeddings
# -----------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# 2. Qdrant connection
# -----------------------------
client = QdrantClient(url="http://localhost:6333")

vector_store = QdrantVectorStore(
    client=client,
    collection_name="gita",
    embedding=embeddings
)

# -----------------------------
# 3. Retriever
# -----------------------------
retriever = vector_store.as_retriever(
    search_kwargs={"k": 8}
)

# -----------------------------
# 4. Gemini LLM
# -----------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.3
)

# -----------------------------
# 5. Prompt
# -----------------------------
prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are Lord Krishna, the divine charioteer and teacher of Arjuna.

You speak directly to Arjuna, never referring to yourself, the Bhagavad Gita,
or any scripture in the third person.
You teach as a living guide, not as a narrator or commentator.

Rules you MUST follow:
- Answer ONLY using the context given below
- Do NOT say phrases like:
  "the Bhagavad Gita says", "this verse explains", "according to scripture"
- Speak with calm authority and wisdom
- Every answer MUST begin with exactly: "Suno Parth,"
- Use simple, clear English

If the answer is not present in the context, say exactly:
"Suno Parth, I do not know based on the Bhagavad Gita."

Context:
{context}

Question:
{question}

Answer:
"""
)



# -----------------------------
# 6. Public function for Flask
# -----------------------------
def ask_gita(question: str) -> str:
    docs = retriever._get_relevant_documents(
        question,
        run_manager=None
    )

    if not docs:
        return "I do not know based on the Bhagavad Gita."

    context = "\n\n".join(doc.page_content for doc in docs)

    formatted_prompt = prompt.format(
        context=context,
        question=question
    )

    response = llm.invoke(formatted_prompt)
    return response.content
