from uuid import UUID
from pydantic import BaseModel

class CreateRoomRequest(BaseModel):
    name: str
    type: str
    create_by: str  # UUID를 문자열로 처리

class JoinRoomRequest(BaseModel):
    user_id: str  # UUID를 문자열로 처리
    room_id: str  # UUID를 문자열로 처리
