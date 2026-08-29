from schemas.users import UserProfileSchema, UserLanguagesSchema, UserPreferenceSchema
from sqlmodel import Session, select
from database.models import UserProfile, UserLanguages, ChatPreferences
from fastapi import HTTPException, status
from uuid import UUID
from typing import List, Sequence



class UserUtils:
    def __init__(self, db:Session):
        self.db = db

    async def check_profile_exists(self, user_id:UUID) -> bool:
        query = select(UserProfile).where(UserProfile.user_id == user_id).exists()
        result = self.db.exec(select(query)).one()
        return result


    async def create_profile(self, user_id:UUID, request:UserProfileSchema) -> UserProfile:
        """ Creates the user profile 
        
        Args:
            user_id: UUID 
            request: UserProfileSchema = "Profile data to be insert into database"
        
        Returns:
            UserProfile: database profile object

        """
        try:
            check = await self.check_profile_exists(user_id=user_id)
            if check:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Profile already exists"
                )
            db_profile = UserProfile(**request.model_dump(), user_id=user_id)
            self.db.add(db_profile)
            self.db.flush()
        except Exception as e:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
        self.db.commit()
        self.db.refresh(db_profile)
        return db_profile

    async def update_profile(self, user_id: UUID, request:UserProfileSchema) -> UserProfile:
        """ Update the User Profile 
        
        Args:
            user_id: UUID
            request: UserProfileSchema
        
        Returns: 
            UserProfile: Database profile object
        """
        try:
            db_profile = await self.get_profile(user_id)

            profile_data = request.model_dump(exclude_unset=True)
            for key, value in profile_data.items():
                setattr(db_profile, key, value)
            # db_profile = UserProfile(**request.model_dump(exclude_none=True), user_id=user_id)
            self.db.add(db_profile)
            self.db.commit()
            self.db.refresh(db_profile)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )
        return db_profile

    async def get_profile(self, user_id:UUID) -> UserProfile:
        """ Get the latest user profile data.
        
        Args:
            user_id:UUID
        
        Returns:
            UserProfile: Latest user profile object
        """
        query = select(UserProfile).where(UserProfile.user_id == user_id)
        db_profile = self.db.exec(query).first()

        if (db_profile is None):
            raise HTTPException(
                status_code=status.HTTP_204_NO_CONTENT,
                detail='Profile is not saved yet'
            )
        
        return db_profile
    


class LanguageUtils:
    def __init__(self, db:Session):
        self.db = db


    async def get_language_obj(self, user_id:UUID, language:str) -> UserLanguages|None:
        """ Fetch the language object, also used for check language exists for the user or not
        
        Args:
            user_id : UUID
            language : str
        
        Returns:
            Object[UserLanguage]
        """
    
        query = select(UserLanguages).where(
            UserLanguages.user_id==user_id, 
            UserLanguages.language==language,
            UserLanguages.is_active==True
            )
        result = self.db.exec(query).first()
        return result
    



    async def get_active_langauges(self, user_id:UUID) -> Sequence[UserLanguages]:
        """ List all the languages user is currently learning.
        
        Args: 
            user_id: UUID = "UUID of the user"
        
        Returns:
            Sequence[UserLanguages]: "All the current languages available"
        """
        query = select(UserLanguages).where(UserLanguages.user_id==user_id, UserLanguages.is_active==True)
        result = self.db.exec(query).all()
        if not result:
             raise HTTPException(
                    status_code=status.HTTP_204_NO_CONTENT,
                    detail='No language is avialable'
                )
        return result

    
    async def get_one_langauge(self, user_id:UUID, language:str) -> UserLanguages:
        """ Get the complete details of a single language.
        
        Args: 
            user_id: UUID
            language: str = "Langauge for which details needed"
        
        Returns:
            UserLanguages
        """
        
        result = await self.get_language_obj(user_id, language)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{language} language not found"
            )
        return result

    
    async def get_current_language(self, user_id:UUID):
        """ Get the current active language.
        
        Args: 
            user_id: UUID
        
        Returns:
            UserLanguages
        """
        query = select(UserLanguages).where(
            UserLanguages.user_id == user_id,
            UserLanguages.is_current == True,
            UserLanguages.is_active == True
        )

        result = self.db.exec(query).first()

        if not result:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Either no langauge present or active language is not set"
            )
        return result
    

    async def add_language(self, user_id:UUID, data:UserLanguagesSchema) -> UserLanguages:
        """ Add new language to the learning.
        
        Args: 
            user_id: UUID
            data: UserLanguagesSchema
        
        Returns:
            result: bool
        """
        dict_data = data.model_dump()
        language = dict_data.get('language', '')

        check_exists = await self.get_language_obj(user_id, language)
        if check_exists:
            raise HTTPException(
                status_code=status.HTTP_208_ALREADY_REPORTED,
                detail=f"{language} language is already exists."
            )

        # Create new langauge row
        result = UserLanguages(**dict_data, user_id=user_id)
        self.db.add(result)
        self.db.commit()
        self.db.refresh(result)
        return result
    

    async def delete_language(self, user_id:UUID, language:str):
        """ Delete the selected language 
        
        Args:
            user_id: UUID
            language: str
        
        Returns:
            bool
        """

        # check is the language exists
        
        result = await self.get_language_obj(user_id, language)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{language} language is does not exists."
            )
        result.is_active = False
        self.db.add(result)
        self.db.commit()
        return True
    
    async def update_language(self, user_id:UUID, data:UserLanguagesSchema):
        """ Update the language already set by the user"""

        result = await self.get_language_obj(user_id, data.language)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No content available"
            )

        dict_data = data.model_dump(exclude_unset=True)
        for col, val in dict_data.items():
            setattr(result, col, val)

        self.db.add(result)
        self.db.commit()
        self.db.refresh(result)
        return result


class PreferenceUtils:
    def __init__(self, db:Session):
        self.db = db
    
    async def add_preference(self, user_id:UUID, data:UserPreferenceSchema):
        dict_data = data.model_dump()
        query = select(ChatPreferences).where(
            ChatPreferences.user_id == user_id
        )
        exists = self.db.exec(query).first()
        if exists:
            raise HTTPException(
                status_code=status.HTTP_208_ALREADY_REPORTED,
                detail="Preference is already exists"
            )  
        
        result = ChatPreferences(**dict_data, user_id=user_id)
        self.db.add(result)
        self.db.commit()
        return {'status': 'successfully inserted'}

    async def get_preference(self, user_id:UUID) -> ChatPreferences:
        query = select(ChatPreferences).where(
            ChatPreferences.user_id == user_id
        )
        result = self.db.exec(query).first()
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Preference doesn't exist"
            )
        return result

    async def update_preference(self, user_id:UUID, data: UserPreferenceSchema)-> ChatPreferences:
        query = select(ChatPreferences).where(
            ChatPreferences.user_id == user_id
        )
        preference = self.db.exec(query).first()
        if not preference:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Preference doesn't exist"
            )
        dict_data = data.model_dump(exclude_unset=True)
        for col, val in dict_data.items():
            setattr(preference, col, val)
        self.db.add(preference)
        self.db.commit()
        self.db.refresh(preference)
        return preference
        


