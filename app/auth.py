"""Password hashing, JWT tokens and current-user authentication."""
import hashlib
import hmac
import os
import time
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from .config import SECRET
from .database import User, get_db

def hash_password(password: str, salt: bytes | None = None) -> str:
    salt = salt or os.urandom(16)
    key = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}:{key.hex()}"

def check_password(password: str, stored: str) -> bool:
    salt = bytes.fromhex(stored.split(":")[0])
    return hmac.compare_digest(hash_password(password, salt), stored)

def make_token(user_id: int) -> str:
    return jwt.encode({"sub": str(user_id), "exp": int(time.time()) + 3600 * 8}, SECRET, "HS256")

def current_user(cred=Depends(HTTPBearer()), db: Session = Depends(get_db)) -> User:
    try:
        user = db.get(User, int(jwt.decode(cred.credentials, SECRET, ["HS256"])["sub"]))
    except jwt.PyJWTError:
        user = None
    if not user:
        raise HTTPException(401, "Please log in again")
    return user
