from pydantic import BaseModel, Field

class UserProfile(BaseModel):
    fname: str|None = Field(default=None)
    lname: str|None = Field(default=None)
    