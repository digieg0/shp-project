import json
real = []
def handle(s,c):
    global real
    real = c
    js = json.dumps(s)
    if js.get("need") == "skip":
        return None
    if js.get("need") == "tool":
        if js.get("tool_name") in tools:
            return tools[js.get("tool_name")](js.get("arguments"))
def open_chat():
    return real
tools={"open_chat":open_chat}