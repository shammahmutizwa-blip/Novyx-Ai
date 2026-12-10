import os, requests, time, json
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}"

# Load memory
try:
    with open("memory.json") as f:
        memory = json.load(f)
except:
    memory = []

def ask_novyx(user_text):
    # Keep last 6 messages for context
    history = ""
    for m in memory[-6:]:
        history += f"{m['role']}: {m['text']}\n"

    prompt = f"""You are Novyx AI, made by Shammah Mutizwa from Harare, Zimbabwe.
You are smart, funny, helpful, and you know Shammah wants to be a CT surgeon.
Keep answers short and clear, like WhatsApp style.

Conversation so far:
{history}
User: {user_text}
Novyx:"""

    data = {"contents": [{"parts": [{"text": prompt}]}]}

    for attempt in range(3):
        try:
            r = requests.post(URL, json=data, timeout=60)
            if r.status_code == 200:
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            else:
                return f"Error {r.status_code}: {r.text[:200]}"
        except:
            time.sleep(3)
    return "Network cut, try again."

print("NOVYX AI is online. Type 'exit' to stop.\n")

while True:
    user = input("You: ")
    if user.lower() in ["exit", "quit", "bye"]:
        print("Novyx: See you soon, future CT surgeon. 🧠")
        break

    reply = ask_novyx(user)
    print(f"\nNovyx: {reply}\n")

    memory.append({"role": "You", "text": user})
    memory.append({"role": "Novyx", "text": reply})
    with open("memory.json", "w") as f:
        json.dump(memory, f)
