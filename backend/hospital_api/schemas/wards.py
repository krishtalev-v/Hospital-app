from typing import Annotated

from pydantic import Field, PositiveInt

from hospital_api.enums import WardType
from hospital_api.schemas.common import InputSchema, ReadSchema, RecordId

WardNumber = Annotated[str, Field(min_length=1, max_length=10)]


class WardCreate(InputSchema):
    number: WardNumber
    department_id: RecordId
    type: WardType = WardType.GENERAL
    capacity: PositiveInt


class WardUpdate(InputSchema):
    number: WardNumber | None = None
    department_id: RecordId | None = None
    type: WardType | None = None
    capacity: PositiveInt | None = None


class WardRead(WardCreate, ReadSchema):
    pass
