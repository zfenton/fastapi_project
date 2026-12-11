"""Config variables and environmental variables"""

# ====== IMPORTS ======
## Global
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_hostname: str
    database_port: str
    database_password: str
    database_name: str
    database_username: str
    
    secret_key: str
    token_algorithm: str
    access_token_expire_minutes: int

    
    # class Config:
    #     env_file="app.env"
        
    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings = Settings()
