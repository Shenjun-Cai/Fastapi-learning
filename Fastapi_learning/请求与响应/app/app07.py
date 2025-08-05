from fastapi import APIRouter
from typing import Union
from pydantic import BaseModel,EmailStr


app07 = APIRouter()

class UserIn(BaseModel):
    name: str
    password: str
    email: EmailStr
    full_name: Union[str, None] = None

class UserOut(BaseModel):
    name: str
    email: EmailStr
    full_name: Union[str, None] = None


@app07.post('/user02',response_model=UserOut)
def item1(user:UserIn):
    return user
