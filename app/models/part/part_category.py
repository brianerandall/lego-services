from sqlalchemy import Column, Integer, String
from ...database import Base

class PartCategory(Base):
    __tablename__ = "part_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), index=True)