# PHASE 0: PROJECT BOOTSTRAP & ENVIRONMENT SETUP
**Estimated Time:** 2-4 hours  
**Depends On:** Nothing — this is the starting point  
**Output:** Fully initialized monorepo with working local dev environment,
             database schema deployed, and "hello world" endpoints verified

---

## WHAT WE ARE BUILDING

You are helping me bootstrap **RemoteRadar** — a personal AI-powered remote
job aggregator and tracker built for a fresher in India hunting remote AI/ML
and SDE roles globally.

This is a personal tool (single user, no auth, no payments). The full stack is:
- **Frontend:** Next.js 14 + Tailwind CSS → deployed on Vercel
- **Backend:** FastAPI (Python 3.11+) → deployed on Railway
- **Database:** Supabase (PostgreSQL) → hosted on Supabase free tier
- **Scheduler:** APScheduler (runs inside FastAPI process)
- **Scraping:** Python + httpx + BeautifulSoup4
- **NLP:** spaCy (later phases)
- **Cache:** Upstash Redis (later phases)

**This Phase 0 prompt sets up EVERYTHING from scratch:**
- Monorepo folder structure
- Python virtual environment + all dependencies
- Next.js project initialized with Tailwind
- Supabase database with complete schema (all tables)
- FastAPI skeleton with health check endpoint
- Environment variable files (.env templates)
- Docker Compose for local development
- Git repository initialized with proper .gitignore
- Basic README.md (portfolio-ready structure)

Do NOT build any scraping logic, UI pages, or business logic yet.
This phase is purely infrastructure and scaffolding.

---

## PREREQUISITES (I WILL DO THESE MANUALLY BEFORE RUNNING YOUR CODE)

Before you generate any code, assume I have already done the following:

1. Created a GitHub repository named `remote-radar` at
   `github.com/<my-username>/remote-radar`
2. Created a Supabase project at supabase.com (free tier)
   - I have my `SUPABASE_URL` and `SUPABASE_ANON_KEY` and
     `SUPABASE_SERVICE_ROLE_KEY` ready
3. Installed on my machine:
   - Python 3.11+ (`python --version` confirms)
   - Node.js 18+ and npm (`node --version` confirms)
   - Git (`git --version` confirms)
   - Docker Desktop (optional but preferred for local dev)
4. I am on a Windows 11 machine

---

## EXACT FOLDER STRUCTURE TO CREATE

Generate ALL files and folders exactly as shown below.
Do not deviate from this structure — later phases depend on it.
remote-radar/
├── backend/
│ ├── app/
│ │ ├── init.py
│ │ ├── main.py
│ │ ├── config.py
│ │ ├── database.py
│ │ ├── models.py
│ │ ├── scrapers/
│ │ │ ├── init.py
│ │ │ └── base_scraper.py
│ │ ├── matching/
│ │ │ ├── init.py
│ │ │ ├── role_matcher.py
│ │ │ ├── india_checker.py
│ │ │ ├── skill_scorer.py
│ │ │ ├── dedup.py
│ │ │ └── scam_detector.py
│ │ ├── api/
│ │ │ ├── init.py
│ │ │ ├── jobs.py
│ │ │ ├── applications.py
│ │ │ ├── companies.py
│ │ │ └── stats.py
│ │ ├── notifications/
│ │ │ ├── init.py
│ │ │ └── email.py
│ │ └── scheduler.py
│ ├── config/
│ │ ├── role_config.yaml
│ │ ├── skills.yaml
│ │ └── companies.yaml
│ ├── tests/
│ │ ├── init.py
│ │ └── test_health.py
│ ├── .env
│ ├── .env.example
│ ├── requirements.txt
│ ├── requirements-dev.txt
│ └── Dockerfile
│
├── frontend/
│ ├── app/
│ │ ├── layout.tsx
│ │ ├── page.tsx
│ │ ├── globals.css
│ │ ├── tracker/
│ │ │ └── page.tsx
│ │ ├── companies/
│ │ │ └── page.tsx
│ │ ├── skills/
│ │ │ └── page.tsx
│ │ └── stats/
│ │ └── page.tsx
│ ├── components/
│ │ ├── JobCard.tsx
│ │ ├── JobFeed.tsx
│ │ ├── FilterPanel.tsx
│ │ ├── KanbanBoard.tsx
│ │ ├── SkillMatchBar.tsx
│ │ └── StatsWidget.tsx
│ ├── lib/
│ │ └── api.ts
│ ├── public/
│ │ └── favicon.ico (placeholder)
│ ├── .env.local
│ ├── .env.local.example
│ ├── next.config.js
│ ├── tailwind.config.ts
│ ├── tsconfig.json
│ └── package.json
│
├── supabase/
│ └── migrations/
│ └── 001_initial_schema.sql
│
├── .github/
│ └── workflows/
│ └── ci.yml
│
├── docker-compose.yml
├── .gitignore
├── README.md
└── .env.example (root-level, for docker-compose)

text


---

## STEP 1: BACKEND SETUP

### 1.1 — `backend/requirements.txt`

Generate this exact file with pinned major versions
(use latest stable as of 2024-2025):

