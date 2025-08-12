from domain.message.crud import create_message
from fastapi import HTTPException
from sqlalchemy.orm import Session
from domain.message.model import Message
from domain.room.crud import get_room
from domain.auth.crud import get_account

def send_message(db: Session, request):
    # 1. 유저 확인
    sender = get_account(db, request.sender_id, "id")
    if not sender:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 2. 방 확인
    room = get_room(db, request.room_id, "id")
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    # 3. 방 참여 여부 확인
    if sender not in room.accounts:
        raise HTTPException(status_code=403, detail="User not in room")
    
    # 4. 메시지 생성 (CRUD 함수 사용)
    new_message = create_message(db, request)
    return {
        "success": True,
        "message": "메시지 전송 성공",
        "message_id": str(new_message.id),
        "content": new_message.content,
        "sender_id": str(new_message.sender_id),
        "sender_name": sender.name,  # 실제 사용자 이름 추가
        "room_id": str(new_message.room_id),
        "created_at": new_message.create_at.isoformat()
    }
