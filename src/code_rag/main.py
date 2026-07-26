from fastapi import FastAPI

from code_rag.api.routers.health import router as health_router
from code_rag.config.settings import get_settings


def create_app() -> FastAPI:
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.app_debug,
        description=(
            "API for indexing and analyzing source-code repositories "
            "with retrieval-augmented generation."
        ),
    )

    application.include_router(health_router)

    return application


app = create_app()