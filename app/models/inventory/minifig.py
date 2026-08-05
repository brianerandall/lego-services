from sqlalchemy import Column, Integer, String
from ...database import Base

class Minifig(Base):
    __tablename__ = "minifigs"

    fig_num = Column(String(20), primary_key=True, index=True)
    name = Column(String(256))
    num_parts = Column(Integer)