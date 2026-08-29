from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class FluencyLevelEuropeSchema(str, Enum):
    a1 = 'A1'
    a2 = 'A2'
    b1 = 'B1'
    b2 = 'B2'
    c1 = 'C1'
    c2 = 'C2'

class DifficultyLevel(str, Enum):
    comfortable = 'easy'
    balanced = 'medium'
    challenging = 'hard'

class UserProfileSchema(BaseModel):
    fname: str
    mname: Optional[str]
    lname: Optional[str]
    native_language: Optional[str] = 'Hindi'
    display_language: Optional[str] = 'English'
    profession: Optional[str] = None


class UpdateUserLanguageSchema(BaseModel):
    language: str
    current_level: FluencyLevelEuropeSchema = FluencyLevelEuropeSchema.a1
    target_level: FluencyLevelEuropeSchema = FluencyLevelEuropeSchema.b2
    learning_goal: List[str]
    conversation_difficulty: DifficultyLevel = DifficultyLevel.comfortable


class UserLanguagesSchema(UpdateUserLanguageSchema):
    is_current: bool = False




class UserPreferenceSchema(BaseModel):
    daily_goal_minutes: int = 30
    preferred_topics: List[str]|None
    avoid_topics: List[str]
    preferred_tone: str = 'warm'


    







# class FluencyLevelStandard(str, Enum):
#     beginner = 'Beginner'
#     intermediate = 'Intermediate'
#     advanced = 'Advanced'




# class DebateLearning(BaseModel):
#     preffered_topics: Optional[List[str]] = []
#     level: FluencyLevelStandard = FluencyLevelStandard.beginner
#     strong_topics: Optional[List[str]] = []
#     weak_topics: Optional[List[str]] = []
#     improvement: Optional[List[str]] = []       # Topics removed from weak_topics
#     pointers: Optional[List[str]] = []

# class LanguageLearningSettings(BaseModel):
#     '''Details about the desired learning languages'''
#     langauge: str = 'English'
#     level: FluencyLevelEuropeSchema|FluencyLevelStandard = FluencyLevelStandard.beginner
#     daily_goal_minutes: int = 15
#     strength: Optional[List[str]] = []      # things the user good at
#     weakness: Optional[List[str]] = []      # Things that user keep messing up
#     improvement: Optional[List[str]] = []   # Something Removed from weakness

# class Preferences(BaseModel):
#     languages: List[LanguageLearningSettings] = [LanguageLearningSettings()]
#     debates: DebateLearning = DebateLearning()
#     native_language: str



# class LanguageMotiveSettings(BaseModel):
#     '''Details about the motive to learn the language fluency'''
#     learning_motive: Optional[List[str]] = []
#     debate_difficulty: DifficultyLevel
#     debate_experience: 
#     # learning_motives: Optional[List[str]] = []
#     # preferred_topics: Optional[List[str]] = []

    