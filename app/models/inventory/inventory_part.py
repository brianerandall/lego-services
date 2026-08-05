from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from ...database import Base

class InventoryPart(Base):
    __tablename__ = "inventory_parts"

    inventory_id = Column(Integer, ForeignKey("inventories.id"), index=True)
    part_num = Column(String(20), index=True)
    color_id = Column(Integer, ForeignKey("colors.id"), index=True)
    quantity = Column(Integer)
    is_spare = Column(Boolean, default=False)