from typing import Optional
from pydantic import BaseModel

class UserRequest(BaseModel):
    name: str
    password: str

class UserResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None