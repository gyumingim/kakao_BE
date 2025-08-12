from sqlalchemy.orm import Session

from domain.message.schema import MessageRequest
from domain.message.model import Message

def get_message(db: Session, message_value: str, type: str):
    if type=='id':
        return db.query(Message).filter(Message.id == message_value).first()
    elif type=='room_id':
        return db.query(Message).filter(Message.room_id == message_value).all()

def get_messages(db: Session):
    return db.query(Message).all()

def get_messages_by_room(db: Session, room_id: str):
    # Join을 사용하여 메시지와 함께 sender 정보도 가져오기
    from domain.auth.model import Account
    
    messages = db.query(Message, Account).join(
        Account, Message.sender_id == Account.id
    ).filter(Message.room_id == room_id).order_by(Message.create_at.asc()).all()
    
    return [
        {
            "message_id": str(msg.id),
            "content": msg.content,
            "sender_id": str(msg.sender_id),
            "sender_name": account.name,  # 실제 사용자 이름 추가
            "room_id": str(msg.room_id),
            "created_at": msg.create_at.isoformat()
        }
        for msg, account in messages
    ]

def create_message(db: Session, message: MessageRequest):
    db_obj = Message(**message.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_message(db: Session, message_id: str, data: MessageRequest):
    message = get_message(db, message_id, "id")
    if not message:
        return None
    for field, value in data.dict().items():
        setattr(message, field, value)
    db.commit()
    db.refresh(message)
    return message

def delete_message(db: Session, message_id: str):
    message = get_message(db, message_id)
    if not message:
        return False
    db.delete(message)
    db.commit()
    return True
