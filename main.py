from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from groq import Groq



app = Flask(__name__)
load_dotenv()
api_key = os.getenv("GROK_API_KEY")
client = Groq(api_key=api_key)
@app.route("/")
def hello_world():
    return render_template("index.html")
@app.route("/ask", methods=["POST"])
def ask():
    try:
        question = request.form.get("question")
        
        if not question:
            return jsonify({"error": "Please enter a question"}), 400

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=800
        )

        answer = response.choices[0].message.content.strip()
        return jsonify({"answer": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
@app.route("/summarize", methods=["POST"])
def summarize():
    email_text = request.form.get("email")
    prompt = f"summarize the following email in 2-3 sentences: {email_text}"

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "Act like an expert email assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=512
    )

    summary = response.choices[0].message.content.strip()
    return jsonify({"summary": summary})
    
if __name__ == "__main__":
    app.run(debug=True)