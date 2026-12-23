import openai
import dotenv
import os
import json
from collections import deque
from llm_api import mcp_cl

messages = deque()

def init():
    '''Создаёт openai client и загружает модель'''
    dotenv.load_dotenv()
    model,key,base_url=os.getenv("MODEL"),os.getenv("API_KEY"),os.getenv("BASE_URL")
    client=openai.Client(
        api_key=key,
        base_url=base_url,
        timeout=500
    )
    return [client, model]

def response(c,messages:dict,real):
    '''Ну просто делает запрос в LLM'''
    ans=c[0].chat.completions.create(
        model=c[-1],
        messages=messages
        #temperature=0.8
    )
    messages.append({
        "role": "assistant",
        "content": ans.choices[0].message.content
    })
    res = mcp_cl.handle(c,real)
    while not(res is None):
        messages.append({
                "role":"assistant",
                "content": res
        })
        ans=c[0].chat.completions.create(
                    model=c[-1],
                    messages=messages
                )
        res = mcp_cl.handle(c,real)
        messages.append({
            "role": "assistant",
            "content": ans.choices[0].message.content
        })
    return ans.choices[0].message.content

def parse(ans:str):
    ans = json.loads(ans)
    if ans.get("debug") is not None:
        print(ans.get("debug"))
    if ans.get("need") == "skip":
        return None
    return ans