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
