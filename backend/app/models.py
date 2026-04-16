# backend/app/models.py

from sqlalchemy import (
    Column, String, Text, Boolean, Float, Integer,
    DateTime, Date, ARRAY, SmallInteger, ForeignKey, Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pydantic import BaseModel, ConfigDict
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
    model_config = ConfigDict(from_attributes=True)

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
    id: uuid.UUID
    skills_nice_to_have: List[str] = []
    scam_flags: List[str] = []

class JobDetailResponse(JobResponse):
    description: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None

class ApplicationCreate(BaseModel):
    company: str
    role_title: str
    job_url: Optional[str] = None
    job_id: Optional[uuid.UUID] = None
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
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    company: str
    role_title: str
    job_url: Optional[str] = None
    status: str
    applied_date: Optional[date] = None
    resume_version: Optional[str] = None
    cover_letter_used: bool = False
    follow_up_date: Optional[date] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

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