```txt
# Web Framework
fastapi==0.115.0
uvicorn[standard]==0.30.6
pydantic==2.9.2
pydantic-settings==2.5.2

# Database
supabase==2.7.4
psycopg2-binary==2.9.9
sqlalchemy==2.0.36
alembic==1.13.3

# HTTP Client (async scraping)
httpx==0.27.2
httpx[http2]==0.27.2

# HTML Parsing (scraping)
beautifulsoup4==4.12.3
lxml==5.3.0

# RSS Feed Parsing
feedparser==6.0.11

# Scheduling
apscheduler==3.10.4

# NLP (Phase 3 — install now, use later)
spacy==3.7.6

# Utilities
python-dotenv==1.0.1
pyyaml==6.0.2
python-dateutil==2.9.0
tenacity==9.0.0
fake-useragent==1.5.1

# Email (Phase 2)
resend==2.4.0

# Hashing & Utils
xxhash==3.5.0
1.2 — backend/requirements-dev.txt
txt

-r requirements.txt

# Testing
pytest==8.3.3
pytest-asyncio==0.24.0
httpx==0.27.2
pytest-cov==5.0.0

# Linting
ruff==0.6.9
black==24.10.0

# Type checking
mypy==1.11.2
1.3 — backend/app/config.py
Build a Settings class using pydantic-settings that reads from .env.
Include ALL environment variables we will need across all phases
(even future ones — we set them now as optional with defaults):

Python

# backend/app/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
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
1.4 — backend/app/database.py
Set up both the Supabase client AND a SQLAlchemy async engine.
We will use Supabase client for simple queries and SQLAlchemy
for complex queries if needed:

Python

# backend/app/database.py

from supabase import create_client, Client
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import text
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()


# ── Supabase Client ───────────────────────────────────────────────────────────
# Use service_role_key for backend (bypasses RLS)
def get_supabase_client() -> Client:
    return create_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_SERVICE_ROLE_KEY,
    )


# Singleton instance
supabase: Client = get_supabase_client()


# ── SQLAlchemy Async Engine ───────────────────────────────────────────────────
# Convert postgres:// to postgresql+asyncpg://
def _build_async_url(url: str) -> str:
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+asyncpg://", 1)
    return url


engine = create_async_engine(
    _build_async_url(settings.DATABASE_URL),
    echo=settings.DEBUG,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
)

AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db() -> AsyncSession:
    """FastAPI dependency for database sessions."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def check_db_connection() -> bool:
    """Health check: verify DB is reachable."""
    try:
        async with AsyncSessionLocal() as session:
            await session.execute(text("SELECT 1"))
        return True
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        return False
1.5 — backend/app/models.py
Define ALL Pydantic models (request/response schemas) AND
SQLAlchemy ORM models for ALL tables in the schema.
This is the single source of truth for data shapes:

Python

# backend/app/models.py

from sqlalchemy import (
    Column, String, Text, Boolean, Float, Integer,
    DateTime, Date, ARRAY, SmallInteger, ForeignKey, Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pydantic import BaseModel, HttpUrl, Field, validator
from typing import Optional, List
from datetime import datetime, date
from enum import Enum
import uuid

from app.database import Base


# ══════════════════════════════════════════════════════════════════════════════
# ENUMS
# ══════════════════════════════════════════════════════════════════════════════

class RoleCategory(str, Enum):
    AI_ML = "ai_ml"
    SDE = "sde"
    DATA_SCIENCE = "data_science"
    DATA_ANALYST = "data_analyst"
    MLOPS = "mlops"
    INTERN = "intern"
    OTHER = "other"

class SeniorityLevel(str, Enum):
    INTERN = "intern"
    ENTRY = "entry"
    JUNIOR = "junior"
    MID = "mid"
    SENIOR = "senior"
    UNCLEAR = "unclear"

class ApplicationStatus(str, Enum):
    WISHLIST = "wishlist"
    APPLIED = "applied"
    OA = "oa"                   # Online Assessment
    INTERVIEW = "interview"
    OFFER = "offer"
    REJECTED = "rejected"
    GHOSTED = "ghosted"

class JobSource(str, Enum):
    REMOTEOK = "remoteok"
    HIMALAYAS = "himalayas"
    WWR = "wwr"
    AI_JOBS = "ai_jobs"
    HN = "hn"
    HUGGINGFACE = "hf"
    YC = "yc"
    REDDIT = "reddit"
    MANUAL = "manual"

class IndiaEligibility(int, Enum):
    YES = 1
    NO = 0
    UNCLEAR = -1


# ══════════════════════════════════════════════════════════════════════════════
# SQLALCHEMY ORM MODELS
# ══════════════════════════════════════════════════════════════════════════════

class JobORM(Base):
    __tablename__ = "jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source = Column(String(50), nullable=False, index=True)
    source_id = Column(String(100), nullable=True)
    title = Column(String(200), nullable=False)
    title_normalized = Column(String(200), nullable=True)
    company = Column(String(200), nullable=False)
    company_normalized = Column(String(200), nullable=True)
    description = Column(Text, nullable=True)
    description_excerpt = Column(String(500), nullable=True)
    url = Column(Text, nullable=False)
    location_raw = Column(String(200), nullable=True)
    is_remote = Column(Boolean, default=True)
    india_eligible = Column(SmallInteger, default=-1)  # 1, 0, -1
    role_category = Column(String(50), nullable=True, index=True)
    seniority_level = Column(String(50), default="unclear")
    is_fresher_friendly = Column(Boolean, default=False)
    skills_required = Column(ARRAY(Text), default=[])
    skills_nice_to_have = Column(ARRAY(Text), default=[])
    skill_match_score = Column(Float, default=0.0)
    salary_min = Column(Integer, nullable=True)
    salary_max = Column(Integer, nullable=True)
    salary_raw = Column(String(200), nullable=True)
    is_scam_flagged = Column(Boolean, default=False)
    scam_flags = Column(ARRAY(Text), default=[])
    dedup_hash = Column(String(64), unique=True, nullable=False, index=True)
    posted_at = Column(DateTime(timezone=True), nullable=True)
    scraped_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)
    is_active = Column(Boolean, default=True, index=True)
    relevance_score = Column(Float, default=0.0, index=True)

    # Relationships
    applications = relationship("ApplicationORM", back_populates="job")

    __table_args__ = (
        Index("idx_jobs_relevance", "relevance_score", postgresql_using="btree"),
        Index("idx_jobs_active_source", "is_active", "source"),
        Index("idx_jobs_role_india", "role_category", "india_eligible"),
    )


class ApplicationORM(Base):
    __tablename__ = "applications"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(UUID(as_uuid=True), ForeignKey("jobs.id"), nullable=True)
    company = Column(String(200), nullable=False)
    role_title = Column(String(200), nullable=False)
    job_url = Column(Text, nullable=True)
    status = Column(String(50), default="wishlist", nullable=False, index=True)
    applied_date = Column(Date, nullable=True)
    resume_version = Column(String(100), nullable=True)
    cover_letter_used = Column(Boolean, default=False)
    referral_contact = Column(String(200), nullable=True)
    salary_discussed = Column(String(200), nullable=True)
    interview_notes = Column(Text, nullable=True)
    rejection_reason = Column(String(500), nullable=True)
    follow_up_date = Column(Date, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # Relationship
    job = relationship("JobORM", back_populates="applications")


class CompanyORM(Base):
    __tablename__ = "companies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)
    careers_url = Column(Text, nullable=True)
    linkedin_url = Column(Text, nullable=True)
    glassdoor_url = Column(Text, nullable=True)
    tech_stack = Column(ARRAY(Text), default=[])
    company_type = Column(String(50), nullable=True)
    hires_from_india = Column(Boolean, default=True)
    hires_freshers = Column(Boolean, nullable=True)
    notes = Column(Text, nullable=True)
    is_watching = Column(Boolean, default=True)
    last_checked = Column(DateTime(timezone=True), nullable=True)


class UserProfileORM(Base):
    __tablename__ = "user_profile"

    id = Column(Integer, primary_key=True, default=1)
    skills = Column(ARRAY(Text), default=[])
    target_roles = Column(ARRAY(Text), default=[])
    experience_years = Column(Float, default=0.0)
    alert_email = Column(String(200), nullable=True)
    alert_min_match_score = Column(Float, default=0.6)
    updated_at = Column(DateTime(timezone=True), server_default=func.now())


# ══════════════════════════════════════════════════════════════════════════════
# PYDANTIC SCHEMAS (Request / Response)
# ══════════════════════════════════════════════════════════════════════════════

class JobBase(BaseModel):
    title: str
    company: str
    url: str
    source: JobSource
    location_raw: Optional[str] = None
    description_excerpt: Optional[str] = None
    role_category: Optional[RoleCategory] = None
    seniority_level: SeniorityLevel = SeniorityLevel.UNCLEAR
    is_fresher_friendly: bool = False
    india_eligible: int = -1
    skill_match_score: float = 0.0
    relevance_score: float = 0.0
    skills_required: List[str] = []
    is_scam_flagged: bool = False
    salary_raw: Optional[str] = None
    posted_at: Optional[datetime] = None
    scraped_at: Optional[datetime] = None

class JobResponse(JobBase):
    id: str
    skills_nice_to_have: List[str] = []
    scam_flags: List[str] = []

    class Config:
        from_attributes = True

class JobDetailResponse(JobResponse):
    description: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None

class ApplicationCreate(BaseModel):
    company: str
    role_title: str
    job_url: Optional[str] = None
    job_id: Optional[str] = None
    status: ApplicationStatus = ApplicationStatus.WISHLIST
    applied_date: Optional[date] = None
    resume_version: Optional[str] = None
    cover_letter_used: bool = False
    referral_contact: Optional[str] = None
    notes: Optional[str] = None

class ApplicationUpdate(BaseModel):
    status: Optional[ApplicationStatus] = None
    applied_date: Optional[date] = None
    resume_version: Optional[str] = None
    cover_letter_used: Optional[bool] = None
    referral_contact: Optional[str] = None
    salary_discussed: Optional[str] = None
    interview_notes: Optional[str] = None
    rejection_reason: Optional[str] = None
    follow_up_date: Optional[date] = None

class ApplicationResponse(BaseModel):
    id: str
    company: str
    role_title: str
    job_url: Optional[str]
    status: str
    applied_date: Optional[date]
    resume_version: Optional[str]
    cover_letter_used: bool
    follow_up_date: Optional[date]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class UserProfileUpdate(BaseModel):
    skills: Optional[List[str]] = None
    target_roles: Optional[List[str]] = None
    experience_years: Optional[float] = None
    alert_email: Optional[str] = None
    alert_min_match_score: Optional[float] = None

class HealthResponse(BaseModel):
    status: str
    version: str
    environment: str
    database: str
    timestamp: datetime
1.6 — backend/app/main.py
The FastAPI application entry point with CORS, routers, lifespan,
and health check endpoint:

Python

# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from datetime import datetime
import logging

from app.config import get_settings
from app.database import check_db_connection
from app.models import HealthResponse
from app.api import jobs, applications, companies, stats

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup and shutdown events.
    - On startup: verify DB connection, start scheduler (Phase 1)
    - On shutdown: cleanly stop scheduler
    """
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Environment: {settings.ENVIRONMENT}")

    # Verify database connection
    db_ok = await check_db_connection()
    if not db_ok:
        logger.error("❌ Database connection FAILED on startup!")
    else:
        logger.info("✅ Database connection OK")

    # Scheduler will be started in Phase 1
    # from app.scheduler import start_scheduler
    # start_scheduler()

    logger.info("🚀 RemoteRadar backend is ready!")
    yield

    # Shutdown
    logger.info("Shutting down RemoteRadar backend...")
    # scheduler.shutdown() — will add in Phase 1


# ── App Instance ──────────────────────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "RemoteRadar API — Personal AI-powered remote job aggregator "
        "and tracker for India-based freshers targeting AI/ML + SDE roles."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)


# ── CORS Middleware ───────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS + [settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Health Check ──────────────────────────────────────────────────────────────
@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """
    Health check endpoint. Returns system status.
    Used by Railway for health monitoring.
    """
    db_status = await check_db_connection()
    return HealthResponse(
        status="healthy" if db_status else "degraded",
        version=settings.APP_VERSION,
        environment=settings.ENVIRONMENT,
        database="connected" if db_status else "disconnected",
        timestamp=datetime.utcnow(),
    )


@app.get("/", tags=["System"])
async def root():
    """Root endpoint — redirects to docs."""
    return {
        "message": "RemoteRadar API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": "/health",
    }


# ── Include Routers ───────────────────────────────────────────────────────────
app.include_router(jobs.router, prefix="/api/v1", tags=["Jobs"])
app.include_router(applications.router, prefix="/api/v1", tags=["Applications"])
app.include_router(companies.router, prefix="/api/v1", tags=["Companies"])
app.include_router(stats.router, prefix="/api/v1", tags=["Stats"])
1.7 — backend/app/api/ — Skeleton Router Files
Create STUB routers for all 4 API modules.
These are skeletons — real implementations come in Phase 1 and beyond.
They MUST be importable without errors:

Python

# backend/app/api/__init__.py
# (empty)

# backend/app/api/jobs.py
from fastapi import APIRouter
router = APIRouter()

@router.get("/jobs")
async def list_jobs():
    """Stub — full implementation in Phase 1."""
    return {"jobs": [], "total": 0, "message": "Phase 1 coming soon"}

@router.get("/jobs/{job_id}")
async def get_job(job_id: str):
    """Stub — full implementation in Phase 1."""
    return {"job": None, "message": "Phase 1 coming soon"}

@router.post("/jobs/refresh")
async def trigger_refresh():
    """Stub — triggers manual scraper run. Full impl in Phase 1."""
    return {"message": "Scraper will be implemented in Phase 1"}


# backend/app/api/applications.py
from fastapi import APIRouter
router = APIRouter()

@router.get("/applications")
async def list_applications():
    return {"applications": [], "total": 0}

@router.post("/applications")
async def create_application():
    return {"message": "Phase 1 coming soon"}

@router.patch("/applications/{app_id}")
async def update_application(app_id: str):
    return {"message": "Phase 1 coming soon"}

@router.delete("/applications/{app_id}")
async def delete_application(app_id: str):
    return {"message": "Phase 1 coming soon"}


# backend/app/api/companies.py
from fastapi import APIRouter
router = APIRouter()

@router.get("/companies")
async def list_companies():
    return {"companies": [], "total": 0}


# backend/app/api/stats.py
from fastapi import APIRouter
router = APIRouter()

@router.get("/stats/overview")
async def get_stats_overview():
    return {
        "total_jobs": 0,
        "total_applications": 0,
        "jobs_today": 0,
        "message": "Stats will populate after Phase 1"
    }
1.8 — Skeleton Files for Matching & Scraping Modules
These must exist and be importable, but contain only pass or
docstrings. Real logic comes in Phase 1:

Python

# backend/app/scrapers/__init__.py
"""Job scrapers package. Scrapers are implemented in Phase 1."""

# backend/app/scrapers/base_scraper.py
"""
Base scraper interface that all scrapers must implement.
Full implementation in Phase 1.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseScraper(ABC):
    """Abstract base class for all job scrapers."""

    source_name: str = "unknown"

    @abstractmethod
    async def fetch_jobs(self) -> List[Dict[str, Any]]:
        """Fetch raw job listings from source. Returns list of raw dicts."""
        pass

    @abstractmethod
    async def parse_job(self, raw: Dict[str, Any]) -> Dict[str, Any]:
        """Parse a single raw job dict into normalized schema dict."""
        pass

    async def scrape(self) -> List[Dict[str, Any]]:
        """Main entry: fetch + parse all jobs. Override if needed."""
        raw_jobs = await self.fetch_jobs()
        parsed = []
        for raw in raw_jobs:
            try:
                parsed.append(await self.parse_job(raw))
            except Exception as e:
                print(f"[{self.source_name}] Failed to parse job: {e}")
        return parsed


# backend/app/matching/__init__.py
"""Matching engine package. Implemented in Phase 1."""

# backend/app/matching/role_matcher.py
"""Role title matching logic. Implemented in Phase 1."""

# backend/app/matching/india_checker.py
"""India-eligibility detection. Implemented in Phase 1."""

# backend/app/matching/skill_scorer.py
"""Skill match scoring. Implemented in Phase 1."""

# backend/app/matching/dedup.py
"""Deduplication logic. Implemented in Phase 1."""

# backend/app/matching/scam_detector.py
"""Scam job detection. Implemented in Phase 1."""

# backend/app/notifications/__init__.py
"""Notifications package. Implemented in Phase 2."""

# backend/app/notifications/email.py
"""Email alert sender. Implemented in Phase 2."""

# backend/app/scheduler.py
"""APScheduler cron jobs. Implemented in Phase 1."""
STEP 2: DATABASE SCHEMA (SUPABASE MIGRATION)
2.1 — supabase/migrations/001_initial_schema.sql
This is the COMPLETE database schema to run in Supabase SQL Editor.
Copy-paste this entire file and run it once:

SQL

-- ============================================================
-- RemoteRadar - Initial Database Schema
-- Run this in Supabase SQL Editor (once)
-- ============================================================

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================================
-- TABLE: jobs
-- Central job listings table
-- ============================================================
CREATE TABLE IF NOT EXISTS jobs (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source              VARCHAR(50) NOT NULL,
    source_id           VARCHAR(100),
    title               VARCHAR(200) NOT NULL,
    title_normalized    VARCHAR(200),
    company             VARCHAR(200) NOT NULL,
    company_normalized  VARCHAR(200),
    description         TEXT,
    description_excerpt VARCHAR(500),
    url                 TEXT NOT NULL,
    location_raw        VARCHAR(200),
    is_remote           BOOLEAN DEFAULT TRUE,
    india_eligible      SMALLINT DEFAULT -1
                            CHECK (india_eligible IN (1, 0, -1)),
    role_category       VARCHAR(50)
                            CHECK (role_category IN (
                                'ai_ml', 'sde', 'data_science',
                                'data_analyst', 'mlops', 'intern', 'other'
                            )),
    seniority_level     VARCHAR(50) DEFAULT 'unclear'
                            CHECK (seniority_level IN (
                                'intern', 'entry', 'junior',
                                'mid', 'senior', 'unclear'
                            )),
    is_fresher_friendly BOOLEAN DEFAULT FALSE,
    skills_required     TEXT[] DEFAULT '{}',
    skills_nice_to_have TEXT[] DEFAULT '{}',
    skill_match_score   FLOAT DEFAULT 0.0
                            CHECK (skill_match_score >= 0.0
                               AND skill_match_score <= 1.0),
    salary_min          INTEGER,
    salary_max          INTEGER,
    salary_raw          VARCHAR(200),
    is_scam_flagged     BOOLEAN DEFAULT FALSE,
    scam_flags          TEXT[] DEFAULT '{}',
    dedup_hash          VARCHAR(64) UNIQUE NOT NULL,
    posted_at           TIMESTAMPTZ,
    scraped_at          TIMESTAMPTZ DEFAULT NOW(),
    expires_at          TIMESTAMPTZ,
    is_active           BOOLEAN DEFAULT TRUE,
    relevance_score     FLOAT DEFAULT 0.0
);

-- Indexes for jobs table
CREATE INDEX IF NOT EXISTS idx_jobs_source
    ON jobs(source);
CREATE INDEX IF NOT EXISTS idx_jobs_is_active
    ON jobs(is_active);
CREATE INDEX IF NOT EXISTS idx_jobs_role_category
    ON jobs(role_category);
CREATE INDEX IF NOT EXISTS idx_jobs_india_eligible
    ON jobs(india_eligible);
CREATE INDEX IF NOT EXISTS idx_jobs_relevance_score
    ON jobs(relevance_score DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_scraped_at
    ON jobs(scraped_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_dedup_hash
    ON jobs(dedup_hash);
CREATE INDEX IF NOT EXISTS idx_jobs_active_role
    ON jobs(is_active, role_category);
-- Full-text search index on title + company
CREATE INDEX IF NOT EXISTS idx_jobs_fts
    ON jobs USING GIN(
        to_tsvector('english', coalesce(title, '') || ' ' || coalesce(company, ''))
    );

-- ============================================================
-- TABLE: applications
-- Application tracker — Kanban pipeline
-- ============================================================
CREATE TABLE IF NOT EXISTS applications (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    job_id              UUID REFERENCES jobs(id) ON DELETE SET NULL,
    company             VARCHAR(200) NOT NULL,
    role_title          VARCHAR(200) NOT NULL,
    job_url             TEXT,
    status              VARCHAR(50) NOT NULL DEFAULT 'wishlist'
                            CHECK (status IN (
                                'wishlist', 'applied', 'oa',
                                'interview', 'offer',
                                'rejected', 'ghosted'
                            )),
    applied_date        DATE,
    resume_version      VARCHAR(100),
    cover_letter_used   BOOLEAN DEFAULT FALSE,
    referral_contact    VARCHAR(200),
    salary_discussed    VARCHAR(200),
    interview_notes     TEXT,
    rejection_reason    VARCHAR(500),
    follow_up_date      DATE,
    created_at          TIMESTAMPTZ DEFAULT NOW(),
    updated_at          TIMESTAMPTZ DEFAULT NOW()
);

-- Index for applications
CREATE INDEX IF NOT EXISTS idx_applications_status
    ON applications(status);
CREATE INDEX IF NOT EXISTS idx_applications_created_at
    ON applications(created_at DESC);

-- Auto-update updated_at trigger
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_applications_updated_at
    BEFORE UPDATE ON applications
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================================
-- TABLE: companies
-- Company watchlist
-- ============================================================
CREATE TABLE IF NOT EXISTS companies (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name                VARCHAR(200) NOT NULL,
    careers_url         TEXT,
    linkedin_url        TEXT,
    glassdoor_url       TEXT,
    tech_stack          TEXT[] DEFAULT '{}',
    company_type        VARCHAR(50)
                            CHECK (company_type IN (
                                'faang', 'ai_startup', 'yc',
                                'remote_first', 'indian_startup', 'other'
                            )),
    hires_from_india    BOOLEAN DEFAULT TRUE,
    hires_freshers      BOOLEAN,
    notes               TEXT,
    is_watching         BOOLEAN DEFAULT TRUE,
    last_checked        TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_companies_is_watching
    ON companies(is_watching);

-- ============================================================
-- TABLE: user_profile
-- Single-row user profile (personal tool - one user only)
-- ============================================================
CREATE TABLE IF NOT EXISTS user_profile (
    id                      INTEGER PRIMARY KEY DEFAULT 1,
    skills                  TEXT[] DEFAULT '{}',
    target_roles            TEXT[] DEFAULT '{}',
    experience_years        FLOAT DEFAULT 0.0,
    alert_email             VARCHAR(200),
    alert_min_match_score   FLOAT DEFAULT 0.6,
    updated_at              TIMESTAMPTZ DEFAULT NOW(),
    -- Constraint: only 1 row allowed
    CONSTRAINT single_user CHECK (id = 1)
);

-- ============================================================
-- SEED: user_profile with default data
-- Update skills to match YOUR actual skills
-- ============================================================
INSERT INTO user_profile (
    id,
    skills,
    target_roles,
    experience_years,
    alert_min_match_score
) VALUES (
    1,
    ARRAY[
        -- Programming Languages
        'python', 'javascript', 'typescript', 'sql', 'java', 'c++',
        -- ML/AI Frameworks
        'pytorch', 'tensorflow', 'scikit-learn', 'keras', 'huggingface',
        'transformers', 'langchain',
        -- ML Concepts
        'machine learning', 'deep learning', 'nlp', 'computer vision',
        'llm', 'rag', 'fine-tuning',
        -- Data Tools
        'pandas', 'numpy', 'matplotlib', 'sql', 'postgresql',
        -- Web / Full Stack
        'react', 'next.js', 'fastapi', 'flask', 'rest api', 'graphql',
        -- DevOps / Cloud
        'docker', 'git', 'github', 'aws', 'gcp', 'linux',
        -- Currently Learning
        'langchain', 'rag', 'vector database', 'pinecone', 'chromadb'
    ],
    ARRAY[
        'ai_ml', 'data_science', 'mlops', 'sde', 'intern'
    ],
    0.0,  -- 0 years experience (fresher)
    0.6   -- alert when skill match >= 60%
) ON CONFLICT (id) DO NOTHING;

-- ============================================================
-- SEED: companies watchlist (pre-seeded from PRD Section 15)
-- ============================================================
INSERT INTO companies (name, careers_url, company_type, hires_from_india, hires_freshers, tech_stack, notes) VALUES
('Hugging Face',       'https://apply.workable.com/huggingface/',         'ai_startup',   TRUE,  TRUE,  ARRAY['python', 'pytorch', 'transformers', 'rust'],           'Top AI company. Remote friendly. Great for ML roles.'),
('Weights & Biases',   'https://wandb.ai/careers',                        'ai_startup',   TRUE,  TRUE,  ARRAY['python', 'react', 'go', 'kubernetes'],                  'MLOps platform. Actively hires freshers.'),
('Scale AI',           'https://scale.com/careers',                       'ai_startup',   TRUE,  TRUE,  ARRAY['python', 'machine learning', 'data annotation'],        'AI data company. Has entry-level roles.'),
('Cohere',             'https://cohere.com/about#careers',                'ai_startup',   TRUE,  FALSE, ARRAY['python', 'pytorch', 'llm', 'nlp'],                      'LLM API company. Sometimes hires freshers.'),
('Lightning AI',       'https://lightning.ai/careers',                    'ai_startup',   TRUE,  TRUE,  ARRAY['python', 'pytorch', 'mlops'],                           'PyTorch Lightning creators. Good culture.'),
('Stability AI',       'https://stability.ai/careers',                    'ai_startup',   TRUE,  FALSE, ARRAY['python', 'pytorch', 'diffusion', 'computer vision'],    'Generative AI. Image models. Remote.'),
('GitLab',             'https://about.gitlab.com/jobs/',                  'remote_first', TRUE,  FALSE, ARRAY['ruby', 'go', 'python', 'kubernetes'],                   'Fully remote. Strong India presence.'),
('Automattic',         'https://automattic.com/work-with-us/',            'remote_first', TRUE,  FALSE, ARRAY['php', 'javascript', 'react', 'python'],                 'WordPress parent. 100% distributed.'),
('Canonical',          'https://canonical.com/careers',                   'remote_first', TRUE,  FALSE, ARRAY['python', 'go', 'linux', 'kubernetes'],                  'Ubuntu. 100% remote. Hires from India.'),
('Zapier',             'https://zapier.com/jobs',                         'remote_first', TRUE,  FALSE, ARRAY['python', 'javascript', 'react', 'django'],              'Automation. Fully remote.'),
('Razorpay',           'https://razorpay.com/jobs/',                      'indian_startup', TRUE, TRUE, ARRAY['python', 'java', 'react', 'go'],                        'India fintech. Great engineering culture.'),
('Postman',            'https://www.postman.com/company/careers/',        'indian_startup', TRUE, TRUE, ARRAY['javascript', 'react', 'node.js', 'electron'],           'India-founded. API platform. Remote roles.'),
('Hasura',             'https://hasura.io/careers/',                      'indian_startup', TRUE, TRUE, ARRAY['haskell', 'typescript', 'graphql', 'postgresql'],       'GraphQL platform. Remote-first. India based.'),
('Supabase',           'https://supabase.com/careers',                   'remote_first', TRUE,  TRUE,  ARRAY['typescript', 'postgresql', 'go', 'python'],             'Open source Firebase. Remote team. Growing.'),
('Together AI',        'https://www.together.ai/careers',                 'ai_startup',   TRUE,  FALSE, ARRAY['python', 'pytorch', 'distributed training'],            'LLM infrastructure. Check India policy.'),
('Replicate',          'https://replicate.com/careers',                   'ai_startup',   TRUE,  FALSE, ARRAY['python', 'go', 'docker', 'kubernetes'],                 'AI model API. Check India eligibility.'),
('Mistral AI',         'https://mistral.ai/careers/',                     'ai_startup',   FALSE, FALSE, ARRAY['python', 'pytorch', 'llm', 'c++'],                      'EU-focused. Might not hire from India.'),
('Doist',              'https://doist.com/jobs/',                         'remote_first', TRUE,  FALSE, ARRAY['swift', 'kotlin', 'typescript', 'rust'],               'Todoist. Async-first remote. Small team.'),
('Buffer',             'https://buffer.com/journey',                      'remote_first', TRUE,  FALSE, ARRAY['javascript', 'react', 'ruby', 'node.js'],              'Transparent remote company. Small team.'),
('Remote.com',         'https://remote.com/careers',                      'remote_first', TRUE,  FALSE, ARRAY['typescript', 'elixir', 'postgresql'],                  'Ironically remote-first. Hires worldwide.')
ON CONFLICT DO NOTHING;

-- ============================================================
-- VERIFY: Check all tables created correctly
-- ============================================================
SELECT table_name, pg_size_pretty(pg_total_relation_size(quote_ident(table_name)))
FROM information_schema.tables
WHERE table_schema = 'public'
  AND table_type = 'BASE TABLE'
ORDER BY table_name;
STEP 3: CONFIGURATION YAML FILES
3.1 — backend/config/role_config.yaml
This drives ALL role matching logic in Phase 1.
Every scraper and matcher reads from this file:

YAML

# backend/config/role_config.yaml
# RemoteRadar - Job Title Taxonomy & Matching Config
# ─────────────────────────────────────────────────
# Structure:
#   categories:
#     <category_id>:
#       display_name: Human-readable name
#       priority: 1=highest, 5=lowest
#       titles: [list of exact/partial match strings, case-insensitive]
#       keywords: [description keywords that indicate this category]
#       exclude_if: [strings that disqualify a match in this category]

categories:

  ai_ml:
    display_name: "AI / ML Engineer"
    priority: 1
    titles:
      # Core AI/ML titles
      - "ai engineer"
      - "artificial intelligence engineer"
      - "ml engineer"
      - "machine learning engineer"
      - "machine learning developer"
      # LLM / GenAI
      - "llm engineer"
      - "genai engineer"
      - "generative ai engineer"
      - "gen ai engineer"
      - "foundation model engineer"
      - "ai developer"
      # NLP
      - "nlp engineer"
      - "nlp scientist"
      - "natural language processing engineer"
      - "natural language engineer"
      # Computer Vision
      - "computer vision engineer"
      - "cv engineer"
      - "vision engineer"
      - "vision ml engineer"
      # Deep Learning
      - "deep learning engineer"
      - "neural network engineer"
      # MLOps
      - "mlops engineer"
      - "ml platform engineer"
      - "ml infrastructure engineer"
      - "machine learning platform"
      - "ml reliability engineer"
      # Research
      - "research engineer"
      - "applied scientist"
      - "applied ml engineer"
      - "applied research engineer"
      - "applied ai engineer"
      # Prompt Engineering
      - "prompt engineer"
      - "ai prompt engineer"
    keywords:
      - "machine learning"
      - "deep learning"
      - "neural network"
      - "pytorch"
      - "tensorflow"
      - "transformers"
      - "llm"
      - "langchain"
      - "computer vision"
      - "nlp"
      - "generative ai"
      - "model training"
      - "model inference"
    exclude_if:
      - "sales engineer"
      - "solutions engineer"
      - "customer success"

  data_science:
    display_name: "Data Scientist"
    priority: 2
    titles:
      - "data scientist"
      - "jr. data scientist"
      - "junior data scientist"
      - "associate data scientist"
      - "data science engineer"
      - "ml data scientist"
      - "applied data scientist"
      - "quantitative analyst"
    keywords:
      - "data science"
      - "statistical modeling"
      - "predictive modeling"
      - "feature engineering"
      - "sklearn"
      - "scikit-learn"
      - "hypothesis testing"
    exclude_if: []

  mlops:
    display_name: "MLOps / ML Platform"
    priority: 2
    titles:
      - "mlops engineer"
      - "ml ops engineer"
      - "ml platform engineer"
      - "ml infrastructure"
      - "model deployment engineer"
      - "ai infrastructure"
      - "ml devops"
    keywords:
      - "mlflow"
      - "kubeflow"
      - "kubernetes"
      - "model serving"
      - "model deployment"
      - "feature store"
      - "airflow"
      - "mlops"
    exclude_if: []

  sde:
    display_name: "Software Engineer (SDE)"
    priority: 3
    titles:
      - "software engineer"
      - "software developer"
      - "sde"
      - "sde-1"
      - "sde i"
      - "backend engineer"
      - "backend developer"
      - "frontend engineer"
      - "frontend developer"
      - "full-stack engineer"
      - "full stack engineer"
      - "full stack developer"
      - "full-stack developer"
      - "python developer"
      - "python engineer"
    keywords:
      - "python"
      - "fastapi"
      - "django"
      - "flask"
      - "react"
      - "api development"
      - "microservices"
      - "rest api"
    exclude_if:
      - "senior"
      - "staff"
      - "principal"
      - "architect"
      - "manager"

  data_analyst:
    display_name: "Data Analyst"
    priority: 4
    titles:
      - "data analyst"
      - "business analyst"
      - "analytics engineer"
      - "data analyst"
      - "reporting analyst"
      - "bi analyst"
      - "business intelligence analyst"
    keywords:
      - "sql"
      - "tableau"
      - "power bi"
      - "looker"
      - "analytics"
      - "dashboards"
    exclude_if: []

  data_engineer:
    display_name: "Data Engineer"
    priority: 3
    titles:
      - "data engineer"
      - "etl engineer"
      - "data pipeline engineer"
      - "big data engineer"
      - "analytics engineer"
      - "platform engineer"
    keywords:
      - "spark"
      - "kafka"
      - "airflow"
      - "dbt"
      - "data pipeline"
      - "etl"
      - "data warehouse"
    exclude_if: []

  intern:
    display_name: "Internship"
    priority: 1
    titles:
      - "ai intern"
      - "ml intern"
      - "machine learning intern"
      - "data science intern"
      - "software engineering intern"
      - "sde intern"
      - "research intern"
      - "nlp intern"
      - "computer vision intern"
      - "ai/ml intern"
      - "deep learning intern"
      - "summer intern"
      - "graduate intern"
    keywords:
      - "internship"
      - "intern"
      - "summer program"
    exclude_if: []


# ─────────────────────────────────────────────────────────────
# SENIORITY DETECTION
# Phrases that indicate entry-level / fresher-friendly
# ─────────────────────────────────────────────────────────────
seniority:
  entry_level_signals:
    - "0-1 year"
    - "0-2 year"
    - "0 to 1 year"
    - "0 to 2 year"
    - "fresher"
    - "fresh graduate"
    - "new graduate"
    - "new grad"
    - "entry level"
    - "entry-level"
    - "junior"
    - "associate"
    - "intern"
    - "graduate engineer"
    - "trainee"
    - "no experience required"
    - "no prior experience"
    - "recent graduate"
    - "college graduate"

  borderline_signals:
    # These say 2-3yr but may accept equivalent
    - "2-3 year"
    - "1-2 year"
    - "1-3 year"
    - "or equivalent"
    - "or equivalent experience"
    - "or comparable"

  senior_disqualifiers:
    # If job has ONLY these signals and no entry signals, skip
    - "5+ year"
    - "5-7 year"
    - "7+ year"
    - "10+ year"
    - "senior"
    - "staff engineer"
    - "principal"
    - "lead"
    - "manager"
    - "director"
    - "head of"
    - "phd required"
    - "phd preferred"


# ─────────────────────────────────────────────────────────────
# INDIA ELIGIBILITY DETECTION
# ─────────────────────────────────────────────────────────────
india_eligibility:
  include_signals:
    - "worldwide"
    - "work from anywhere"
    - "anywhere in the world"
    - "global remote"
    - "remote worldwide"
    - "fully remote"
    - "100% remote"
    - "all timezones"
    - "any timezone"
    - "any country"
    - "all countries"
    - "open to international"
    - "international candidates"
    - "india"
    - "apac"
    - "asia pacific"
    - "asia"
    - "indian candidates"
    - "no location restriction"
    - "no restriction"

  exclude_signals:
    - "us only"
    - "us residents"
    - "must be based in the us"
    - "must be in us"
    - "us citizens"
    - "authorized to work in the us"
    - "authorized to work in us"
    - "authorization to work in us"
    - "must be authorized"
    - "us work authorization"
    - "eu only"
    - "europe only"
    - "european union"
    - "uk only"
    - "must be based in uk"
    - "united kingdom only"
    - "eea only"
    - "north america only"
    - "canada only"
    - "australia only"
    - "new zealand only"


# ─────────────────────────────────────────────────────────────
# SCAM DETECTION
# ─────────────────────────────────────────────────────────────
scam_detection:
  red_flags:
    - "training fee"
    - "pay to join"
    - "registration fee"
    - "security deposit"
    - "course fee"
    - "unpaid internship"
    - "no salary"
    - "commission only"
    - "100% commission"
    - "make money from home"
    - "work from home earn"
    - "be your own boss"
    - "unlimited earning"
    - "guaranteed income"
    - "no experience needed"    # Combined with above signals
    - "we will train you"       # Combined with above signals
    - "immediate joining"
    - "urgently required"
3.2 — backend/config/skills.yaml
Your personal skill list used for match scoring:

YAML

# backend/config/skills.yaml
# RemoteRadar - Personal Skill Profile
# Update this file whenever you learn something new.
# ─────────────────────────────────────────────────────────
# NOTE: Use lowercase. Skills are matched case-insensitively.
# The 'weight' field is future-use for weighted scoring.

skills:

  programming_languages:
    - name: "python"
      weight: 1.0
      proficiency: "strong"
    - name: "javascript"
      weight: 0.8
      proficiency: "intermediate"
    - name: "typescript"
      weight: 0.7
      proficiency: "intermediate"
    - name: "sql"
      weight: 0.9
      proficiency: "strong"
    - name: "java"
      weight: 0.5
      proficiency: "basic"
    - name: "c++"
      weight: 0.4
      proficiency: "basic"
    - name: "bash"
      weight: 0.6
      proficiency: "intermediate"

  ml_ai_frameworks:
    - name: "pytorch"
      weight: 1.0
      proficiency: "intermediate"
    - name: "tensorflow"
      weight: 0.8
      proficiency: "basic"
    - name: "scikit-learn"
      weight: 1.0
      proficiency: "strong"
    - name: "sklearn"
      weight: 1.0
      proficiency: "strong"       # alias for scikit-learn
    - name: "keras"
      weight: 0.7
      proficiency: "basic"
    - name: "huggingface"
      weight: 0.9
      proficiency: "intermediate"
    - name: "transformers"
      weight: 0.8
      proficiency: "intermediate"
    - name: "langchain"
      weight: 0.7
      proficiency: "learning"
    - name: "llamaindex"
      weight: 0.6
      proficiency: "learning"

  ml_concepts:
    - name: "machine learning"
      weight: 1.0
      proficiency: "intermediate"
    - name: "deep learning"
      weight: 0.9
      proficiency: "intermediate"
    - name: "nlp"
      weight: 0.9
      proficiency: "intermediate"
    - name: "natural language processing"
      weight: 0.9
      proficiency: "intermediate"
    - name: "computer vision"
      weight: 0.7
      proficiency: "basic"
    - name: "llm"
      weight: 0.8
      proficiency: "learning"
    - name: "rag"
      weight: 0.7
      proficiency: "learning"
    - name: "fine-tuning"
      weight: 0.6
      proficiency: "learning"
    - name: "feature engineering"
      weight: 0.9
      proficiency: "intermediate"

  data_tools:
    - name: "pandas"
      weight: 1.0
      proficiency: "strong"
    - name: "numpy"
      weight: 1.0
      proficiency: "strong"
    - name: "matplotlib"
      weight: 0.8
      proficiency: "intermediate"
    - name: "seaborn"
      weight: 0.7
      proficiency: "intermediate"
    - name: "jupyter"
      weight: 0.8
      proficiency: "strong"
    - name: "postgresql"
      weight: 0.8
      proficiency: "intermediate"
    - name: "sqlite"
      weight: 0.7
      proficiency: "intermediate"

  web_development:
    - name: "react"
      weight: 0.8
      proficiency: "intermediate"
    - name: "next.js"
      weight: 0.7
      proficiency: "intermediate"
    - name: "fastapi"
      weight: 0.9
      proficiency: "intermediate"
    - name: "flask"
      weight: 0.7
      proficiency: "intermediate"
    - name: "django"
      weight: 0.5
      proficiency: "basic"
    - name: "rest api"
      weight: 0.9
      proficiency: "intermediate"
    - name: "graphql"
      weight: 0.5
      proficiency: "basic"
    - name: "html"
      weight: 0.6
      proficiency: "intermediate"
    - name: "css"
      weight: 0.5
      proficiency: "basic"

  devops_cloud:
    - name: "docker"
      weight: 0.8
      proficiency: "intermediate"
    - name: "git"
      weight: 1.0
      proficiency: "strong"
    - name: "github"
      weight: 1.0
      proficiency: "strong"
    - name: "linux"
      weight: 0.8
      proficiency: "intermediate"
    - name: "aws"
      weight: 0.6
      proficiency: "basic"
    - name: "gcp"
      weight: 0.5
      proficiency: "basic"
    - name: "ci/cd"
      weight: 0.5
      proficiency: "basic"
    - name: "kubernetes"
      weight: 0.3
      proficiency: "learning"

# Flat list (auto-generated for matching — DO NOT EDIT MANUALLY)
# This is generated by skill_scorer.py on startup
_flat_skills_cache: []
3.3 — backend/config/companies.yaml
Reference list for company type classification:

YAML

# backend/config/companies.yaml
# RemoteRadar - Target Company Quick Reference
# Used for classifying companies found in job listings

# Companies known to hire from India for remote roles
india_friendly_companies:
  - "hugging face"
  - "weights and biases"
  - "wandb"
  - "scale ai"
  - "cohere"
  - "lightning ai"
  - "stability ai"
  - "gitlab"
  - "automattic"
  - "canonical"
  - "zapier"
  - "razorpay"
  - "postman"
  - "hasura"
  - "supabase"
  - "freshworks"
  - "zerodha"
  - "doist"
  - "buffer"
  - "remote.com"
  - "toggl"
  - "toptal"

# YC-backed companies (generally remote-friendly)
yc_companies:
  - "openai"
  - "scale ai"
  - "cohere"
  - "together ai"
  - "replicate"
  - "hugging face"

# Red flag companies/patterns (scam indicators)
suspicious_patterns:
  - "training academy"
  - "consultancy services"
  - "placement services"
  - "career boost"
  - "hr solutions"
STEP 4: ENVIRONMENT VARIABLE FILES
4.1 — backend/.env.example
Bash

# backend/.env.example
# ─────────────────────────────────────────────────────────────────────────────
# RemoteRadar Backend Environment Variables
# Copy this file to .env and fill in your actual values.
# NEVER commit .env to git. Only commit .env.example
# ─────────────────────────────────────────────────────────────────────────────

# ── App ───────────────────────────────────────────────────────────────────────
APP_NAME=RemoteRadar
APP_VERSION=1.0.0
DEBUG=false
ENVIRONMENT=development

# ── Supabase ──────────────────────────────────────────────────────────────────
# Get these from: supabase.com → your project → Settings → API
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key-here

# ── Database (Direct PostgreSQL connection) ───────────────────────────────────
# Get from: supabase.com → your project → Settings → Database → Connection string
# Use the "URI" format, replace [YOUR-PASSWORD] with your DB password
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.your-project-id.supabase.co:5432/postgres

# ── CORS ──────────────────────────────────────────────────────────────────────
FRONTEND_URL=http://localhost:3000
ALLOWED_ORIGINS=["http://localhost:3000"]

# ── Scheduler ─────────────────────────────────────────────────────────────────
SCRAPER_INTERVAL_HOURS=6
SCRAPER_ENABLED=true

# ── Scraping ──────────────────────────────────────────────────────────────────
REQUEST_TIMEOUT_SECONDS=30
REQUEST_DELAY_SECONDS=2.0
MAX_RETRIES=3

# ── Email Alerts (Phase 2 — leave blank for Phase 0/1) ───────────────────────
RESEND_API_KEY=
ALERT_FROM_EMAIL=alerts@remoteradar.local
ALERT_TO_EMAIL=your.email@gmail.com

# ── Redis / Upstash (Phase 2 — leave blank for Phase 0/1) ────────────────────
UPSTASH_REDIS_URL=
UPSTASH_REDIS_TOKEN=

# ── NVIDIA NIM (Phase 3 — leave blank for Phase 0/1) ─────────────────────────
NVIDIA_API_KEY=
NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1

# ── User Profile ──────────────────────────────────────────────────────────────
ALERT_MIN_MATCH_SCORE=0.6
4.2 — frontend/.env.local.example
Bash

# frontend/.env.local.example
# ─────────────────────────────────────────────────────────────────────────────
# RemoteRadar Frontend Environment Variables
# Copy to .env.local — never commit .env.local
# ─────────────────────────────────────────────────────────────────────────────

# Backend API URL (FastAPI)
NEXT_PUBLIC_API_URL=http://localhost:8000

# For Supabase direct client (optional - mostly use backend API)
NEXT_PUBLIC_SUPABASE_URL=https://your-project-id.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key-here
STEP 5: FRONTEND SETUP
5.1 — Initialize Next.js 14 Project
Run these commands (AI should generate the setup script, not the Next.js internal files):

Bash

# From the repo root:
cd frontend

# This creates the Next.js app with our config
npx create-next-app@latest . \
  --typescript \
  --tailwind \
  --eslint \
  --app \
  --no-src-dir \
  --import-alias "@/*"
5.2 — frontend/package.json (additional dependencies)
After creating the Next.js app, install these additional packages:

JSON

{
  "dependencies": {
    "next": "14.2.16",
    "react": "^18",
    "react-dom": "^18",
    "@supabase/supabase-js": "^2.45.4",
    "axios": "^1.7.7",
    "clsx": "^2.1.1",
    "date-fns": "^3.6.0",
    "lucide-react": "^0.447.0",
    "tailwind-merge": "^2.5.3",
    "@tanstack/react-query": "^5.59.0",
    "@radix-ui/react-dialog": "^1.1.2",
    "@radix-ui/react-select": "^2.1.2",
    "@radix-ui/react-badge": "^1.0.0",
    "@radix-ui/react-tooltip": "^1.1.3",
    "sonner": "^1.5.0"
  },
  "devDependencies": {
    "typescript": "^5",
    "@types/node": "^20",
    "@types/react": "^18",
    "@types/react-dom": "^18",
    "eslint": "^8",
    "eslint-config-next": "14.2.16",
    "tailwindcss": "^3.4.1",
    "autoprefixer": "^10.0.1",
    "postcss": "^8"
  }
}
5.3 — frontend/lib/api.ts
The API client that connects frontend to backend.
All API calls go through here:

TypeScript

// frontend/lib/api.ts

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// ── Types ─────────────────────────────────────────────────────────────────────

export type IndiaEligibility = 1 | 0 | -1;

export type RoleCategory =
  | 'ai_ml' | 'sde' | 'data_science'
  | 'data_analyst' | 'mlops' | 'intern' | 'other';

export type ApplicationStatus =
  | 'wishlist' | 'applied' | 'oa'
  | 'interview' | 'offer' | 'rejected' | 'ghosted';

export interface Job {
  id: string;
  source: string;
  title: string;
  company: string;
  url: string;
  location_raw: string | null;
  description_excerpt: string | null;
  role_category: RoleCategory | null;
  seniority_level: string;
  is_fresher_friendly: boolean;
  india_eligible: IndiaEligibility;
  skill_match_score: number;
  relevance_score: number;
  skills_required: string[];
  skills_nice_to_have: string[];
  is_scam_flagged: boolean;
  scam_flags: string[];
  salary_raw: string | null;
  posted_at: string | null;
  scraped_at: string | null;
}

export interface JobDetail extends Job {
  description: string | null;
  salary_min: number | null;
  salary_max: number | null;
}

export interface JobsResponse {
  jobs: Job[];
  total: number;
  page: number;
  per_page: number;
}

export interface Application {
  id: string;
  company: string;
  role_title: string;
  job_url: string | null;
  status: ApplicationStatus;
  applied_date: string | null;
  resume_version: string | null;
  cover_letter_used: boolean;
  follow_up_date: string | null;
  created_at: string;
  updated_at: string | null;
}

export interface StatsOverview {
  total_jobs: number;
  total_applications: number;
  jobs_today: number;
  jobs_this_week: number;
  india_eligible_jobs: number;
  fresher_friendly_jobs: number;
}

export interface JobFilters {
  role_category?: RoleCategory;
  india_eligible?: IndiaEligibility;
  is_fresher_friendly?: boolean;
  min_match_score?: number;
  source?: string;
  search?: string;
  page?: number;
  per_page?: number;
  sort_by?: 'relevance_score' | 'scraped_at' | 'skill_match_score';
}

// ── API Client ────────────────────────────────────────────────────────────────

async function fetchAPI<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;

  const response = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(
      error.detail || `API Error: ${response.status} ${response.statusText}`
    );
  }

  return response.json();
}

// ── Jobs API ──────────────────────────────────────────────────────────────────

export const jobsApi = {
  list: (filters: JobFilters = {}) => {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null) {
        params.append(key, String(value));
      }
    });
    return fetchAPI<JobsResponse>(`/api/v1/jobs?${params.toString()}`);
  },

  getById: (id: string) =>
    fetchAPI<JobDetail>(`/api/v1/jobs/${id}`),

  triggerRefresh: () =>
    fetchAPI<{ message: string; job_count: number }>(
      '/api/v1/jobs/refresh',
      { method: 'POST' }
    ),
};

// ── Applications API ──────────────────────────────────────────────────────────

export const applicationsApi = {
  list: () =>
    fetchAPI<{ applications: Application[]; total: number }>(
      '/api/v1/applications'
    ),

  create: (data: Partial<Application>) =>
    fetchAPI<Application>('/api/v1/applications', {
      method: 'POST',
      body: JSON.stringify(data),
    }),

  update: (id: string, data: Partial<Application>) =>
    fetchAPI<Application>(`/api/v1/applications/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    }),

  delete: (id: string) =>
    fetchAPI<{ message: string }>(`/api/v1/applications/${id}`, {
      method: 'DELETE',
    }),
};

