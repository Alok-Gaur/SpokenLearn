from fastapi import APIRouter, Depends
from sqlmodel import Session
from database.session import get_db
from core.auth import CurrentUser
from schemas.users import UserProfileSchema, UserLanguagesSchema, UserPreferenceSchema
from database.models import User
from typing import Annotated,Sequence
from utils.users import UserUtils, LanguageUtils, PreferenceUtils


router = APIRouter()

def get_user_utils(db:Session = Depends(get_db)) -> UserUtils:
    return UserUtils(db)

def get_language_utils(db:Session = Depends(get_db)) -> LanguageUtils:
    return LanguageUtils(db)

def get_preference_utils(db: Session = Depends(get_db)) -> PreferenceUtils:
    return PreferenceUtils(db)


# User profile API's
@router.get("/profile", response_model=UserProfileSchema,)
async def get_profile(user:CurrentUser, user_services: Annotated[UserUtils, Depends(get_user_utils)]):
    return await user_services.get_profile(user.id)

@router.post("/profile", response_model=UserProfileSchema)
async def set_profile(request:UserProfileSchema, user:CurrentUser, user_services: Annotated[UserUtils, Depends(get_user_utils)]):
    return await user_services.create_profile(user.id, request)

@router.put("/profile", response_model=UserProfileSchema)
async def update_profile(request:UserProfileSchema, user:CurrentUser, user_services: Annotated[UserUtils, Depends(get_user_utils)]):
    return await user_services.update_profile(user.id, request)


# User language API's
@router.get("/current-language", response_model=UserLanguagesSchema)
async def current_language(user:CurrentUser, language_services: Annotated[LanguageUtils, Depends(get_language_utils)]):
    return await language_services.get_current_language(user.id)

@router.get("/all-languages", response_model=Sequence[UserLanguagesSchema])
async def get_all_languages(user:CurrentUser, language_service: Annotated[LanguageUtils, Depends(get_language_utils)]):
    return await language_service.get_active_langauges(user.id)

@router.get("/get-language/{language}", response_model=UserLanguagesSchema)
async def get_language(language:str, user:CurrentUser, language_service:Annotated[LanguageUtils, Depends(get_language_utils)]):
    return await language_service.get_one_langauge(user.id, language)

@router.post("/add-language", response_model=UserLanguagesSchema)
async def add_language(request:UserLanguagesSchema, user:CurrentUser, language_service:Annotated[LanguageUtils, Depends(get_language_utils)]):
    return await language_service.add_language(user.id, request)

@router.delete("/delete-language/{language}")
async def delete_language(language:str, user:CurrentUser, language_service:Annotated[LanguageUtils, Depends(get_language_utils)]):
    return await language_service.delete_language(user.id, language)



# User Chat Preferences API's
@router.get("/preference")
async def get_preference(user: CurrentUser, preference_service: Annotated[PreferenceUtils, Depends(get_preference_utils)]):
    return await preference_service.get_preference(user_id=user.id)

@router.post("/preference")
async def create_preference(request: UserPreferenceSchema, user: CurrentUser, preference_service: Annotated[PreferenceUtils, Depends(get_preference_utils)]):
    return await preference_service.add_preference(user.id, request)

@router.put("/preference")
async def update_preference(request: UserPreferenceSchema, user: CurrentUser, preference_service: Annotated[PreferenceUtils, Depends(get_preference_utils)]):
    return await preference_service.update_preference(user.id, request)