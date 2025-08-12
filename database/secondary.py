# database/secondary.py
from sqlalchemy import Table, Column, ForeignKey
from database.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

room_account_table = Table(
    "room_account",
    Base.metadata,
    Column("room_id", UUID(as_uuid=True), ForeignKey("room.id"), primary_key=True),
    Column("account_id", UUID(as_uuid=True), ForeignKey("account.id"), primary_key=True),
)
