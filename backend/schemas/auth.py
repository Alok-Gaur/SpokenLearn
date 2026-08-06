from pydantic import BaseModel, EmailStr, Field

class UserCredential(BaseModel):
    email:EmailStr
    password:str

class TokenResponse(BaseModel):
    access_token:str
    token_type:str = Field(default='bearer')