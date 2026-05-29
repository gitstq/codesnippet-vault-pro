"""Configuration management for CodeSnippet Vault Pro."""

from functools import lru_cache
from typing import List, Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application
    APP_NAME: str = "CodeSnippet Vault Pro"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = Field(default=False, alias="DEBUG")

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 1

    # Database
    DATABASE_URL: str = Field(
        default="sqlite:///./codesnippet_vault.db",
        alias="DATABASE_URL",
    )
    DATABASE_POOL_SIZE: int = 5
    DATABASE_MAX_OVERFLOW: int = 10

    # Security
    SECRET_KEY: str = Field(
        default="your-secret-key-change-in-production",
        alias="SECRET_KEY",
    )
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ALGORITHM: str = "HS256"

    # AI/GLM Configuration
    GLM_API_KEY: Optional[str] = Field(default=None, alias="GLM_API_KEY")
    GLM_API_BASE: str = Field(
        default="https://open.bigmodel.cn/api/paas/v4",
        alias="GLM_API_BASE",
    )
    GLM_MODEL: str = Field(default="glm-4-flash", alias="GLM_MODEL")
    ENABLE_AI_FEATURES: bool = Field(default=True, alias="ENABLE_AI_FEATURES")

    # Search
    DEFAULT_SEARCH_LIMIT: int = 20
    MAX_SEARCH_LIMIT: int = 100
    SEMANTIC_SEARCH_THRESHOLD: float = 0.7

    # Features
    ENABLE_TEAM_FEATURES: bool = True
    MAX_SNIPPETS_PER_USER: int = 1000
    MAX_SNIPPET_SIZE: int = 65536  # 64KB

    # CORS
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"],
        alias="CORS_ORIGINS",
    )

    @property
    def database_async_url(self) -> str:
        """Get async database URL."""
        if self.DATABASE_URL.startswith("sqlite"):
            return self.DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///")
        return self.DATABASE_URL


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