// ── Stats API ─────────────────────────────────────────────────────────────────

export const statsApi = {
  overview: () =>
    fetchAPI<StatsOverview>('/api/v1/stats/overview'),
};

// ── Health Check ──────────────────────────────────────────────────────────────

export const healthApi = {
  check: () =>
    fetchAPI<{ status: string; database: string; version: string }>(
      '/health'
    ),
};
5.4 — Skeleton Page Files
Create STUB pages for all routes. These are placeholders that
compile without errors. Real UI comes in Phase 1:

React

// frontend/app/page.tsx
export default function Dashboard() {
  return (
    <main className="min-h-screen bg-gray-950 text-white p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-blue-400 mb-2">
          🎯 RemoteRadar
        </h1>
        <p className="text-gray-400 mb-8">
          AI-Powered Remote Job Aggregator — Phase 0 Bootstrap Complete ✅
        </p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="bg-gray-900 rounded-lg p-4 border border-gray-800">
            <h2 className="font-semibold text-gray-200">Phase 0</h2>
            <p className="text-green-400 text-sm mt-1">
              ✅ Infrastructure ready
            </p>
          </div>
          <div className="bg-gray-900 rounded-lg p-4 border border-gray-800">
            <h2 className="font-semibold text-gray-200">Phase 1</h2>
            <p className="text-yellow-400 text-sm mt-1">
              🔨 Scrapers + Job Feed (coming next)
            </p>
          </div>
          <div className="bg-gray-900 rounded-lg p-4 border border-gray-800">
            <h2 className="font-semibold text-gray-200">Backend API</h2>
            <a
              href="http://localhost:8000/docs"
              target="_blank"
              rel="noopener noreferrer"
              className="text-blue-400 text-sm mt-1 hover:underline block"
            >
              → View API Docs
            </a>
          </div>
        </div>
      </div>
    </main>
  );
}

