from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import IntegrityError

from hospital_api.api import health
from hospital_api.api.errors import integrity_error_handler
from hospital_api.api.resources import api_router
from hospital_api.config import get_settings
from hospital_api.database import engine


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    engine.dispose()


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Hospital API", version="1.0.0", lifespan=lifespan)
    app.include_router(health.router)
    app.include_router(api_router, prefix="/api/v1")
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    if settings.frontend_dir is not None:
        # Mounted last so that the API and /docs routes take precedence.
        app.mount("/", StaticFiles(directory=settings.frontend_dir, html=True), name="frontend")
    return app


app = create_app()
