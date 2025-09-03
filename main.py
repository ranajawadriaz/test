from fastapi import FastAPI
from pydantic import BaseModel
from gemini import cooder

app=FastAPI(title='Cooder')

class req(BaseModel):
    prompt:str

@app.get('/')
def welcome():
    return {"message":'success'}

@app.post('/coode')
def comde(prp:req):
    response=cooder(prp.prompt)
    return {"message":response}
