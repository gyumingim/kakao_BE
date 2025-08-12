from uuid import UUID
from pydantic import BaseModel

class MessageRequest(BaseModel):
    sender_id: str
    room_id: str
    content: str

class GetMessagesRequest(BaseModel):
    room_id: str