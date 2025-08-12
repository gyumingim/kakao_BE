import models
from sqlalchemy import and_
import crud
from fastapi import HTTPException, status

from security.security import return_token

def login(db, request):
    match_user = db.query(models.User)\
        .filter(
            and_(models.User.name == request.name,
            models.User.password == request.password)
        ).first()

    if match_user:
        return return_token(request)

def register(db, request):
    # 이름 중복
    if crud.get_user(db, request.name, "name"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="잘못된 사용자명 또는 비밀번호입니다.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    crud.create_user(db, request)

    return return_token(request)