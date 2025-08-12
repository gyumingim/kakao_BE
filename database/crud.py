from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert
from database.secondary import room_account_table

def create_room_account(db: Session, user_id: str, room_id: str):
    """
    room_account_table에 직접 데이터를 삽입하는 함수
    """
    # 데이터 삽입을 위한 SQL 구문 생성
    insert_stmt = insert(room_account_table).values(
        account_id=user_id,
        room_id=room_id
    )
    
    # 중복 삽입을 방지하는 ON CONFLICT DO NOTHING 절 추가
    on_conflict_stmt = insert_stmt.on_conflict_do_nothing(
        index_elements=["account_id", "room_id"]
    )

    # 데이터베이스에 쿼리 실행
    db.execute(on_conflict_stmt)
    db.commit()
    
    return {"message": "User added to room successfully"}

# def update_room_account(db: Session, room_account_id: str, data):
#     room_account = get_room_account(db, room_account_id, "id")
#     if not room_account:
#         return None
#     for field, value in data.dict().items():
#         setattr(room_account, field, value)
#     db.commit()
#     db.refresh(room_account)
#     return room_account

# def delete_room_account(db: Session, room_account_id: str):
#     room_account = get_room_account(db, room_account_id)
#     if not room_account:
#         return False
#     db.delete(room_account)
#     db.commit()
#     return True
