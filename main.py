from flask import *
import secrets
import requests
import llm_api.client as client
import secrets
import threading
app = Flask(__name__)
base = client.init()
#0 - чел 1 - ИИ
app.json.ensure_ascii = False
messages={}
token = secrets.token_hex(16)

with open("char/system.md",encoding="UTF-8") as f:
    sysyem = f.read()
sysyem += "\n"
with open("char/tools.md",encoding="UTF-8") as f:
    sysyem += f.read()

@app.get("/")
def index():
    if request.cookies.get("uid","no_id") == "no_id":
        return redirect(url_for("set_cookie"))
    out=f"<head><title>Informatics - dods</title></head>"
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
    messages[id][0].append({"role":"user","content":"New message!"})#str(request.json['content'])
    #TODO: реализовать функцию
    chat = [{"role": "system", "content": sysyem}, *messages[id][0]]
    res,messages[id][0] = client.response(base, chat, messages[id][1],["http://127.0.0.1:5000/addai",token,id])
    '''print(res)
    for i in res:
        print(i)
        messages[id][1].append('1'+i)'''
    return '',200

@app.post("/addai")
def addai():
    global messages
    if request.json['key'] != token: return '',400
    id = request.json['uid']
    messages[id][1].append('1'+request.json['content'])
    return 'ok'


@app.get("/mes")
def mes():
    global messages
    id = request.cookies.get("uid","no_id")
    if not(id in messages):
        messages[id]=[[],[]]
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

@app.get("/mes1")
def mes1():
    return messages

@app.get("/set-cookie")
def set_cookie():
    global messages
    if True:#request.cookies.get("uid","no_id")=="no_id":
        res=make_response("""<!DOCTYPE html>
<html>
<head>
    <title>Перенаправление...</title>
</head>
<body>
    <p>Операция выполнена! Вы будете перенаправлены через 1 сек...</p>

    <script>
        setTimeout(function() {
            window.location.href = "/";
        }, 1000);
    </script>
</body>
</html>
""")
        c = str(secrets.token_urlsafe(16))
        res.set_cookie('uid',c,max_age=60*60*24*7)
        messages[c] = [[],[]]
        return res
    return "",400

if __name__ == "__main__":
    app.run()
