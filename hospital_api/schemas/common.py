from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, PositiveInt

RecordId = PositiveInt
PersonName = Annotated[str, Field(min_length=1, max_length=50)]
Phone = Annotated[str, Field(min_length=1, max_length=20)]


class InputSchema(BaseModel):
    """Request body: unknown fields are rejected, enums are passed on as plain values."""

    model_config = ConfigDict(extra="forbid", use_enum_values=True, str_strip_whitespace=True)


class ReadSchema(BaseModel):
    """Response body built from an ORM object."""

    model_config = ConfigDict(from_attributes=True)

    id: RecordId


class PageParams(BaseModel):
    limit: int = Field(50, ge=1, le=100)
    offset: int = Field(0, ge=0)


class Page[ItemT](BaseModel):
    items: list[ItemT]
    total: int
    limit: int
    offset: int
