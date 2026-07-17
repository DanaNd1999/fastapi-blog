from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # automatically looks for DATABASE_URL in the .env file
    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    
    # configures pydantic to read from the .env file
    model_config = SettingsConfigDict(env_file=".env", extra='ignore')

# create a single instance to be used throughout the app
settings = Settings()