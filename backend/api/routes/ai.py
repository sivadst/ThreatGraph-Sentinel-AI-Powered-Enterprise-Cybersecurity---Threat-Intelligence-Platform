from fastapi import APIRouter, Depends
from backend.api.deps import get_current_user
from database.models import User
from ml.inference import ai_manager
import numpy as np

router = APIRouter()

@router.post("/risk_score")
async def calculate_risk(
    features: list[float],
    current_user: User = Depends(get_current_user)
):
    try:
        X = np.array(features).reshape(1, -1)
        score = ai_manager.calculate_risk(X)[0]
        return {"risk_score": float(score)}
    except Exception as e:
        return {"error": str(e)}

@router.post("/mitre_map")
async def map_mitre(
    text: str,
    current_user: User = Depends(get_current_user)
):
    result = ai_manager.map_mitre(text)
    return result
