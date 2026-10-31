import openai
import dotenv
import os
import json

def init():
    '''Создаёт openai client и загружает модель'''
    dotenv.load_dotenv()
    model,key,base_url=os.getenv("MODEL"),os.getenv("API_KEY"),os.getenv("BASE_URL")
    client=openai.Client(
        api_key=key,
        base_url=base_url,
        timeout=5
    )
    return client, model

def response(client:openai.Client,messages:dict,model:str):
    '''Ну просто делает запрос в LLM'''
    ans=client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=2
    )
    return ans.choices[0].message.content

def parse(ans:str):
    ans = json.loads(ans)
    if ans.get("debug") is not None:
        print(ans.get("debug"))
    if ans.get("need") == "skip":
        return None
    return ans