from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

# Aktifkan CORS agar tidak terkena error OPTIONS 405 saat diakses dari browser/frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    name: str
    price: str
    brand: Optional[str] = None

class UpdateItem(BaseModel):
    name: Optional[str] = None
    price: Optional[str] = None
    brand: Optional[str] = None

inventory = {}
current_id = 1  # Counter untuk auto-generated ID

# 1. GET semua item
@app.get("/items")
def get_all_items():
    return {
        "total": len(inventory),
        "data": inventory
    }

# 2. GET item berdasarkan ID
@app.get("/items/{item_id}")
def get_item_by_id(item_id: int):
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item ID does not exist")
    return inventory[item_id]

# 3. POST item baru (ID otomatis tanpa parameter di URL)
@app.post("/items")
def create_item(item: Item):
    global current_id
    item_id = current_id
    current_id += 1

    inventory[item_id] = item
    return {
        "id": item_id,
        "item": inventory[item_id]
    }

# 4. PUT update item
@app.put("/items/{item_id}")
def update_item(item_id: int, item: UpdateItem):
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item ID does not exist")

    if item.name is not None:
        inventory[item_id].name = item.name
    if item.price is not None:
        inventory[item_id].price = item.price
    if item.brand is not None:
        inventory[item_id].brand = item.brand

    return inventory[item_id]
