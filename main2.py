
from fastapi import FastAPI, Depends, HTTPException, status
from typing import List
import crud
import models
from database import engine, Base, get_db
import schemas

# 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/memos", response_model=List[schemas.ResponseMemo])
def read_memos(db = Depends(get_db)):
    return crud.get_memos(db)

@app.get("/memos/{memo_id}", response_model=schemas.ResponseMemo)
def read_memo(memo_id: str, db = Depends(get_db)):
    memo = crud.get_memo(db, memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return memo

@app.post("/memos", response_model=schemas.ResponseMemo, status_code=status.HTTP_201_CREATED)
def create_memo(memo: schemas.RequestMemo, db = Depends(get_db)):
    return crud.create_memo(db, memo)

@app.put("/memos/{memo_id}", response_model=schemas.ResponseMemo)
def update_memo(memo_id: str, data: schemas.RequestMemo, db = Depends(get_db)):
    updated = crud.update_memo(db, memo_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Memo not found")
    return updated

@app.delete("/memos/{memo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_memo(memo_id: str, db = Depends(get_db)):
    success = crud.delete_memo(db, memo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Memo not found")
    return
