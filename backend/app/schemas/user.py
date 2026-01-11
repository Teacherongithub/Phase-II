from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Base properties shared by most schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr

# Schema used when creating a user (Registration)
class UserCreate(UserBase):
    password: str

# Schema used for returning user data (Response)
class UserRead(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Schema for updating a user profile
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None 