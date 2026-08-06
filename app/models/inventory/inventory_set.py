from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class InventorySet(Base):
    __tablename__ = "inventory_sets"

    inventory_id = Column(Integer, ForeignKey("inventories.id"), primary_key=True, index=True)
    set_num = Column(String(20), ForeignKey("sets.set_num"), primary_key=True, index=True)
    quantity = Column(Integer)
