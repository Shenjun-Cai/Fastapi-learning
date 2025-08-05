import uvicorn
from fastapi import FastAPI
from fastapi import Request
from fastapi.middleware.cors import  CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# @app.middleware("http")
#async def MYCORSMiddleware(request: Request, call_next):  # 跨域请求
 #   response = await call_next(request)
  #  response.headers["Access-Control-Allow-Origin"] = "*"
   # return response


@app.get("/item/{item_id}")
def get_item(item_id: int):
    print("get_item函数执行")
    return {
        "item_id": item_id
    }


if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8030, reload=True,
                workers=1)