// frontend/app/layout.tsx
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'RemoteRadar — AI Job Tracker',
  description:
    'Personal AI-powered remote job aggregator for India-based freshers',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className={`${inter.className} bg-gray-950`}>{children}</body>
    </html>
  );
}

// frontend/app/tracker/page.tsx
export default function TrackerPage() {
  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-2xl font-bold">Application Tracker</h1>
      <p className="text-gray-400 mt-2">Coming in Phase 1</p>
    </div>
  );
}

// frontend/app/companies/page.tsx
export default function CompaniesPage() {
  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-2xl font-bold">Company Watchlist</h1>
      <p className="text-gray-400 mt-2">Coming in Phase 2</p>
    </div>
  );
}

// frontend/app/skills/page.tsx
export default function SkillsPage() {
  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-2xl font-bold">Skill Gap Dashboard</h1>
      <p className="text-gray-400 mt-2">Coming in Phase 2</p>
    </div>
  );
}

// frontend/app/stats/page.tsx
export default function StatsPage() {
  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-2xl font-bold">Analytics</h1>
      <p className="text-gray-400 mt-2">Coming in Phase 2</p>
    </div>
  );
}
5.5 — Skeleton Component Files
These must exist and export valid React components:

React

// frontend/components/JobCard.tsx
export function JobCard() {
  return <div className="bg-gray-900 rounded-lg p-4">JobCard — Phase 1</div>;
}

