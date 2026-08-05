from sqlalchemy import Column, Integer, String
from ...database import Base

class Inventory(Base):
    __tablename__ = "inventories"

    id = Column(Integer, primary_key=True, index=True)
    version = Column(Integer)
    set_num = Column(String(20), index=True)
