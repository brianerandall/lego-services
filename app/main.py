from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from .database import get_db
from .models.inventory.inventory_minifig import InventoryMinifig
from .models.inventory.inventory_part import InventoryPart
from .models.inventory.inventory_set import InventorySet
from .models.inventory.inventory import Inventory
from .models.inventory.minifig import Minifig
from .models.inventory.set import Set
from .models.inventory.theme import Theme
from .models.part.color import Color
from .models.part.element import Element
from .models.part.part_category import PartCategory
from .models.part.part_relationship import PartRelationship
from .models.part.part import Part

app = FastAPI(title="Lego FastAPI Service")

@app.get("/healthz")
def health_check():
    return {"status": "ok"}

@app.get("/colors")
def get_colors(db: Session = Depends(get_db)):
    return db.query(Color).all()

@app.get("/colors/{color_id}")
def get_color(color_id: int, db: Session = Depends(get_db)):
    item = db.query(Color).filter(Color.id == color_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Color not found")
    return item