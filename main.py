from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    text: str
    isDone: bool


items = []

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/items")
async def create_item(item: dict):
    items.append(item)
    return items

@app.get("/items", response_model=list[Item])
async def list_items(limit: int = 10):
    return items[0:limit]

@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    if item_id >= len(items) or item_id < 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]
