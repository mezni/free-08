from fastapi import FastAPI

from platform_api.entrypoints.api.routers.health import router as health_router


def create_application() -> FastAPI:
    """Create and configure the Platform API application."""

    application = FastAPI(
        title="Agent Platform API",
        description="Enterprise Agent Platform REST API",
        version="0.1.1",
    )

    application.include_router(health_router)

    return application
