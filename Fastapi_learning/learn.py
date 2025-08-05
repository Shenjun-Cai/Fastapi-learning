import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.post(
    "/items/{item_id}",
    tags=["AAA"],
    summary="this is summary",
    description="this is description",
    response_description= "this is response_description",
)
def item():
    return {'item_id': 'item'}

if __name__ == "__main__":
    uvicorn.run("learn:app", port=8080, reload=True,)