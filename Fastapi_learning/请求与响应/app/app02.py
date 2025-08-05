from fastapi import APIRouter

app02 = APIRouter()

@app02.get('/user/{id}')
def get_user2(id, gen = None,gj = None): # id为路径参数，gen,gj为查询参数
    return {'user_id': id, 'gen': gen, 'gj': gj}