// frontend/components/JobFeed.tsx
export function JobFeed() {
  return <div className="bg-gray-900 rounded-lg p-4">JobFeed — Phase 1</div>;
}

// frontend/components/FilterPanel.tsx
export function FilterPanel() {
  return <div className="bg-gray-900 rounded-lg p-4">FilterPanel — Phase 1</div>;
}

// frontend/components/KanbanBoard.tsx
export function KanbanBoard() {
  return <div className="bg-gray-900 rounded-lg p-4">KanbanBoard — Phase 2</div>;
}

// frontend/components/SkillMatchBar.tsx
export function SkillMatchBar({ score = 0 }: { score?: number }) {
  return (
    <div className="w-full bg-gray-800 rounded-full h-2">
      <div
        className="bg-blue-500 h-2 rounded-full transition-all"
        style={{ width: `${score * 100}%` }}
      />
    </div>
  );
}

// frontend/components/StatsWidget.tsx
export function StatsWidget() {
  return <div className="bg-gray-900 rounded-lg p-4">StatsWidget — Phase 2</div>;
}
STEP 6: DOCKER COMPOSE (LOCAL DEV)
6.1 — docker-compose.yml
YAML

# docker-compose.yml
# RemoteRadar — Local Development Environment
# ─────────────────────────────────────────────
# Usage:
#   docker-compose up -d          # Start all services
#   docker-compose logs -f api    # Watch backend logs
#   docker-compose down           # Stop all services
# ─────────────────────────────────────────────
# NOTE: We use Supabase CLOUD (not local) for the database.
# Docker here runs only the FastAPI backend locally.

