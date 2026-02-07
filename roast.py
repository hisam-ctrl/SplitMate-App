from fastapi import APIRouter, Depends
from app.utils.ai_roaster import generate_roast
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/{target_username}")
async def roast_user(target_username: str, current_user: User = Depends(get_current_user)):
    """Generate a sarcastic roast for a user based on their balance"""
    roast = generate_roast(target_username)
    return {"roast": roast, "emoji": "😏"}