from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Health(BaseModel):
    status: str
    version: str

class User(BaseModel):
    name: str
    age: int
    email: str = ""


@app.get("/health")
def health() -> Health:
    return {"status": "ok", "version": "0.1"}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    print(">>> 函数体执行了,item_id =", item_id)
    return {"item_id": item_id, "type": type(item_id).__name__}


@app.get("/search")
def search(q: str,limit: int = 10):
    return {"q":q, "limit":limit}


@app.post("/Users")
def create_user(user: User):
    return user