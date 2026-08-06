from schemas.auth import UserCredential, TokenResponse
from sqlmodel import Session, select
from database.models import User
from fastapi import HTTPException, status
from core.security import hash_password, create_access_token, verify_password


class AuthUtils:
    def __init__(self, db:Session):
        self.db = db

    async def register(self, user_data:UserCredential):
        try:
            result = self.db.exec(select(User).where(User.email == user_data.email))
            existing_user = result.first()
            if existing_user:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered.")
            user = User(
                email=user_data.email,
                hashed_password=hash_password(user_data.password)
            )   # type:ignore
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)

            access_token = create_access_token(subject=str(user.id))
            return TokenResponse(
                access_token=access_token
            )

        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


    async def login(self,user_data: UserCredential) -> TokenResponse:
        user = self.db.exec(select(User).where(User.email==user_data.email)).first()

        if (user is None) or (not verify_password(user_data.password, user.hashed_password)):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Invalid email or password',
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Inactive account."
            )

        access_token = create_access_token(
            subject=str(user.id),
        )

        return TokenResponse(access_token=access_token)

