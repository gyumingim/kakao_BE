from sqlalchemy.orm import Session
import models
import schemas
from sqlalchemy import and_

def login(db: Session, name:str, password):
    return db.query(models.User)\
        .filter(
            and_(models.User.name == name,
            models.User.password == password)
        ).first()
        

def get_user(db: Session, user_value: str, type: str):
    if type=='id':
        return db.query(models.User).filter(models.User.id == user_value).first()
    elif type=='name':
        return db.query(models.User).filter(models.User.name == user_value).first()

def get_users(db: Session):
    return db.query(models.User).all()

def create_user(db: Session, user: schemas.RegisterRequest):
    db_obj = models.User(**user.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_user(db: Session, user_id: str, data: schemas.LoginRequest):
    user = get_user(db, user_id, "id")
    if not user:
        return None
    for field, value in data.dict().items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: str):
    user = get_user(db, user_id)
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True


# def delete_memo(db: Session, memo_id: str):
#     memo = get_memo(db, memo_id)
#     if not memo:
#         return False
#     db.delete(memo)
#     db.commit()
#     return True


# def create_memo(db: Session, memo: schemas.RequestMemo):
#     db_obj = models.Memo(**memo.dict())
#     db.add(db_obj)
#     db.commit()
#     db.refresh(db_obj)
#     return db_obj



# def get_memos(db: Session):
#     return db.query(models.Memo).all()

# def get_memo(db: Session, memo_id: str):
#     return db.query(models.Memo).filter(models.Memo.id == memo_id).first()

# def update_memo(db: Session, memo_id: str, data: schemas.RequestMemo):
#     memo = get_memo(db, memo_id)
#     if not memo:
#         return None
#     for field, value in data.dict().items():
#         setattr(memo, field, value)
#     db.commit()
#     db.refresh(memo)
#     return memo