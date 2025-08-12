import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from etc.database import Base

# 중간 테이블: 방 <-> 유저 (Many-to-Many)
room_user_table = Table(
    "room_user",
    Base.metadata,
    Column("room_id", UUID(as_uuid=True), ForeignKey("room.id"), primary_key=True),
    Column("user_id", UUID(as_uuid=True), ForeignKey("user.id"), primary_key=True),
)

class Room(Base):
    __tablename__ = "room"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(250), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    users = relationship("User", secondary=room_user_table, back_populates="rooms")
    messages = relationship("Message", back_populates="room", cascade="all, delete-orphan")
