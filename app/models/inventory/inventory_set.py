from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class InventorySet(Base):
    __tablename__ = "inventory_sets"

    inventory_id = Column(Integer, ForeignKey("inventories.id"), index=True)
    set_num = Column(String(20), index=True)
    quantity = Column(Integer)
