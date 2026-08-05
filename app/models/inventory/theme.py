from sqlalchemy import Column, Integer, String
from ...database import Base

class Theme(Base):
    __tablename__ = "themes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(40), index=True)
    parent_id = Column(Integer, index=True)