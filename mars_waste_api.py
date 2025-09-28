from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Mars Waste System")

# Data models
class Item(BaseModel):
    id: int
    name: str
    type: str
    weight: float
    status: str = "unprocessed"

# In-memory storage
items_db = {}

# -------------------------------
# API Routes
# -------------------------------

# Register a new item
@app.post("/api/items", response_model=Item)
def register_item(item: Item):
    if item.id in items_db:
        raise HTTPException(status_code=400, detail="Item ID already exists")
    items_db[item.id] = item
    return item

# Get all items
@app.get("/api/items", response_model=List[Item])
def get_all_items():
    return list(items_db.values())

# Get item by ID
@app.get("/api/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

# Update item status
@app.put("/api/items/{item_id}/status")
def update_status(item_id: int, status: str):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id].status = status
    return {"message": f"Item {item_id} status updated to {status}"}

# Scan item (simulate sorting)
@app.post("/api/sorting/scan")
def scan_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id].status = "scanned"
    return {"message": f"Item {item_id} scanned and categorized as {items_db[item_id].type}"}
