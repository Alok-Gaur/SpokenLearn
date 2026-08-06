from datetime import datetime
from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field, Column, DateTime, func, Relationship
from database.session import engine

def configure():
    SQLModel.metadata.create_all(bind=engine)





class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    # username: str = Field(unique=True, index=True, nullable=False)
    email: str = Field(unique=True, index=True, nullable=False)
    fname: str|None = None
    lname: str|None = None
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False))



