from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from domain.room.schema import CreateRoomRequest, JoinRoomRequest
from domain.room.crud import get_room, create_room, delete_room
from domain.auth.crud import get_account


def make_room(
    db: Session,
    request: CreateRoomRequest
):
    """
    새 방 생성
    """
    # 이름 중복 체크
    existing = get_room(db, request.name, "name")
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room name already exists"
        )

    # 생성자 계정 확인
    print(f"방 생성자 ID: {request.create_by}, 타입: {type(request.create_by)}")
    creator = get_account(db, str(request.create_by), "id")
    if not creator:
        print(f"생성자를 찾을 수 없음: {request.create_by}")
        raise HTTPException(status_code=404, detail="Creator not found")

    # 방 생성 (create_by 설정)
    new_room = create_room(db, request)
    new_room.create_by = creator.id

    # 생성자도 방 멤버로 자동 추가
    new_room.accounts.append(creator)

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return {
        "success": True,
        "message": "방 생성 성공",
        "room_id": str(new_room.id),
        "room_name": new_room.name,
        "room_type": new_room.type,
        "creator_id": str(new_room.create_by)
    }


def join_room(
    db: Session,
    request: JoinRoomRequest
):
    """
    유저가 방에 참여
    """
    print(f"방 참여 요청: user_id={request.user_id}, room_id={request.room_id}")
    print(f"타입: user_id={type(request.user_id)}, room_id={type(request.room_id)}")
    
    user = get_account(db, str(request.user_id), "id")
    room = get_room(db, str(request.room_id), "id")
    
    print(f"조회 결과: user={user}, room={room}")

    if not user:
        print(f"사용자를 찾을 수 없음: {request.user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    if not room:
        print(f"방을 찾을 수 없음: {request.room_id}")
        raise HTTPException(status_code=404, detail="Room not found")

    # 이미 멤버인지 확인
    if user in room.accounts:
        raise HTTPException(status_code=400, detail="User already in the room")

    # Many-to-many 관계에 추가
    room.accounts.append(user)
    db.commit()
    db.refresh(room)

    return {
        "success": True,
        "message": "방 참여 성공",
        "room_id": str(room.id),
        "room_name": room.name,
        "user_id": str(user.id)
    }


def exit_room(
    db: Session,
    room_id: str
):
    success = delete_room(db, room_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="room not found")
    return {"ok": True}
