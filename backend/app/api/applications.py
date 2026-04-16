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
