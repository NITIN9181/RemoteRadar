# backend/app/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── App ────────────────────────────────────────────────────────────────
    APP_NAME: str = "RemoteRadar"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development | production

    # ── Supabase ───────────────────────────────────────────────────────────
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_ROLE_KEY: str
    DATABASE_URL: str  # postgresql://user:pass@host:port/dbname

    # ── CORS ──────────────────────────────────────────────────────────────
    FRONTEND_URL: str = "http://localhost:3000"
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]

    # ── Scheduler ─────────────────────────────────────────────────────────
    SCRAPER_INTERVAL_HOURS: int = 6
    SCRAPER_ENABLED: bool = True

    # ── Scraping ──────────────────────────────────────────────────────────
    REQUEST_TIMEOUT_SECONDS: int = 30
    REQUEST_DELAY_SECONDS: float = 2.0
    MAX_RETRIES: int = 3
    USER_AGENT: str = (
        "Mozilla/5.0 (compatible; RemoteRadar/1.0; personal job search tool)"
    )

    # ── Email Alerts (Phase 2) ─────────────────────────────────────────────
    RESEND_API_KEY: Optional[str] = None
    ALERT_FROM_EMAIL: str = "alerts@remoteradar.local"
    ALERT_TO_EMAIL: Optional[str] = None

    # ── Redis / Upstash (Phase 2) ──────────────────────────────────────────
    UPSTASH_REDIS_URL: Optional[str] = None
    UPSTASH_REDIS_TOKEN: Optional[str] = None

    # ── NVIDIA NIM / LLM (Phase 3) ────────────────────────────────────────
    NVIDIA_API_KEY: Optional[str] = None
    NVIDIA_BASE_URL: str = "https://integrate.api.nvidia.com/v1"

    # ── User Profile ──────────────────────────────────────────────────────
    ALERT_MIN_MATCH_SCORE: float = 0.6


@lru_cache()
def get_settings() -> Settings:
    return Settings()
