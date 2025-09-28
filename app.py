# app.py
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import WasteItem
from pydantic import BaseModel
from typing import Optional, List

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mars Waste Management API")

# -------------------------------
# Pydantic Schemas
# -------------------------------
class WasteItemCreate(BaseModel):
    id: int
    name: str
    weight: float
    category: Optional[str] = None
    processing_steps: Optional[str] = None

class WasteItemResponse(BaseModel):
    id: int
    name: str
    weight: float
    status: str
    category: Optional[str]
    processing_steps: Optional[str]

    class Config:
        orm_mode = True

# -------------------------------
# Routes
# -------------------------------

# Register new waste item
@app.post("/api/items", response_model=WasteItemResponse)
def register_item(item: WasteItemCreate, db: Session = Depends(get_db)):
    existing_item = db.query(WasteItem).filter(WasteItem.id == item.id).first()
    if existing_item:
        raise HTTPException(status_code=400, detail="Item with this ID already exists")
    
    new_item = WasteItem(
        id=item.id,
        name=item.name,
        weight=item.weight,
        category=item.category,
        processing_steps=item.processing_steps
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

# Get all items
@app.get("/api/items", response_model=List[WasteItemResponse])
def get_all_items(db: Session = Depends(get_db)):
    return db.query(WasteItem).all()

# Get single item by ID
@app.get("/api/items/{item_id}", response_model=WasteItemResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(WasteItem).filter(WasteItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# Update item status
@app.put("/api/items/{item_id}/status", response_model=WasteItemResponse)
def update_status(item_id: int, new_status: str, db: Session = Depends(get_db)):
    item = db.query(WasteItem).filter(WasteItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    item.status = new_status
    db.commit()
    db.refresh(item)
    return item

# Scan an item (simulate QR scan)
@app.post("/api/sorting/scan", response_model=WasteItemResponse)
def scan_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(WasteItem).filter(WasteItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
