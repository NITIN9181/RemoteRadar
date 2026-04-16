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
