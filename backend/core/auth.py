from typing import Annotated
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import select, Session
from database.session import get_db
from database.models import User
from core.security import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        db:Session = Depends(get_db),
):
    """ Returns currently authenticated user. """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Could not validate credentials',
        headers={
            'WWW-Authenticate': 'Bearer'
        },
    )

    try:
        payload = decode_access_token(token)
        print(payload)
        user_id = payload.get('sub')
        if user_id is None:
            raise credentials_exception
    except:
        raise credentials_exception

    result = db.exec(select(User).where(User.id == user_id))
    user = result.first()
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    """ check if user is active. """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user",
        )
    return current_user


# Validate the token for each api
CurrentUser = Annotated[User, Depends(get_current_active_user),]

