from flask import Flask, request, jsonify, render_template_string
import urllib.request, urllib.parse, json, os

app = Flask(__name__)

KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-2.0-flash"
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}"

HTML = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Novyx AI</title>
<style>
body{background:#0f0f0f;color:white;font-family:sans-serif;margin:0;display:flex;flex-direction:column;height:100vh}
.header{padding:15px;text-align:center;border-bottom:1px solid #333;font-size:22px;font-weight:bold}
.header span{color:#a855f7}
#chat{flex:1;overflow-y:auto;padding:15px;display:flex;flex-direction:column;gap:10px}
.msg{max-width:85%;padding:10px 14px;border-radius:15px;line-height:1.5}
.user{background:#a855f7;align-self:flex-end}
.ai{background:#222;align-self:flex-start}
.input{display:flex;padding:10px;gap:10px;border-top:1px solid #333}
input{flex:1;padding:12px;border-radius:20px;border:none;outline:none;background:#222;color:white}
button{padding:12px 18px;border-radius:20px;border:none;background:#a855f7;color:white;font-weight:bold}
.small{text-align:center;color:#888;font-size:12px;padding:5px}
</style></head><body>
<div class="header">NOVYX <span>AI 🧠</span></div>
<div class="small">Built by Shammah Mutizwa</div>
<div id="chat"><div class="msg ai">Hey! I'm Novyx AI. Ask me anything! 🔥</div></div>
<div class="input"><input id="q" placeholder="Ask Novyx anything..."><button onclick="send()">Send</button></div>
<script>
async function send(){
 let q=document.getElementById('q'); if(!q.value) return;
 let chat=document.getElementById('chat');
 chat.innerHTML+='<div class="msg user">'+q.value+'</div>';
 let text=q.value; q.value='';
 let think=document.createElement('div'); think.className='msg ai'; think.innerText='Thinking...'; chat.appendChild(think); chat.scrollTop=chat.scrollHeight;
 let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:text})});
 let d=await r.json();
 think.innerText=d.reply;
 chat.scrollTop=chat.scrollHeight;
}
document.getElementById('q').addEventListener('keypress',e=>{if(e.key==='Enter') send()});
</script></body></html>
"""

def try_gemini(msg):
    system = 'You are Novyx AI, built by Shammah Mutizwa from Harare, Zimbabwe. Smart, funny, helpful. Keep answers short and clear, like WhatsApp style.'
    data = {"
