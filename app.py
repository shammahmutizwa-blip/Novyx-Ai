from flask import Flask, request, jsonify, render_template_string
import urllib.request, urllib.parse, json

app = Flask(__name__)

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

def try_get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0','Referer':'https://novyx-ai.onrender.com/'})
    with urllib.request.urlopen(req, timeout=25) as res:
        return res.read().decode('utf-8', errors='ignore')

def try_post(url, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=25) as res:
        j = json.loads(res.read().decode())
        return j['choices'][0]['message']['content']

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json.get('message','')
    system = 'You are Novyx AI, helpful friendly AI built by Shammah Mutizwa. Answer simply and clearly.'
    # Try 1 - Pollinations GET
    try:
        r = try_get('https://text.pollinations.ai/' + urllib.parse.quote(system + ' Question: ' + msg) + '?model=openai&referrer=novyx-ai')
        if r and len(r) > 5:
            return jsonify({'reply': r})
    except Exception as e:
        print('try1 fail', e)
    # Try 2 - Pollinations OpenAI endpoint
    try:
        payload = {"model":"openai","messages":[{"role":"system","content":system},{"role":"user","content":msg}]}
        r = try_post('https://text.pollinations.ai/openai', payload)
        if r:
            return jsonify({'reply': r})
    except Exception as e:
        print('try2 fail', e)
    # Try 3 - Pollinations new API
    try:
        payload = {"model":"openai","messages":[{"role":"system","content":system},{"role":"user","content":msg}]}
        r = try_post('https://gen.pollinations.ai/api/generate', payload)
        if r:
            return jsonify({'reply': r})
    except Exception as e:
        print('try3 fail', e)
    return jsonify({'reply': 'Yo, my brain is tired right now 😅 Try again in 30 seconds - Pollinations is busy. But I am Novyx AI built by Shammah Mutizwa!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
