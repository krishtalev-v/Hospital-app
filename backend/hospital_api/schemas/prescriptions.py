from datetime import date
from typing import Annotated

from pydantic import Field

from hospital_api.schemas.common import InputSchema, ReadSchema, RecordId

Dose = Annotated[str, Field(min_length=1, max_length=50)]
Frequency = Annotated[str, Field(min_length=1, max_length=100)]


class PrescriptionCreate(InputSchema):
    patient_id: RecordId
    doctor_id: RecordId
    medication_id: RecordId
    dose: Dose
    frequency: Frequency
    start_date: date = Field(default_factory=date.today)
    end_date: date | None = None


class PrescriptionUpdate(InputSchema):
    patient_id: RecordId | None = None
    doctor_id: RecordId | None = None
    medication_id: RecordId | None = None
    dose: Dose | None = None
    frequency: Frequency | None = None
    start_date: date | None = None
    end_date: date | None = None


class PrescriptionRead(PrescriptionCreate, ReadSchema):
    pass
