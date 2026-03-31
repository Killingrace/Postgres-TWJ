from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_URL: Path = Path(__file__).parent.parent.parent


class Settings(BaseSettings):
    DB_NAME: str = "db_name"
    DB_USER: str = "db_user"
    DB_HOST: str = "db_host"
    DB_PORT: int = 0000
    DB_PASSWORD: str = "db_password"
    PRIV_KEY: Path
    PUB_KEY: Path 
    ALGORITHM: str = "RS256"
    COOKIE_NAME: str = "refresh_token"

    model_config = SettingsConfigDict(env_file=BASE_URL / ".env")


    @property
    def PRIVATE_KEY(self) -> str:
        return (BASE_URL / self.PRIV_KEY).read_text()

    @property
    def PUBLIC_KEY(self) -> str:
        return (BASE_URL / self.PUB_KEY).read_text()

    ALGORITHM: str
    ACCESS_TOKEN_EXP: int = 900
    REFRESH_TOKEN_EXP: int = 604800

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

settings = Settings() # type: ignore