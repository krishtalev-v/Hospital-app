from datetime import date
from typing import Annotated

from pydantic import Field

from hospital_api.enums import BloodType, Sex
from hospital_api.schemas.common import InputSchema, PersonName, Phone, ReadSchema

PolicyNumber = Annotated[str, Field(min_length=1, max_length=30)]


class PatientCreate(InputSchema):
    last_name: PersonName
    first_name: PersonName
    patronymic: PersonName | None = None
    birth_date: date
    sex: Sex | None = None
    phone: Phone | None = None
    address: str | None = None
    policy_number: PolicyNumber | None = None
    blood_type: BloodType | None = None


class PatientUpdate(InputSchema):
    last_name: PersonName | None = None
    first_name: PersonName | None = None
    patronymic: PersonName | None = None
    birth_date: date | None = None
    sex: Sex | None = None
    phone: Phone | None = None
    address: str | None = None
    policy_number: PolicyNumber | None = None
    blood_type: BloodType | None = None


class PatientRead(PatientCreate, ReadSchema):
    pass
