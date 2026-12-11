"""Utility functions for app"""

from pwdlib import PasswordHash

from app.database import SessionDep
from app.schemas import UserResponse
from app.models import User

password_hash = PasswordHash.recommended()

def hash_pw(password: str):
    """Hash a string (password)"""
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    """Verify two strings (passwords match)"""
    return password_hash.verify(plain_password, hashed_password)

def get_user(db, id: str):
    return db.get(User, id)
