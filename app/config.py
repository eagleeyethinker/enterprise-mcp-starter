from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = Field(default="MCP Production Starter", alias="APP_NAME")
    app_env: str = Field(default="dev", alias="APP_ENV")
    host: str = Field(default="0.0.0.0", alias="HOST")
    port: int = Field(default=8000, alias="PORT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    allowed_bearer_tokens: str = Field(default="dev-token-1", alias="ALLOWED_BEARER_TOKENS")
    rate_limit_requests: int = Field(default=60, alias="RATE_LIMIT_REQUESTS")
    rate_limit_window_seconds: int = Field(default=60, alias="RATE_LIMIT_WINDOW_SECONDS")
    max_refund_amount: float = Field(default=1000.0, alias="MAX_REFUND_AMOUNT")
    enable_dangerous_tools: bool = Field(default=False, alias="ENABLE_DANGEROUS_TOOLS")

    @property
    def token_set(self) -> set[str]:
        return {token.strip() for token in self.allowed_bearer_tokens.split(",") if token.strip()}


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
