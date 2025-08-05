from fastapi import APIRouter
from fastapi import Request

app06 = APIRouter()

@app06.post('/items')
def item1(request: Request):
    print("URL:",request.url)
    print("客户端IP地址:",request.client.host)
    print("User agent:",request.headers.get('User-Agent'))
    return {
        'URL': request.url,
        'IP': request.client.host,
        'UserAgent': request.headers.get('User-Agent'),
    }