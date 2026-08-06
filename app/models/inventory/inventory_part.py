from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from ...database import Base

class InventoryPart(Base):
    __tablename__ = "inventory_parts"

    inventory_id = Column(Integer, ForeignKey("inventories.id"), primary_key=True, index=True)
    part_num = Column(String(20), ForeignKey("parts.part_num"), primary_key=True, index=True)
    color_id = Column(Integer, ForeignKey("colors.id"), primary_key=True, index=True)
    quantity = Column(Integer, primary_key=True)
    is_spare = Column(Boolean, primary_key=True, default=False)