from uuid import UUID
from pydantic import BaseModel

class CreateRoomRequest(BaseModel):
    name: str
    type: str
    create_by: UUID  # 방 만든 사람의 account.id

class JoinRoomRequest(BaseModel):
    user_id: UUID
    room_id: UUID
