from flask import *
from random import randint
import requests
import llm_api.client as client
app = Flask(__name__)
base = client.init()
#0 - чел 1 - ИИ
app.json.ensure_ascii = False
messages={'6494229':[[],[]]}

with open("char/system.md",encoding="UTF-8") as f:
    sysyem = f.read()

@app.get("/")
def index():
    if request.cookies.get("uid","no_id") == "no_id":
        return redirect(url_for("set_cookie"))
    out=f"<link rel=\"stylesheet\" href=\"{request.base_url}css\">"
    out+="<div id=\"messages\">"
    #out+=requests.get(request.base_url+"fetch", cookies={"uid":request.cookies.get("uid")}).text
    out+="</div>"
    out+="""<div class="inputd">
    <input type="text" id="inp" class="inp" placeholder="Сообщение..."></input>
    <button id="enter" onclick="enter()" class="inpb">↑</button>
    </div>"""
    out+=f"<script src=\"{request.base_url}js_update\"></script>"
    return out

    #return request.cookies.get("uid","no_id")
@app.get("/js_update")
def js_update():
    return send_file("UI/update.js", mimetype='text/javascript')

@app.get("/css")
def css():
    return send_file("UI/index.css")

@app.post("/add")
def fetch():
    global messages
    id = request.cookies.get("uid","no_id")
    messages[id][1].append('0'+str(request.json['content']))
    messages[id][0].append({"role":"user","content":str(request.json['content'])})
    #TODO: реализовать функцию
    chat = [{"role": "system", "content": sysyem}, *messages[id][0]]
    res = client.response(base, chat, messages[id][1])
    messages[id][1].append('1'+res)
    messages[id][0].append({"role":"assistant","content":res})
    return 'ok'

@app.get("/mes")
def mes():
    id = request.cookies.get("uid","no_id")
    res=[]
    for i in messages[id][1]:
        if i[0]=='0':#user
            res.append(f'''<div class="human">
        <p class="textmes">{i[1:]}</p>
        </div>''')
        else:
            res.append(f'''<div class="ai">
        <p class="textmes">{i[1:]}</p>
        </div>''')
    return jsonify(res)

@app.get("/set-cookie")
def set_cookie():
    if request.cookies.get("uid","no_id")=="no_id":
        res=make_response("ok!")
        res.set_cookie('uid',str(randint(10**6,10**7)),max_age=60*60*24*7)
        return redirect(url_for("index"))
    return "",400

if __name__ == "__main__":
    app.run()
