import openai
import dotenv
import os
import json
from collections import deque
from llm_api import mcp_cl
import ast
import requests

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

def response(c,messages:dict,real,req_data):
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
                requests.post(
                    req_data[0],
                    json={
                        "uid":req_data[2],
                        "key":req_data[1],
                        "content":r["added"]
                    }
                )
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
    return new,messages#ans.choices[0].message.content