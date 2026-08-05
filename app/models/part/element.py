from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class Element(Base):
    __tablename__ = "elements"

    element_id = Column(Integer, primary_key=True, index=True)
    part_num = Column(String(20), ForeignKey("parts.part_num"), index=True)
    color_id = Column(Integer, ForeignKey("colors.id"), index=True)