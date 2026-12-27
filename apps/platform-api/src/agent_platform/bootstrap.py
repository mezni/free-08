from fastapi import FastAPI

from agent_platform.entrypoints.api.routers.health import router as health_router


def create_application() -> FastAPI:
    application = FastAPI(
        title="Agent Platform API",
        version="0.1.0",
    )

    application.include_router(health_router)

    return application
