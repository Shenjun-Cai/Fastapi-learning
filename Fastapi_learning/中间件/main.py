import uvicorn
from fastapi import FastAPI
import time
from fastapi import Request
from fastapi.responses import Response

app = FastAPI()

@app.middleware("http")
async def m2(request: Request,call_next):
    # 请求代码块
    print("m2 request")
    response = await call_next(request)

    #响应代码块
    print("m2 response")
    return response

@app.middleware("http")
async def m1(request: Request,call_next):
    print("m1 request")
    #if request.client.host == '127.0.0.1':  # 黑名单，限制ip
        #return Response(status_code=404,content="404 Not Found")

    #if request.url.path == '/user':  # 限制路径
        #return Response(status_code=404,content="404 Not Found")
    start = time.time()


    response = await call_next(request)

    end = time.time()
    response.headers["X-Total-Time"] = str(end - start)
    print("m1 response")
    return response

@app.get("/user")
def get_user():
    print("get_user函数执行")
    time.sleep(3)
    return {
        "user": "current user"
    }


@app.get("/item/{item_id}")
def get_item(item_id: int):
    print("get_item函数执行")
    return {
        "item_id": item_id
    }


if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8030, reload=True,
                workers=1)
