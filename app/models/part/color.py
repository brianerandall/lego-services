from sqlalchemy import Column, Integer, String, Boolean
from ...database import Base

class Color(Base):
    __tablename__ = "colors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), index=True)
    rgb = Column(String(7))  # e.g., "FF0000" for red
    is_trans = Column(Boolean, default=False)