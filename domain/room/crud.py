from sqlalchemy.orm import Session
import uuid

from domain.room.schema import CreateRoomRequest, JoinRoomRequest
from domain.room.model import Room

def get_room(db: Session, room_value: str, type: str):
    if type=='id':
        try:
            # UUID 문자열을 UUID 객체로 변환
            uuid_obj = uuid.UUID(room_value)
            return db.query(Room).filter(Room.id == uuid_obj).first()
        except (ValueError, TypeError) as e:
            print(f"Room UUID 변환 실패: {room_value}, 에러: {e}")
            return None
    elif type=='name':
        return db.query(Room).filter(Room.name == room_value).first()

def get_rooms(db: Session):
    return db.query(Room).all()

def create_room(db: Session, room: CreateRoomRequest):
    db_obj = Room(**room.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_room(db: Session, room_id: str, data):
    room = get_room(db, room_id, "id")
    if not room:
        return None
    for field, value in data.dict().items():
        setattr(room, field, value)
    db.commit()
    db.refresh(room)
    return room

def delete_room(db: Session, room_id: str):
    room = get_room(db, room_id)
    if not room:
        return False
    db.delete(room)
    db.commit()
    return True
