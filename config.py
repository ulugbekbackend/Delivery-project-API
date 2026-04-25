from pydantic import BaseSettings

class Settings(BaseSettings):
    # DB
    db_user: str
    db_password: str
    db_host: str
    db_port: int
    db_name: str

    # App
    secret_key: str
    sql_echo: bool = False

    class Config:
        env_file = '.env'

settings = Settings()