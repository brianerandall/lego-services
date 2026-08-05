from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class InventoryMinifig(Base):
    __tablename__ = "inventory_minifigs"

    inventory_id = Column(Integer, ForeignKey("inventories.id"), index=True)
    fig_num = Column(String(20), index=True)
    quantity = Column(Integer)
