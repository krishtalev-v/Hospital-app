from datetime import date

from pydantic import Field

from hospital_api.schemas.common import InputSchema, ReadSchema, RecordId


class HospitalizationCreate(InputSchema):
    patient_id: RecordId
    ward_id: RecordId
    attending_doctor_id: RecordId
    diagnosis_id: RecordId | None = None
    admission_date: date = Field(default_factory=date.today)
    discharge_date: date | None = None


class HospitalizationUpdate(InputSchema):
    patient_id: RecordId | None = None
    ward_id: RecordId | None = None
    attending_doctor_id: RecordId | None = None
    diagnosis_id: RecordId | None = None
    admission_date: date | None = None
    discharge_date: date | None = None


class HospitalizationRead(HospitalizationCreate, ReadSchema):
    pass
