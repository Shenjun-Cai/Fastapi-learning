import os

from fastapi import APIRouter
from fastapi import File,UploadFile
from typing import List

app05 = APIRouter()

@app05.post('/file')
def data(file:bytes = File()):
    # 适合小文件上传 传入的是很多字节流
    print(file)    # 这里打印的是字节流 如果想要打印文件句柄则需要用uploadfile
    return {
        'file': 123
    }
@app05.post('/files')
def data(files:List[bytes] = File()):
    for f in files:
        print(len(f))
    return {
        'file': len(files), # 返回的是文件数量
    }
@app05.post('/upload')   #得到的是个实体文件而不是字节流
def data(file: UploadFile):
    print(file)
    # 文件保存
    path = os.path.join('app','store',file.filename)
    with open(path, 'wb') as f:
        for line in file.file:
            f.write(line)
    return {
        'file': file.filename
    }
@app05.post('/uploads')   #得到的是个实体文件而不是字节流
def data(files: List[UploadFile]):
    # 文件保存
    for file in files:
        path = os.path.join('app','store',file.filename)
        with open(path, 'wb') as f:
            for line in file.file:
                f.write(line)
    return {
        'file': 'nice'
    }