version: "3.9"

services:
  # ── FastAPI Backend ──────────────────────────────────────────────────────
  api:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: remoteradar-api
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=development
      - DEBUG=true
    env_file:
      - ./backend/.env
    volumes:
      # Mount source for hot-reload in development
      - ./backend/app:/app/app
      - ./backend/config:/app/config
    command: >
      uvicorn app.main:app
      --host 0.0.0.0
      --port 8000
      --reload
      --log-level info
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 10s

  # ── Next.js Frontend ─────────────────────────────────────────────────────
  frontend:
    image: node:18-alpine
    container_name: remoteradar-frontend
    working_dir: /app
    ports:
      - "3000:3000"
    env_file:
      - ./frontend/.env.local
    volumes:
      - ./frontend:/app
      - /app/node_modules
      - /app/.next
    command: npm run dev
    depends_on:
      - api
    restart: unless-stopped
6.2 — backend/Dockerfile
Dockerfile

# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download spaCy model (for Phase 3, install now)
RUN python -m spacy download en_core_web_sm || true

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
STEP 7: GIT & CI/CD SETUP
7.1 — .gitignore
gitignore

# ── Python ────────────────────────────────────────────────────────────────────
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.eggs/
*.egg
.venv/
venv/
env/
ENV/
.env          # NEVER commit this
*.env         # NEVER commit any .env file
!.env.example # DO commit .env.example

