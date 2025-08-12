# models.py
import uuid
from sqlalchemy import Column, ForeignKey, DateTime, func, String
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from database.database import Base

class Message(Base):
    __tablename__ = "message"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # FK로 변경: rooms.room_id, accounts.account_id 을 참조
    room_id = Column(
        UUID(as_uuid=True),
        ForeignKey("room.id", ondelete="CASCADE"),
        nullable=False
    )
    sender_id = Column(
        UUID(as_uuid=True),
        ForeignKey("account.id", ondelete="SET NULL"),
        nullable=False
    )

    content = Column(String(250), nullable=False)
    create_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # 관계 (optional, 편리성 때문에 추가)
    room = relationship("Room", back_populates="messages")          # Room 모델에 messages = relationship("Message", back_populates="room")
    sender = relationship("Account", back_populates="messages")# Account 모델에 messages_sent = relationship("Message", back_populates="sender")
