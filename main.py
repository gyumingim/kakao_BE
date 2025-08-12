from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from database.database import engine, Base, get_db
from sqlalchemy.orm import Session

from domain.auth.service import register, login
from domain.auth.schema import AccountRequest
from domain.auth.crud import get_accounts
from domain.auth.model import room_account_table, Account

from domain.room.schema import CreateRoomRequest, JoinRoomRequest
from domain.room.service import make_room, exit_room, join_room
from domain.room.crud import get_rooms
from domain.room.model import Room

from domain.message.schema import MessageRequest, GetMessagesRequest
from domain.message.service import send_message
from domain.message.crud import get_messages, get_message, get_messages_by_room

# FastAPI 앱 생성
app = FastAPI()

# Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/register')
def foo(
    request: AccountRequest,
    db = Depends(get_db)
):
    return register(db, request)

@app.post('/login')
def foo(
    request: AccountRequest,
    db = Depends(get_db)
):
    return login(db, request)

@app.get('/all_accounts')
def foo(
    db = Depends(get_db)
):
    return get_accounts(db)

@app.post('/create_room')
def foo(
    request: CreateRoomRequest,
    db = Depends(get_db)
):
    return make_room(db, request)


@app.delete("/rooms/{room_id}")
def delete_room_endpoint(
    room_id: str, 
    db = Depends(get_db)
):
    return exit_room(db, room_id)

@app.post("/rooms/join")
def foo(
    request: JoinRoomRequest,
    db = Depends(get_db)
):
    return join_room(db, request)

@app.get('/all_rooms')
def foo(
    db = Depends(get_db)
):
    return get_rooms(db)

@app.post('/send_message')
def foo(
    request: MessageRequest,
    db = Depends(get_db)
):
    return send_message(db, request)

@app.get('/all_messages')
def foo(
    db = Depends(get_db)
):
    return get_messages(db)

@app.post('/get_messages')
def foo(
    request: GetMessagesRequest, 
    db = Depends(get_db)
):
    return get_messages_by_room(db, request.room_id)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
