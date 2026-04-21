from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://quebeck:quebeck123@localhost:5432/ativos"
    secret_key: str = "changeme-super-secret-key-minimum-32-characters"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 480
    ollama_url: str = "http://ollama:11434"
    ollama_model: str = "llama3.2:3b"
    environment: str = "development"

    class Config:
        env_file = ".env"


settings = Settings()
