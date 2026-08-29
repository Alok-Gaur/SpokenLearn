from datetime import datetime
from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field, Column, DateTime, func, Relationship
from database.session import engine
from typing import Dict, Optional, Any, List
# from sqlalchemy.dialects.postgresql import JSONB
from schemas.users import FluencyLevelEuropeSchema, DifficultyLevel
from sqlalchemy import UniqueConstraint, Enum, JSON

def configure():
    SQLModel.metadata.create_all(bind=engine)



class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    # username: str = Field(unique=True, index=True, nullable=False)
    email: str = Field(unique=True, index=True, nullable=False)
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False))

    # Relationships
    profile: 'UserProfile' = Relationship(back_populates='user', sa_relationship_kwargs={'uselist': False})
    languages: List['UserLanguages'] = Relationship(back_populates='user')
    details: 'ChatPreferences' = Relationship(back_populates='user')
    # preferences: 'UserPreferences' = Relationship(back_populates='user', sa_relationship_kwargs={'uselist':False})


class UserProfile(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key='user.id', unique=True, nullable=False, ondelete='CASCADE', index=True)
    fname: str
    mname: Optional[str]
    lname: Optional[str]
    native_language: str = 'Hindi'
    display_language: str = 'English'
    profession: str|None = None
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False))

    # Relationships
    user: User = Relationship(back_populates='profile')


class ChatPreferences(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID = Field(foreign_key='user.id', index=True, ondelete='CASCADE', primary_key=True)
    daily_goal_minutes: int = Field(default=15, ge=10, le=300)
    preferred_topics: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    avoid_topics: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    preferred_tone: str = Field(default='warm')

    # Relationships
    user: User = Relationship(back_populates='details')


class UserLanguages(SQLModel, table=True):
    # 1. Add the table arguments here
    __table_args__ = (
        UniqueConstraint("user_id", "language", name="uix_user_language"),
    )
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key='user.id', ondelete='CASCADE')
    language: str = 'English'
    current_level: FluencyLevelEuropeSchema = Field(default=FluencyLevelEuropeSchema.a1, sa_column=Column(Enum(FluencyLevelEuropeSchema, native_enum=False)))
    target_level: FluencyLevelEuropeSchema = Field(default=FluencyLevelEuropeSchema.b2, sa_column=Column(Enum(FluencyLevelEuropeSchema, native_enum=False)))
    learning_goal: List[str] = Field(default=[], sa_column=Column(JSON))
    conversation_difficulty: DifficultyLevel = Field(default=DifficultyLevel.comfortable, sa_column=Column(Enum(DifficultyLevel, native_enum=False)))
    is_active: bool = True
    is_current: bool = False
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False))

    # Relationships
    user: User = Relationship(back_populates='languages')





# class UserPreferences(SQLModel, table=True):
#     id:UUID = Field(default_factory=uuid4, primary_key=True)
#     user_id: UUID = Field(foreign_key='user.id', unique=True, nullable=False, index=True, ondelete='CASCADE')
#     preferences: Dict[str, Any] = Field(default_factory=dict, sa_column=Column(JSONB, nullable=False))
#     created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False))
#     updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False))

#     user: "User" = Relationship(back_populates='preferences')


