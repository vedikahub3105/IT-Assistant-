from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    email: str
    password: str


class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=6, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


class ConversationCreate(BaseModel):
    title: str = "New IT conversation"


class ChatRequest(BaseModel):
    conversation_id: Optional[str] = None
    message: str = Field(min_length=2, max_length=4000)


class TicketCreate(BaseModel):
    conversation_id: Optional[str] = None
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=3, max_length=5000)
    category: str = "Other"
    priority: str = "Medium"


class TicketUpdate(BaseModel):
    status: Optional[str] = None
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None


class CommentCreate(BaseModel):
    content: str = Field(min_length=1, max_length=3000)
    internal: bool = False


class UserUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
