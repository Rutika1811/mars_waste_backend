# models.py
from sqlalchemy import Column, Integer, String, Float
from database import Base

class WasteItem(Base):
    __tablename__ = "waste_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    weight = Column(Float, nullable=False)
    status = Column(String, default="unprocessed")
    category = Column(String, nullable=True)
    processing_steps = Column(String, nullable=True)

