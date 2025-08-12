import uuid
from sqlalchemy import Column, String, relationship
from sqlalchemy.dialects.postgresql import UUID
from etc.database import Base

class User(Base):
    __tablename__ = "user"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(250), nullable=False)
    password = Column(String(250), nullable=False)

    rooms = relationship("Room", secondary=room_user_table, back_populates="users")
