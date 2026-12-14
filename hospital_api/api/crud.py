"""A router factory that exposes one table as a REST resource."""

from dataclasses import dataclass
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from hospital_api.database import SessionDep
from hospital_api.models import Entity
from hospital_api.repository import Repository
from hospital_api.schemas.common import InputSchema, Page, PageParams, ReadSchema, RecordId


@dataclass(frozen=True, slots=True)
class CrudResource:
    path: str
    label: str
    model: type[Entity]
    read_schema: type[ReadSchema]
    create_schema: type[InputSchema]
    update_schema: type[InputSchema]


def build_crud_router(resource: CrudResource) -> APIRouter:
    """Build list, get, create, update and delete endpoints for a resource."""
    router = APIRouter(prefix=f"/{resource.path}", tags=[resource.path])

    def get_repository(session: SessionDep) -> Repository[Entity]:
        return Repository(session, resource.model)

    RepositoryDep = Annotated[Repository[Entity], Depends(get_repository)]

    def get_existing(record_id: RecordId, repository: RepositoryDep) -> Entity:
        entity = repository.get(record_id)
        if entity is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                f"{resource.label.capitalize()} {record_id} not found.",
            )
        return entity

    ExistingDep = Annotated[Entity, Depends(get_existing)]

    @router.get("", response_model=Page[resource.read_schema], summary=f"List {resource.path}")
    def list_records(repository: RepositoryDep, page: Annotated[PageParams, Query()]) -> dict:
        items, total = repository.get_page(limit=page.limit, offset=page.offset)
        return {"items": items, "total": total, "limit": page.limit, "offset": page.offset}

    @router.get("/{record_id}", response_model=resource.read_schema, summary=f"Get {resource.label}")
    def get_record(entity: ExistingDep) -> Entity:
        return entity

    @router.post(
        "",
        response_model=resource.read_schema,
        status_code=status.HTTP_201_CREATED,
        summary=f"Create {resource.label}",
    )
    def create_record(payload: resource.create_schema, repository: RepositoryDep) -> Entity:
        return repository.create(payload.model_dump())

    @router.patch(
        "/{record_id}",
        response_model=resource.read_schema,
        summary=f"Update {resource.label}",
    )
    def update_record(
        payload: resource.update_schema,
        entity: ExistingDep,
        repository: RepositoryDep,
    ) -> Entity:
        return repository.update(entity, payload.model_dump(exclude_unset=True))

    @router.delete(
        "/{record_id}",
        status_code=status.HTTP_204_NO_CONTENT,
        summary=f"Delete {resource.label}",
    )
    def delete_record(entity: ExistingDep, repository: RepositoryDep) -> None:
        repository.delete(entity)

    return router
