import openai
import dotenv
import os
import json
from collections import deque
from llm_api import mcp_cl
import ast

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
    new = []
    ans=c[0].chat.completions.create(
        model=c[-1],
        messages=messages
        #temperature=0.8
    )
    messages.append({
        "role": "assistant",
        "content": ans.choices[0].message.content
    })
    res = mcp_cl.handle(ans.choices[0].message.content,real)
    while not(res is None):
        print(res)
        messages.append({
                "role":"user",
                "content": res
        })
        try:
            r = ast.literal_eval(res)
            if r.get("added") is not None:
                new.append(r["added"])
        except:
            ...
        print(ans.choices[0].message.content)
        ans=c[0].chat.completions.create(
                model=c[-1],
                messages=messages
        )
        res = mcp_cl.handle(ans.choices[0].message.content,real)
        messages.append({
            "role": "assistant",
            "content": ans.choices[0].message.content
        })
    return messages#ans.choices[0].message.content

def parse(ans:str):
    ans = json.loads(ans)
    if ans.get("debug") is not None:
        print(ans.get("debug"))
    if ans.get("need") == "skip":
        return None
    return ans