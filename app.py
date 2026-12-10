import os, requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}"

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return "NOVYX AI is online 🧠"

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_text = request.json.get("message", "")
        prompt = f"You are Novyx AI, made by Shammah Mutizwa from Harare, Zimbabwe. You are smart, funny, helpful, like a brother. Keep answers short, WhatsApp style. User: {user_text}\nNovyx:"
        data = {"contents": [{"parts": [{"text": prompt}]}]}
        r = requests.post(URL, json=data, timeout=60)
        reply = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Novyx had a hiccup: {str(e)[:200]}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, threaded=True)

