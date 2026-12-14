from datetime import date
from typing import Annotated

from pydantic import Field

from hospital_api.schemas.common import InputSchema, PersonName, Phone, ReadSchema, RecordId

Specialty = Annotated[str, Field(min_length=1, max_length=100)]
Email = Annotated[str, Field(max_length=100, pattern=r"^[^@\s]+@[^@\s]+$")]


class DoctorCreate(InputSchema):
    last_name: PersonName
    first_name: PersonName
    patronymic: PersonName | None = None
    specialty: Specialty
    department_id: RecordId | None = None
    phone: Phone | None = None
    email: Email | None = None
    hire_date: date | None = Field(default_factory=date.today)


class DoctorUpdate(InputSchema):
    last_name: PersonName | None = None
    first_name: PersonName | None = None
    patronymic: PersonName | None = None
    specialty: Specialty | None = None
    department_id: RecordId | None = None
    phone: Phone | None = None
    email: Email | None = None
    hire_date: date | None = None


class DoctorRead(DoctorCreate, ReadSchema):
    pass
