from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class InventoryMinifig(Base):
    __tablename__ = "inventory_minifigs"

    inventory_id = Column(Integer,  ForeignKey("inventories.id"), primary_key=True,  index=True)
    fig_num = Column(String(20), ForeignKey("minifigs.fig_num"), primary_key=True, index=True)
    quantity = Column(Integer)
