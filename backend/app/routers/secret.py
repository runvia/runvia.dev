from fastapi import APIRouter, Depends

from app.auth import get_current_user

router = APIRouter()


@router.get("", dependencies=[Depends(get_current_user)])
def read_secret() -> dict[str, str]:
    return {"secret": "🔒 top-secret data"}
