from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from beanie import Document
from models.events import Event

class User(Document):  # Document для Beanie
    email: EmailStr
    password: str
    events: Optional[List[Event]] = None
    
    class Settings:
        name = "users"
    
    class Config:
        schema_extra = {
            "example": {
                "email": "fastapi@packt.com",
                "password": "strong!!!",
                "events": [],
            }
        }

class NewUser(User):
    """Модель для регистрации нового пользователя (наследуется от User)"""
    pass

class UserSignIn(BaseModel):  # BaseModel для входа
    email: EmailStr
    password: str
    
    class Config:
        schema_extra = {
            "example": {
                "email": "fastapi@packt.com",
                "password": "strong!!!",
            }
        }