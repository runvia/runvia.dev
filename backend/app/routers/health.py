from fastapi import APIRouter

router: APIRouter = APIRouter()


@router.get("", tags=["Health"])
def health_check() -> dict[str, str]:
    """
    Simple health check endpoint
    """
    return {"status": "OK"}
