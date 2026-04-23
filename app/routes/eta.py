from fastapi import APIRouter
from app.services.eta_service import calculate_eta

router = APIRouter()

@router.post("/")
def get_eta(data: dict):
    result = calculate_eta(data)
    return {"eta_minutes": result}