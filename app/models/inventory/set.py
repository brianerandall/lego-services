from sqlalchemy import Column, Integer, String, ForeignKey
from ...database import Base

class Set(Base):
    __tablename__ = "sets"

    set_num = Column(String(20), primary_key=True, index=True)
    name = Column(String(256))
    year = Column(Integer)
    theme_id = Column(Integer, ForeignKey("themes.id"), index=True)
    num_parts = Column(Integer)