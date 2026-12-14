from collections.abc import Mapping, Sequence
from typing import Any

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from hospital_api.models import Entity


class Repository[ModelT: Entity]:
    """Create, read, update and delete records of one table."""

    def __init__(self, session: Session, model: type[ModelT]) -> None:
        self._session = session
        self._model = model

    def get(self, record_id: int) -> ModelT | None:
        return self._session.get(self._model, record_id)

    def get_page(self, *, limit: int, offset: int) -> tuple[Sequence[ModelT], int]:
        query = select(self._model).order_by(self._model.id).limit(limit).offset(offset)
        items = self._session.scalars(query).all()
        total = self._session.scalar(select(func.count()).select_from(self._model)) or 0
        return items, total

    def create(self, values: Mapping[str, Any]) -> ModelT:
        entity = self._model(**values)
        self._session.add(entity)
        self._session.commit()
        self._session.refresh(entity)
        return entity

    def update(self, entity: ModelT, values: Mapping[str, Any]) -> ModelT:
        for field, value in values.items():
            setattr(entity, field, value)
        self._session.commit()
        return entity

    def delete(self, entity: ModelT) -> None:
        self._session.delete(entity)
        self._session.commit()
