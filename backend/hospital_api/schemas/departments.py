from typing import Annotated

from pydantic import Field

from hospital_api.schemas.common import InputSchema, Phone, ReadSchema

DepartmentName = Annotated[str, Field(min_length=1, max_length=100)]
Floor = Annotated[int, Field(ge=0)]


class DepartmentCreate(InputSchema):
    name: DepartmentName
    floor: Floor | None = None
    phone: Phone | None = None


class DepartmentUpdate(InputSchema):
    name: DepartmentName | None = None
    floor: Floor | None = None
    phone: Phone | None = None


class DepartmentRead(DepartmentCreate, ReadSchema):
    pass
