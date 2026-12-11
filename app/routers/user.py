"""User routes"""
# ========= Imports =================
## Global
from fastapi import status, HTTPException, APIRouter
from sqlalchemy import select

## Local
from app.models import User
from app.database import SessionDep
from app.schemas import UserResponse, UserCreate
from app.utils import hash_pw

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def create_user(user: UserCreate, db: SessionDep):
    """Create a new user"""
    
    #hash the password - user.password
    hashed_password = hash_pw(user.password)
    #Set the hashed password to the new hash
    user.password = hashed_password
    
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@router.get("/{id}", response_model=UserResponse)
def get_user(id: int, db: SessionDep):
    user = db.scalar(
        select(User)
        .where(User.id == id)
    )
    
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with {id} does not exist!!!")
    return user