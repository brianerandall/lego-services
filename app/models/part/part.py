from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class Part(Base):
    __tablename__ = "parts"

    part_num = Column(String(20), primary_key=True, index=True)
    name = Column(String(250), index=True)
    part_cat_id = Column(Integer, ForeignKey("part_categories.id"), index=True)