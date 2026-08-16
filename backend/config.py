from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class EnvironmentVars(BaseSettings):
    # Database mode and urls
    DATABASE_URL: str

    # Implemented Later
    ASYNC_DB_URL: str
    DB_ASYNC_MODE: bool

    # Authentication Details
    HASH_SCHEME: str = 'sha256_crypt'
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: float
    ACCESS_TOKEN_EXPIRE_DAYS: str|int
    SECRET_KEY: str




    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
    pass



@lru_cache
def get_config():
    return EnvironmentVars()  # type: ignore