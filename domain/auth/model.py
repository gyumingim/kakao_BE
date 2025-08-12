# account.py
import uuid
from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from database.database import Base
from database.secondary import room_account_table

class Account(Base):
    __tablename__ = "account"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(250), nullable=False)
    email = Column(String(250), nullable=False)
    password = Column(String(250), nullable=False)
    create_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    login_at = Column(DateTime(timezone=True), nullable=True)

    # many-to-many participants
    rooms = relationship("Room", secondary=room_account_table, back_populates="accounts")

    # rooms that this account created
    rooms_created = relationship("Room", back_populates="creator")
    
    # messages sent by this account
    messages = relationship("Message", back_populates="sender")