from flask import Flask, render_template, request, jsonify
from rag.index import ask_gita

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# 🔑 THIS is where your HTML gets the answer
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("message", "")

    if not question.strip():
        return jsonify({"reply": "Ask sincerely, Parth."})

    # 🔥 RAG CALL (Qdrant → Gemini)
    answer = ask_gita(question)

    return jsonify({"reply": answer})

if __name__ == "__main__":
    app.run(debug=True)
