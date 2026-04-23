from fastapi import APIRouter
from app.services.ranking_service import rank_drivers

router = APIRouter()

@router.post("/")
def get_ranking(data: dict):
    return rank_drivers(data)