from fastapi import FastAPI, HTTPException, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from typing import Optional
from typing import List
import crud
import models
from database import engine, Base, get_db
import schemas

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/register')
def register(
    request: schemas.RegisterRequest,
    db = Depends(get_db)
):
    return crud.create_user(db, request)


@app.post('/login')
def login(
    request: schemas.LoginRequest,
    db = Depends(get_db)
):
    if crud.login(db, request.name, request.password):
        return True
    return False


@app.get('/all_users')
def all_users(
    db = Depends(get_db)
):
    return crud.get_users(db)


@app.get('/load_rooms')
def load_rooms():
    return schemas.LoadRoomsResponse(success=True, rooms=["응애", "응아", "응어"])


@app.get('/load_before_chat') 
def load_before_chat():
    return schemas.LoadBeforeChatResponse(success=True, chat=["안녕", "나도 안녕", "반가워"])


@app.post('/send_message')
def send_message(
    request: schemas.SendMessageRequest
):
    print(request.message)
    return schemas.SendMessageResponse(success=True, chat=request.message)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
