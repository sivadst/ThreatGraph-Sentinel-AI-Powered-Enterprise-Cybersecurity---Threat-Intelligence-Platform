from fastapi import APIRouter, Depends
from backend.api.deps import get_current_user
from database.models import User
from ml.ioc.enrichment import ioc_service

router = APIRouter()

@router.get("/enrich")
async def enrich_ioc(
    value: str,
    type: str = "ip",
    current_user: User = Depends(get_current_user)
):
    result = ioc_service.enrich(value, type)
    return result
