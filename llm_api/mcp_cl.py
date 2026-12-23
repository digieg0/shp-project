import json
real = []
def handle(s,c):
    global real
    real = c
    js = json.loads(s)
    print(js)
    if js.get("need") == "skip":
        return None
    if js.get("need") == "tool":
        if js.get("tool_name") in tools:
            return tools[js.get("tool_name")](js.get("arguments"))
    return "Error!"
def open_chat(d):
    return str(real)
def send(d):
    return str({"added":d["content"]})
tools={"open_chat":open_chat,"send":send}