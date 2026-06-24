from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Literal, Optional
from datetime import datetime

ROLES = Literal["admin", "support", "user"]


class UserCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100, examples=["Ana Pérez"])
    email: EmailStr = Field(..., examples=["ana@sena.edu.co"])
    role: ROLES = Field(..., examples=["user"])
    is_active: bool = Field(default=True)


class UserUpdate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    role: ROLES
    is_active: bool


class UserPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    email: Optional[EmailStr] = None
    role: Optional[ROLES] = None
    is_active: Optional[bool] = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime
