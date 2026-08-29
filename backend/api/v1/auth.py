from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from database.session import get_db
from utils.auth import AuthUtils
from sqlmodel import Session
from schemas.auth import TokenResponse, UserCredential
from typing import Annotated
from pydantic import EmailStr
from core.auth import CurrentUser
router = APIRouter()

def get_auth_utils(db:Session = Depends(get_db)) -> AuthUtils:
    return AuthUtils(db)

@router.post("/register", response_model=TokenResponse, status_code=201)
async def register(user: UserCredential, auth_service: Annotated[AuthUtils, Depends(get_auth_utils)]):
    """ Register new user. """
    return await auth_service.register(user)

@router.post("/login", response_model=TokenResponse)
async def login(form_data:Annotated[OAuth2PasswordRequestForm, Depends()], auth_service: Annotated[AuthUtils, Depends(get_auth_utils)]):
    """ Login User."""
    try:
        user = UserCredential(email=form_data.username, password=form_data.password)#**form_data.__dict__)
        return await auth_service.login(user)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Provided Email or Password is in incorrect format"
        )

@router.get("/test")
async def test(user:CurrentUser): 
    return {"message": "everything running normally."}
