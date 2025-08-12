from typing import Optional
from pydantic import BaseModel

class AccountRequest(BaseModel):
    name: str
    email: str
    password: str

class AccountResponse(BaseModel):
    success: bool
    message: str
    token: Optional[str] = None