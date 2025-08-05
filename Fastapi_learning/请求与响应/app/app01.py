from fastapi import APIRouter

app01 = APIRouter()

@app01.get('/user/1')
def user1():
    return {'user_id': 'root user'} # 如果执行/user/1 则会优先执行这个函数

#本质上是从上到下匹配。

@app01.get('/user/{id}')
def get_user1(id:int): # 强制id为int数据类型，不然一般就为str
    print(type(id))
    return {'user_id': id}

