from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    MODEL_NAME: str = "gpt-4.1"

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379

    MYSQL_URL: str

    ERP_API: str
    ERP_TOKEN: str

    class Config:
        env_file = ".env"

settings = Settings()