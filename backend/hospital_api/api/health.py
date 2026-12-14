from fastapi import APIRouter
from sqlalchemy import text

from hospital_api.database import SessionDep

router = APIRouter(tags=["health"])


@router.get("/health", summary="Check that the service can reach the database")
def health(session: SessionDep) -> dict[str, str]:
    session.execute(text("SELECT 1"))
    return {"status": "ok"}
