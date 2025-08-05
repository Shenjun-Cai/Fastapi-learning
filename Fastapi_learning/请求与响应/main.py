from importlib import reload

from fastapi import FastAPI
import uvicorn
from fastapi.staticfiles import StaticFiles

from app.app01 import app01
from app.app02 import app02
from app.app03 import app03
from app.app04 import app04
from app.app05 import app05
from app.app06 import app06
from app.app07 import app07


app = FastAPI()

app.mount(path="/static",
    app=StaticFiles(directory='static')
    ) # 访问就是id加域名加/static/具体文件名
# 存放静态文件

app.include_router(app01,prefix="/app01",tags=["1 路劲参数"])
app.include_router(app02,prefix="/app02",tags=["2 查询参数"])
app.include_router(app03,prefix="/app03",tags=["3 请求体数据"])
app.include_router(app04,prefix="/app04",tags=["4 Form表单数据"])
app.include_router(app05,prefix="/app05",tags=["5 文件上传"])
app.include_router(app06,prefix="/app06",tags=["6 request对象"])
app.include_router(app07,prefix="/app06",tags=["7 响应模型参数"])

if __name__ == "__main__":
    uvicorn.run("main:app", port=8081, reload=True)