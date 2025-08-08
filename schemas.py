from typing import Optional
from uuid import UUID
from pydantic import BaseModel

class LoginRequest(BaseModel):
    name: str
    password: str

class RegisterRequest(BaseModel):
    name: str
    password: str

class SendMessageRequest(BaseModel):
    sender: str
    message: str
    timestamp: int

class LoginResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None

class RegisterResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None

class LoadRoomsResponse(BaseModel):
    success: bool
    rooms: list

class LoadBeforeChatResponse(BaseModel):
    success: bool
    chat: list

class SendMessageResponse(BaseModel):
    success: bool
    chat: str