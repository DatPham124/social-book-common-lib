from typing import Annotated
import jwt
from fastapi import Depends, HTTPException, status

from .config import  oauth2_scheme

import os 

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

ALGORITHM = os.getenv("ALGORITHM")


def decode_role_token(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        roles = payload.get("roles", [])
        return roles
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

def require_admin(roles: list[str] = Depends(decode_role_token)):
    if "admin" not in roles:
        raise HTTPException(status_code=403, detail="Permission denied")
    return roles