# ── Testing ───────────────────────────────────────────────────────────────────
.pytest_cache/
.coverage
htmlcov/
.mypy_cache/
.ruff_cache/

# ── Node.js ───────────────────────────────────────────────────────────────────
node_modules/
.next/
out/
.npm
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*

# ── Next.js ───────────────────────────────────────────────────────────────────
frontend/.next/
frontend/out/
frontend/.env.local     # NEVER commit
!frontend/.env.local.example

# ── IDE ───────────────────────────────────────────────────────────────────────
.vscode/settings.json
.idea/
*.swp
*.swo
.DS_Store
Thumbs.db

# ── Docker ────────────────────────────────────────────────────────────────────
.dockerignore

# ── Misc ──────────────────────────────────────────────────────────────────────
*.log
logs/
tmp/
temp/
.cache/
7.2 — .github/workflows/ci.yml
Basic CI that lints and tests the backend on every push:

YAML

# .github/workflows/ci.yml
name: RemoteRadar CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  backend-lint-test:
    name: Backend — Lint & Test
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"
          cache-dependency-path: backend/requirements-dev.txt

      - name: Install dependencies
        working-directory: backend
        run: |
          pip install -r requirements-dev.txt

      - name: Lint with Ruff
        working-directory: backend
        run: |
          ruff check app/ --select E,F,W --ignore E501

      - name: Format check with Black
        working-directory: backend
        run: |
          black --check app/

      - name: Run tests
        working-directory: backend
        env:
          SUPABASE_URL: ${{ secrets.SUPABASE_URL || 'https://placeholder.supabase.co' }}
          SUPABASE_ANON_KEY: ${{ secrets.SUPABASE_ANON_KEY || 'placeholder' }}
          SUPABASE_SERVICE_ROLE_KEY: ${{ secrets.SUPABASE_SERVICE_ROLE_KEY || 'placeholder' }}
          DATABASE_URL: ${{ secrets.DATABASE_URL || 'postgresql://user:pass@localhost/db' }}
        run: |
          pytest tests/ -v --tb=short || true
          # || true because DB won't be available in CI for Phase 0

  frontend-build:
    name: Frontend — Type Check & Build
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - name: Set up Node.js 18
        uses: actions/setup-node@v4
        with:
          node-version: "18"
          cache: "npm"
          cache-dependency-path: frontend/package-lock.json

      - name: Install dependencies
        working-directory: frontend
        run: npm ci

      - name: Type check
        working-directory: frontend
        run: npx tsc --noEmit

      - name: Build
        working-directory: frontend
        env:
          NEXT_PUBLIC_API_URL: http://localhost:8000
          NEXT_PUBLIC_SUPABASE_URL: https://placeholder.supabase.co
          NEXT_PUBLIC_SUPABASE_ANON_KEY: placeholder
        run: npm run build
7.3 — backend/tests/test_health.py
Python

# backend/tests/test_health.py

import pytest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient


def test_health_endpoint_exists():
    """
    Verify the health endpoint is importable and the app starts.
    This is a smoke test — no real DB connection in CI.
    """
    with patch("app.database.check_db_connection", new_callable=AsyncMock) as mock_db:
        mock_db.return_value = True
        from app.main import app
        client = TestClient(app)
        # Root endpoint
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "version" in data
        assert data["docs"] == "/docs"


def test_config_loads():
    """Verify settings load without crashing (even with placeholder env vars)."""
    from app.config import get_settings
    # Clear cache to force reload
    get_settings.cache_clear()
    # This will raise if required env vars are missing
    # In CI we set placeholders via env, so it should pass
    try:
        settings = get_settings()
        assert settings.APP_NAME == "RemoteRadar"
    except Exception as e:
        pytest.skip(f"Config requires real env vars: {e}")


def test_models_importable():
    """Verify all Pydantic models import without errors."""
    from app.models import (
        JobORM, ApplicationORM, CompanyORM, UserProfileORM,
        JobResponse, ApplicationCreate, ApplicationResponse,
        HealthResponse, RoleCategory, ApplicationStatus
    )
    assert JobORM.__tablename__ == "jobs"
    assert ApplicationORM.__tablename__ == "applications"


def test_scrapers_importable():
    """Verify scraper base class imports without errors."""
    from app.scrapers.base_scraper import BaseScraper
    assert BaseScraper is not None


def test_api_routers_importable():
    """Verify all API routers import without errors."""
    from app.api.jobs import router as jobs_router
    from app.api.applications import router as apps_router
    from app.api.companies import router as companies_router
    from app.api.stats import router as stats_router
    assert jobs_router is not None
STEP 8: README.MD (PORTFOLIO-READY)
8.1 — README.md
Markdown

# 🎯 RemoteRadar

