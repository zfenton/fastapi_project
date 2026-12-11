"""Authentication routes"""

# ========= Imports =================
## Global
from fastapi import APIRouter, Depends, status, HTTPException, Response
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select

## Local
from app.database import SessionDep
from app.schemas import UserLogin, Token
from app.models import User
from app.utils import verify_password
from app.oauth2 import create_access_token

router = APIRouter()

@router.post("/login", response_model=Token)
def login(db: SessionDep, user_credentials: OAuth2PasswordRequestForm = Depends()):
    """Verify correct user login and retreive user"""
    
    # DATabase is different!!!
    
    user = db.scalar(
        select(User)
        .where(User.email == user_credentials.username)
    )
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid username or password you dumb butthole!!",
            headers={"WWW-Authenticate": "Bearer"}
        )
        
    if not verify_password(user_credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Credentials you dumb butthole!!"
        )
        
    # Create Token
    ## Currently only passing the user_id. Could do a lot more, like user_role
    ## or IP(?) and such
    access_token = create_access_token(
        data = {"user_id": str(user.id)}
    )
    
    # Return Token
    return {"access_token": access_token, "token_type": "bearer"}