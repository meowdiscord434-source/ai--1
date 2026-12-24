from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='AI-#1')

class ChatRequest(BaseModel):
    message: str

@app.get('/')
def root():
    return {'status':'AI-#1 online'}

@app.post('/chat')
def chat(data: ChatRequest):
    return {'response': f'AI received: {data.message}'}
