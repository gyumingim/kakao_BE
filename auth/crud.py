from sqlalchemy.orm import Session
import models
import schemas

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
