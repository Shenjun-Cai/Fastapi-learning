import uvicorn
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi import Request


app = FastAPI()

templates = Jinja2Templates(directory="templates")
@app.get("/index")
def index(request: Request):
    name = 'root'
    books=["金瓶梅", "聊斋", "剪灯新话", "国色天香"]
    return templates.TemplateResponse("index.html", context={"request": request, "name": name, "books": books})
# context上下文是一个字典，里面一定要有request对象

if __name__ == "__main__":
    uvicorn.run('main:app', port=8090,reload=True)



