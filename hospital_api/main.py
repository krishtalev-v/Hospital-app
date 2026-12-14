from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.exc import IntegrityError

from hospital_api.api import health
from hospital_api.api.errors import integrity_error_handler
from hospital_api.api.resources import api_router
from hospital_api.database import engine


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(title="Hospital API", version="1.0.0", lifespan=lifespan)
    app.include_router(health.router)
    app.include_router(api_router, prefix="/api/v1")
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    return app


app = create_app()
