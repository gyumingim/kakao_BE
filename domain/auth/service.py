from domain.auth.model import Account
from sqlalchemy import and_
from domain.auth.crud import get_account, create_account
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from security.security import return_token
from domain.auth.schema import AccountRequest

def login(db: Session, request: AccountRequest):
    match_account = db.query(Account)\
        .filter(
            and_(Account.name == request.name,
            Account.password == request.password)
        ).first()

    if match_account:
        return {
            "success": True,
            "message": "로그인 성공",
            "user_id": str(match_account.id),
            "name": match_account.name,
            "email": match_account.email
        }
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="아이디 또는 비밀번호가 틀렸습니다"
        )

def register(db: Session, request: AccountRequest):
    # 이름 중복
    if get_account(db, request.name, "name"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="중복된 사용자명입니다",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    new_account = create_account(db, request)
    return {
        "success": True,
        "message": "회원가입 성공",
        "user_id": str(new_account.id),
        "name": new_account.name,
        "email": new_account.email
    }