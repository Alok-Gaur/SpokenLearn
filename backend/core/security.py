from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import UUID
from jose import jwt
from passlib.context import CryptContext

from config import get_config

config = get_config()

pwd_context = CryptContext(
    schemes=["sha256_crypt"], 
    deprecated='auto'
)


# Login Activity
def hash_password(password:str) -> str:
    """ Hash the user password to store in database. """
    return pwd_context.hash(password)

def verify_password(plain_password:str, hashed_password:str) -> bool:
    """ Verify the Hashed password in database to the user input password(it is normal text without hash). """
    return pwd_context.verify(plain_password, hashed_password)


#-----------------------------------------------------------------------------------------------------------------------------------------------

# Creating a JWT Session (Bearer Token)
def create_access_token(subject: str, expires_delta: timedelta|None=None, extra_delta: dict[str, Any]|None = None) -> str:
    """ Creating JWT Access Token. """
    if expires_delta:
        expires = datetime.now(timezone.utc) + expires_delta
    else:
        expires = datetime.now(timezone.utc) + timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        'sub': subject,
        'exp': expires,
        'iat': datetime.now(timezone.utc)
    }

    if extra_delta:
        payload.update(extra_delta)

    encoded_jwt = jwt.encode(
        payload,
        config.SECRET_KEY,
        algorithm=config.ALGORITHM,
    )

    return encoded_jwt


# Decode the jwt token(Bearer Token)
def decode_access_token(token:str) -> dict:
    """ Decode JWT. """
    payload = jwt.decode(
        token,
        config.SECRET_KEY,
        algorithms=[config.ALGORITHM]
    )
    return payload