from sqlalchemy import Column, String, ForeignKey
from ...database import Base

class PartRelationship(Base):
    __tablename__ = "part_relationships"

    rel_type = Column(String(1), primary_key=True, index=True)
    child_part_num = Column(String(20), ForeignKey("parts.part_num"), primary_key=True, index=True)
    parent_part_num = Column(String(20), ForeignKey("parts.part_num"), primary_key=True, index=True)