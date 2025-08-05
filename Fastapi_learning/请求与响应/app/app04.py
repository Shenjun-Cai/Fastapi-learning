from fastapi import APIRouter
from fastapi import Form

app04 = APIRouter()

@app04.post('/regin')
def data(username:str=Form(),password:str=Form()):
    print(username,password)
    return username,password