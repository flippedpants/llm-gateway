from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    min_connection_pool_size: int = 2
    max_connection_pool_size: int = 10

    log_level: str

    gemini_api_key: str

    class Config:
        env_file = "../.env"

settings = Settings()  # pyright: ignore[reportCallIssue]