import json
import duckduckgo_search
import requests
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
def search(d):
    with duckduckgo_search.DDGS() as ddgs:
        return str(list(ddgs.text(d["keywords"], max_results=d["max"])))
def request(d):
    return str(requests.get(d["url"]).text)
tools={"open_chat":open_chat,"send":send,"search":search,"request":request}