from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator
from typing import Union,List

app03 = APIRouter()

class Addr(BaseModel):  # 嵌套使用
    province: str
    city: str

class User(BaseModel): #user继承BaseModel
    name: str = Field(pattern='^a') # 须符合开头为a 正则表达式
    age: int = Field(default=0, gt=0, lt=100)
    birthday: Union[str,None] = None
    friends: list[int] = []
    addr: Addr

    @field_validator('age')   # 这里得写在class里面，注意缩进，被坑了
    def nice(cls,v):
        assert v > 40, "数字必须大于40"
        return v

class Data(BaseModel): # 超级嵌套
    data:List[User]

@app03.post('/user')
def get_user2(user:User):
    return {}

@app03.post('/data')
def get(data:Data):
    return data