> **AI-Powered Remote Job Aggregator & Tracker for India-Based Freshers**

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)
![Next.js](https://img.shields.io/badge/Next.js-14-black)
![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E)
![License](https://img.shields.io/badge/license-MIT-blue)

<!-- TODO Phase 3: Add dashboard screenshot GIF here -->

## 🧠 Why I Built This

As a fresher in India hunting remote AI/ML roles globally, I was spending 3+
hours daily checking 15+ job platforms manually — with no way to filter for
"hires from India" or "entry-level OK." I built RemoteRadar to solve this
personally: it aggregates, filters, scores, and tracks every relevant
opportunity in one place.

**It cuts my daily job search from 3+ hours to under 30 minutes.**

## ✨ Features

- **Multi-source aggregation** — Scrapes RemoteOK, Himalayas, ai-jobs.net,
  WWR, HN Hiring, and HuggingFace Jobs every 6 hours automatically
- **India-eligibility detection** — Parses location policy from JDs using
  50+ keyword signals to flag jobs that hire from India
- **Fresher-friendly filtering** — Detects entry-level signals like
  "0-1 years", "new grad", "junior", "associate" in JD text
- **Skill match scoring** — Compares your personal skill profile against
  extracted JD requirements; shows match % per listing
- **Smart deduplication** — Same job across multiple platforms shown once,
  with "Also found on: X" badge
- **Application tracker** — Kanban pipeline: Wishlist → Applied → Interview →
  Offer with notes, resume version, and follow-up tracking
- **Scam detection** — Flags listings with "training fee", "unpaid", and
  other red-flag phrases
- **Auto-scheduling** — APScheduler runs scrapers every 6 hours without
  manual intervention

## 🏗️ Architecture
DATA SOURCES BACKEND (FastAPI) DATABASE
──────────── ──────────────── ─────────
RemoteOK API ──► Scrapers (httpx + ──► Supabase
Himalayas API ──► BeautifulSoup) ──► PostgreSQL
ai-jobs.net ──► │
WWR RSS ──► Matching Engine
HN Hiring API ──► (spaCy + Keywords)
HuggingFace ──► │
APScheduler
(every 6 hours)

FRONTEND (Next.js 14 + Tailwind)
Deployed on Vercel ← REST API → Railway (Backend)

text


## 🛠️ Tech Stack

| Layer        | Technology             | Purpose                              |
|-------------|------------------------|--------------------------------------|
| Frontend    | Next.js 14 + Tailwind  | Dashboard UI, SSR, responsive design |
| Backend     | FastAPI + Python 3.11  | REST API, async scraping, NLP        |
| Database    | Supabase (PostgreSQL)  | Job storage, application tracker     |
| Scraping    | httpx + BeautifulSoup  | Async multi-source job fetching      |
| Scheduling  | APScheduler            | Automated 6-hour scraping cycles     |
| NLP         | spaCy + keywords       | JD parsing, skill extraction (V2+)   |
| Deployment  | Vercel + Railway       | Both free tier, GitHub CI/CD         |

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/remote-radar.git
cd remote-radar

# 2. Backend setup
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# → Edit .env with your Supabase credentials

# 3. Run database migration
# → Copy supabase/migrations/001_initial_schema.sql
# → Paste and run in Supabase SQL Editor

# 4. Start backend
uvicorn app.main:app --reload --port 8000
# → API docs at http://localhost:8000/docs

# 5. Frontend setup (new terminal)
cd frontend
npm install
cp .env.local.example .env.local
# → Edit .env.local with your API URL
npm run dev
# → Dashboard at http://localhost:3000
📁 Project Structure
text

remote-radar/
├── backend/           # FastAPI Python backend
│   ├── app/
│   │   ├── scrapers/  # Job source scrapers
│   │   ├── matching/  # Role + India + skill matching
│   │   ├── api/       # REST endpoints
│   │   └── config/    # YAML configs for roles, skills
├── frontend/          # Next.js 14 dashboard
│   ├── app/           # Page routes
│   └── components/    # UI components
└── supabase/
    └── migrations/    # Database schema
📊 What I Learned
Async web scraping at scale — httpx async client with retry logic,
rate limiting, and rotating user agents across 8 sources
NLP for information extraction — keyword matching + spaCy NER
for pulling skills, seniority signals, and location policy from raw JD text
Full-stack system design — designing a personal ETL pipeline:
extract (8 scrapers) → transform (matching engine) → load (PostgreSQL)
with APScheduler for automation
FastAPI best practices — Pydantic v2 schemas, async SQLAlchemy,
dependency injection, structured logging
Zero-cost infrastructure — Running a full production-grade
application for ₹0 using Vercel + Railway + Supabase free tiers
🗺️ Roadmap
 Phase 0: Bootstrap, schema, infrastructure
 Phase 1 (MVP): 3 scrapers + job feed dashboard + application tracker
 Phase 1.5: 3 more scrapers + scam detection + email digest
 Phase 2: Kanban tracker + company watchlist + skill gap dashboard
 Phase 2.5: NVIDIA NIM LLM integration for JD analysis
 Phase 3: Chrome extension + market trends + salary intelligence
📄 License
MIT — feel free to fork and adapt for your own job search!

Built by [Your Name] — a fresher hunting remote AI/ML roles from India 🇮🇳

text


---

## STEP 9: SETUP SCRIPTS

### 9.1 — `setup.sh` (One-command local setup)

```bash
#!/bin/bash
# setup.sh — RemoteRadar one-command setup script
# Run: bash setup.sh

set -e  # Exit on any error

echo "🎯 Setting up RemoteRadar..."
echo "──────────────────────────────────────"

# ── Check Prerequisites ──────────────────────────────────────────────────────
echo "📋 Checking prerequisites..."

command -v python3 >/dev/null 2>&1 || {
    echo "❌ Python 3 is required but not installed."
    exit 1
}

command -v node >/dev/null 2>&1 || {
    echo "❌ Node.js is required but not installed."
    exit 1
}

command -v git >/dev/null 2>&1 || {
    echo "❌ Git is required but not installed."
    exit 1
}

PYTHON_VERSION=$(python3 -c 'import sys; print(sys.version_info.minor)')
if [ "$PYTHON_VERSION" -lt "11" ]; then
    echo "❌ Python 3.11+ required. Found Python 3.$PYTHON_VERSION"
    exit 1
fi

echo "✅ Prerequisites OK"

# ── Backend Setup ─────────────────────────────────────────────────────────────
echo ""
echo "🐍 Setting up Python backend..."
cd backend

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
echo "✅ Python dependencies installed"

# Download spaCy model
python -m spacy download en_core_web_sm --quiet 2>/dev/null || echo "⚠️  spaCy model download skipped (needs internet)"

# Create .env from example
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "📄 Created backend/.env from .env.example"
    echo "⚠️  IMPORTANT: Edit backend/.env with your Supabase credentials!"
else
    echo "✅ backend/.env already exists"
fi

cd ..

# ── Frontend Setup ────────────────────────────────────────────────────────────
echo ""
echo "⚛️  Setting up Next.js frontend..."
cd frontend

npm install --silent
echo "✅ Node.js dependencies installed"

# Create .env.local from example
if [ ! -f ".env.local" ]; then
    cp .env.local.example .env.local
    echo "📄 Created frontend/.env.local from .env.local.example"
else
    echo "✅ frontend/.env.local already exists"
fi

cd ..

# ── Final Instructions ────────────────────────────────────────────────────────
echo ""
echo "──────────────────────────────────────"
echo "✅ RemoteRadar setup complete!"
echo ""
echo "📋 NEXT STEPS:"
echo ""
echo "1. Set up Supabase:"
echo "   → Go to supabase.com and create a project"
echo "   → Run supabase/migrations/001_initial_schema.sql in SQL Editor"
echo "   → Copy your project URL and API keys"
echo ""
echo "2. Configure environment:"
echo "   → Edit backend/.env with your Supabase credentials"
echo "   → Edit frontend/.env.local with NEXT_PUBLIC_API_URL"
echo ""
echo "3. Start the backend:"
echo "   cd backend"
echo "   source .venv/bin/activate"
echo "   uvicorn app.main:app --reload --port 8000"
echo ""
echo "4. Start the frontend (new terminal):"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "5. Verify:"
echo "   → Backend health: http://localhost:8000/health"
echo "   → API docs: http://localhost:8000/docs"
echo "   → Dashboard: http://localhost:3000"
echo ""
echo "🚀 Then run Phase 1 prompt to build the scrapers and job feed!"
STEP 10: FINAL VERIFICATION COMMANDS
After the AI generates all files, run these commands to verify
everything is set up correctly:

Bash

# ── 1. Backend: Install and verify imports ───────────────────────────────────
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Verify all modules import
python -c "
from app.config import get_settings
from app.models import JobORM, ApplicationORM, CompanyORM
from app.scrapers.base_scraper import BaseScraper
from app.api.jobs import router
from app.api.applications import router
print('✅ All backend modules import successfully')
"

# ── 2. Backend: Start server and hit health endpoint ─────────────────────────
# (In a separate terminal, with .env configured)
uvicorn app.main:app --reload --port 8000

# Test health endpoint
curl -s http://localhost:8000/health | python -m json.tool

# Expected output:
# {
#   "status": "healthy",
#   "version": "1.0.0",
#   "environment": "development",
#   "database": "connected",
#   "timestamp": "..."
# }

# ── 3. Backend: Run tests ─────────────────────────────────────────────────────
pytest tests/ -v

# ── 4. Frontend: Type check and build ────────────────────────────────────────
cd ../frontend
npm install
npx tsc --noEmit  # Should show 0 errors
npm run build     # Should complete without errors
npm run dev       # Should start on localhost:3000

# ── 5. Database: Verify schema in Supabase ───────────────────────────────────
# Run this in Supabase SQL Editor:
SELECT
    table_name,
    (SELECT COUNT(*) FROM information_schema.columns
     WHERE table_name = t.table_name
       AND table_schema = 'public') AS column_count
FROM information_schema.tables t
WHERE table_schema = 'public'
  AND table_type = 'BASE TABLE'
ORDER BY table_name;

-- Expected output:
-- applications | 15 columns
-- companies    | 11 columns
-- jobs         | 28 columns
-- user_profile |  6 columns

-- Verify seed data:
SELECT COUNT(*) FROM companies;       -- Should be 20
SELECT skills FROM user_profile;      -- Should show your skill array
IMPORTANT NOTES & GOTCHAS
❌ DO NOT DO THESE IN PHASE 0:
Do NOT implement any scraping logic — that's Phase 1
Do NOT build any real UI — stubs only
Do NOT implement the matching engine — that's Phase 1
Do NOT set up APScheduler with jobs — that's Phase 1
Do NOT use asyncpg driver if you haven't installed it separately
(it's included via sqlalchemy async extras)
Do NOT commit .env or .env.local files to git (ever)
Do NOT use Supabase local Docker — always use Supabase cloud free tier
⚠️ COMMON MISTAKES TO AVOID:
Supabase URL format: Must be https://xxxxx.supabase.co
(no trailing slash)
Database URL: Use postgresql:// NOT postgresql+asyncpg://
in the .env file — config.py's _build_async_url() handles
the conversion
CORS: ALLOWED_ORIGINS must be a JSON array string in .env:
ALLOWED_ORIGINS=["http://localhost:3000"]
spaCy model: en_core_web_sm download may fail in some networks
— this is non-critical for Phase 0; it's only needed in Phase 3
Port conflicts: FastAPI runs on 8000, Next.js on 3000.
If ports are taken, change in uvicorn args and next.config.js
Python version: Must be 3.11+. pydantic-settings v2 and
fastapi 0.115 require it
🔐 SECURITY NOTES:
The SUPABASE_SERVICE_ROLE_KEY bypasses Row Level Security.
This is intentional for a single-user personal tool — no RLS needed.
Never expose SUPABASE_SERVICE_ROLE_KEY in frontend code.
Frontend should only ever use SUPABASE_ANON_KEY.
This tool has NO authentication — it's 100% personal and should
NOT be deployed publicly without adding auth first.
📦 PACKAGE NOTES:
asyncpg is installed as part of SQLAlchemy async extras via
sqlalchemy[asyncio] — verify it's in requirements.txt
httpx[http2] requires the h2 package — included automatically
If psycopg2-binary fails on Apple Silicon, try psycopg2 with
brew install libpq first
text


====================================================
## PHASE 0 VERIFICATION CHECKLIST

Run through this checklist manually after Phase 0 is complete.
Do NOT proceed to Phase 1 until all boxes are checked.

### Infrastructure
- [ ] Git repository initialized at `github.com/<you>/remote-radar`
- [ ] All folders created exactly per the structure above
- [ ] `.gitignore` in place — `git status` shows no `.env` files
- [ ] `setup.sh` runs without errors

### Backend
- [ ] Python virtual environment created in `backend/.venv/`
- [ ] All packages from `requirements.txt` installed without errors
- [ ] `backend/.env` created from `.env.example` with real Supabase values
- [ ] All modules import without errors:
  - [ ] `app.config` — Settings loads
  - [ ] `app.models` — All ORM + Pydantic models importable
  - [ ] `app.scrapers.base_scraper` — BaseScraper importable
  - [ ] `app.api.jobs`, `app.api.applications`, etc. — all importable
- [ ] `uvicorn app.main:app --reload` starts without errors
- [ ] `GET http://localhost:8000/` returns `{"message": "RemoteRadar API", ...}`
- [ ] `GET http://localhost:8000/health` returns `{"status": "healthy", ...}`
- [ ] `GET http://localhost:8000/docs` shows Swagger UI with all routes
- [ ] `pytest tests/ -v` — all tests pass (or skip gracefully)

### Database
- [ ] Supabase project created at supabase.com
- [ ] `001_initial_schema.sql` executed in Supabase SQL Editor
- [ ] 4 tables exist: `jobs`, `applications`, `companies`, `user_profile`
- [ ] `user_profile` table has 1 row (the seed data with your skills)
- [ ] `companies` table has 20 rows (the pre-seeded watchlist)
- [ ] Health check shows `"database": "connected"` — DB connection works

### Frontend
- [ ] `npm install` completes without errors in `frontend/`
- [ ] `frontend/.env.local` created with `NEXT_PUBLIC_API_URL=http://localhost:8000`
- [ ] `npx tsc --noEmit` shows 0 TypeScript errors
- [ ] `npm run dev` starts without errors
- [ ] `http://localhost:3000` shows the Phase 0 bootstrap page
- [ ] Page shows "Phase 0: Infrastructure ready ✅"
- [ ] "→ View API Docs" link works and opens `/docs`

### Configuration Files
- [ ] `backend/config/role_config.yaml` — valid YAML, all categories present
- [ ] `backend/config/skills.yaml` — valid YAML, skills updated to YOUR skills
- [ ] `backend/config/companies.yaml` — valid YAML

### CI/CD
- [ ] `.github/workflows/ci.yml` — CI runs on push to main
- [ ] First GitHub Actions run completes (lint + type check pass)

### Docker (Optional)
- [ ] `docker-compose up -d` starts backend container
- [ ] `curl http://localhost:8000/health` returns healthy from Docker container

---

**✅ Once ALL boxes above are checked, you are ready for Phase 1.**

**Phase 1 will add:**
- 3 real job scrapers (RemoteOK, Himalayas, ai-jobs.net)
- The full matching engine (role + India + skill scoring)
- Complete job feed UI with filters
- Application tracker (table view)
- APScheduler (auto-scrape every 6 hours)
====================================================