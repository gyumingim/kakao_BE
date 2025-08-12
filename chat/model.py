import uuid
from sqlalchemy import Column, String, relationship, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from database.database import Base
import datetime


class Message(Base):
    __tablename__ = "message"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    content = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"))
    room_id = Column(UUID(as_uuid=True), ForeignKey("room.id"))

    room = relationship("Room", back_populates="messages")
    user = relationship("User")  # 필요시 추가