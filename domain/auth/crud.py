from sqlalchemy.orm import Session
import uuid

from domain.auth.schema import AccountRequest
from domain.auth.model import Account

def get_account(db: Session, account_value: str, type: str):
    if type=='id':
        try:
            # UUID 문자열을 UUID 객체로 변환
            uuid_obj = uuid.UUID(account_value)
            return db.query(Account).filter(Account.id == uuid_obj).first()
        except (ValueError, TypeError) as e:
            print(f"UUID 변환 실패: {account_value}, 에러: {e}")
            return None
    elif type=='name':
        return db.query(Account).filter(Account.name == account_value).first()

def get_accounts(db: Session):
    return db.query(Account).all()

def create_account(db: Session, account: AccountRequest):
    db_obj = Account(**account.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_account(db: Session, account_id: str, data: AccountRequest):
    account = get_account(db, account_id, "id")
    if not account:
        return None
    for field, value in data.dict().items():
        setattr(account, field, value)
    db.commit()
    db.refresh(account)
    return account

def delete_account(db: Session, account_id: str):
    account = get_account(db, account_id)
    if not account:
        return False
    db.delete(account)
    db.commit()
    return True
