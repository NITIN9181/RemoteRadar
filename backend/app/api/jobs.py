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
