from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from database.database import engine, Base, get_db

import auth.service
from auth.schema import UserRequest, UserResponse
from auth.crud import get_users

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
    request: UserRequest,
    db = Depends(get_db)
):
    auth.service.register(db, request)

@app.post('/login')
def login(
    request: UserRequest,
    db = Depends(get_db)
):
    auth.service.login(db, request)

@app.get('/load_rooms')
def load_rooms():
    return auth.schema.LoadRoomsResponse(success=True, rooms=["응애", "응아", "응어"])

@app.get('/load_before_chat') 
def load_before_chat():
    return auth.schema.LoadBeforeChatResponse(success=True, chat=["안녕", "나도 안녕", "반가워"])

@app.post('/send_message')
def send_message(
    request: auth.schema.SendMessageRequest
):
    print(request.message)
    return auth.schema.SendMessageResponse(success=True, chat=request.message)

@app.get('/all_users')
def all_users(
    db = Depends(get_db)
):
    return get_users(db)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
