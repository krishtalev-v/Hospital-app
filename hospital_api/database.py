from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from hospital_api.config import get_settings

_settings = get_settings()

engine = create_engine(
    str(_settings.database_url),
    echo=_settings.sql_echo,
    pool_pre_ping=True,
)

SessionFactory = sessionmaker(engine, expire_on_commit=False)


def get_session() -> Iterator[Session]:
    """Provide one session per request; uncommitted work is rolled back on close."""
    with SessionFactory() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
