# backend/app/api/companies.py
from fastapi import APIRouter
router = APIRouter()

@router.get("/companies")
async def list_companies():
    return {"companies": [], "total": 0}
