"""A tiny FastAPI demo for the BayeFix Test Agents pipeline."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="BayeFix FastAPI Demo")


class Item(BaseModel):
    id: int
    name: str
    price: float


# In-memory store (good enough for a smoke test)
ITEMS: dict[int, Item] = {
    1: Item(id=1, name="Widget", price=9.99),
    2: Item(id=2, name="Gadget", price=14.50),
    3: Item(id=3, name="Doohickey", price=4.20),
}


@app.get("/")
def root():
    return {"app": "bayefix-fastapi-demo", "endpoints": ["/", "/health", "/items", "/items/{id}"]}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items")
def list_items():
    return {"items": list(ITEMS.values())}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail="item not found")
    return ITEMS[item_id]


@app.post("/items", status_code=201)
def create_item(item: Item):
    if item.id in ITEMS:
        raise HTTPException(status_code=409, detail="id already exists")
    ITEMS[item.id] = item
    return item
