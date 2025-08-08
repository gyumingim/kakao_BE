import uuid
from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID
from database import Base

class User(Base):
    __tablename__ = "user"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(250), nullable=False)
    password = Column(String(250), nullable=False)


# class Memo(Base):
#     __tablename__ = "memos"

#     id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     title = Column(String(250), nullable=False)
#     content = Column(Text, nullable=True)
#     is_favorite = Column(Boolean, nullable=False, default=False)

