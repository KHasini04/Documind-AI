from functools import lru_cache
from pathlib import Path

from pydantic import Field, PostgresDsn, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DocuMind AI"
    app_env: str = "development"
    api_host: str = "127.0.0.1"
    api_port: int = 8000
    frontend_origin: str = "http://127.0.0.1:5173"
    allowed_origins: str | None = None  # Comma-separated list of allowed origins (e.g. "https://app.vercel.app,http://localhost:5173")

    @property
    def cors_origins(self) -> list[str]:
        origins = [self.frontend_origin.rstrip("/")]
        if self.allowed_origins:
            for o in self.allowed_origins.split(","):
                cleaned = o.strip().rstrip("/")
                if cleaned and cleaned not in origins:
                    origins.append(cleaned)
        return origins
    database_url: PostgresDsn = "postgresql+psycopg://postgres:replace-me@127.0.0.1:5432/documind"
    auth_secret_key: SecretStr | None = None
    access_token_minutes: int = 15
    refresh_token_days: int = 14
    email_provider: str = "resend"  # "resend", "brevo", "apps_script", "mock"
    resend_api_key: SecretStr | None = None
    email_from: str | None = None
    brevo_api_key: SecretStr | None = None
    brevo_sender_email: str | None = None
    brevo_sender_name: str = "DocuMind AI"
    apps_script_email_url: str | None = None
    apps_script_email_secret: SecretStr | None = None
    email_daily_budget: int = Field(default=250, ge=1, le=10000)
    email_auth_reserved_budget: int = Field(default=50, ge=1, le=1000)
    password_reset_url: str | None = None
    password_reset_minutes: int = Field(default=30, ge=5, le=120)
    email_timeout_seconds: float = Field(default=10, gt=0, le=30)
    auth_cookie_name: str = "documind_refresh"
    document_storage_dir: Path = Path("data/documents")
    max_upload_size_bytes: int = Field(default=25 * 1024 * 1024, gt=0)
    embedding_provider: str = "gemini"
    embedding_model: str = "gemini-embedding-2"
    embedding_dimensions: int = Field(default=768, ge=128, le=3072)
    embedding_api_key: SecretStr | None = None
    embedding_timeout_seconds: float = Field(default=30.0, gt=0, le=300)
    embedding_batch_size: int = Field(default=16, ge=1, le=100)
    embedding_max_rpm: int = Field(default=80, ge=1, le=1000)
    embedding_max_tpm: int = Field(default=24000, ge=100, le=1000000)
    embedding_max_rpd: int = Field(default=900, ge=1, le=100000)
    embedding_max_batch_tokens: int = Field(default=6000, ge=100, le=24000)
    embedding_tpm_window_seconds: float = Field(default=60.0, gt=0)
    embedding_rpd_window_seconds: float = Field(default=86400.0, gt=0)
    embedding_max_retries: int = Field(default=2, ge=0, le=5)
    embedding_retry_base_seconds: float = Field(default=0.25, gt=0, le=5)
    embedding_retry_max_seconds: float = Field(default=2.0, gt=0, le=30)
    chroma_storage_dir: Path = Path("data/chroma")
    chroma_collection_name: str = "documind_chunks"
    chroma_upsert_batch_size: int = Field(default=100, ge=1, le=1000)
    generation_provider: str = "gemini"
    generation_model: str = "gemini-3.5-flash-lite"
    generation_api_key: SecretStr | None = None
    generation_timeout_seconds: float = Field(default=30.0, gt=0, le=300)
    generation_max_retries: int = Field(default=2, ge=0, le=5)
    generation_temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    generation_max_tokens: int = Field(default=1024, ge=64, le=8192)

    @model_validator(mode="after")
    def _sync_gemini_api_keys(self) -> "Settings":
        if self.generation_api_key is None and self.embedding_api_key is not None:
            self.generation_api_key = self.embedding_api_key
        elif self.embedding_api_key is None and self.generation_api_key is not None:
            self.embedding_api_key = self.generation_api_key
        if (self.email_provider or "").lower() == "apps_script":
            if "email_daily_budget" not in self.model_fields_set:
                self.email_daily_budget = 80
            if "email_auth_reserved_budget" not in self.model_fields_set:
                self.email_auth_reserved_budget = 20
        return self

    model_config = SettingsConfigDict(
        env_file=(
            Path(__file__).resolve().parent.parent.parent / ".env",
            ".env",
            "backend/.env",
        ),
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
