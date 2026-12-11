"""App pydantic schemas"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, Literal

class UserBase(BaseModel):
    email: EmailStr
    
class UserCreate(UserBase):
    password: str
    
class UserResponse(UserBase):
    id: int
    disabled: bool | None = Field(default=None, examples=[False])
    created_at: datetime
    
class UserLogin(UserBase):
    password: str

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
    
class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserResponse
       
class Token(BaseModel):
    access_token: str
    token_type: str
    
class TokenData(BaseModel):
    id: Optional[int] = None
    
class VoteBase(BaseModel):
    post_id: int
    direction: Literal[0, 1]
    
class PostOut(BaseModel):
    Post: PostResponse
    Votes: int
