from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Return the health status of the Platform API."""
    return {
        "status": "ok",
        "service": "platform-api",
    }
