# room.py
import uuid
from sqlalchemy import Column, String, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from database.database import Base
from database.secondary import room_account_table

class Room(Base):
    __tablename__ = "room"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    type = Column(String(250), nullable=False)
    name = Column(String(250), nullable=False)

    # creator FK -> Account.id (주의: tablename 'account' 과 컬럼 'id'가 정확해야 함)
    create_by = Column(
        UUID(as_uuid=True),
        ForeignKey("account.id", ondelete="SET NULL"),
        nullable=True
    )
    create_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # creator 관계 (many-to-one)
    creator = relationship("Account", back_populates="rooms_created", foreign_keys=[create_by])

    # participants 관계 (many-to-many via secondary)
    accounts = relationship("Account", secondary=room_account_table, back_populates="rooms")
    
    # messages 관계 (one-to-many)
    messages = relationship("Message", back_populates="room", cascade="all, delete-orphan")