from pydantic import BaseSettings

class Settings(BaseSettings):
    # API configuration
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Redis configuration
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0

    # Numerator API configuration
    NUMERATOR_API_URL: str = "http://0.0.0.0:3000/numerator"

    # Json-server configuration
    JSON_SERVER_URL: str = "http://0.0.0.0:8080"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        
settings = Settings()