from datetime import datetime

from hospital_api.enums import AppointmentStatus
from hospital_api.schemas.common import InputSchema, ReadSchema, RecordId


class AppointmentCreate(InputSchema):
    patient_id: RecordId
    doctor_id: RecordId
    appointment_time: datetime
    complaints: str | None = None
    status: AppointmentStatus = AppointmentStatus.SCHEDULED


class AppointmentUpdate(InputSchema):
    patient_id: RecordId | None = None
    doctor_id: RecordId | None = None
    appointment_time: datetime | None = None
    complaints: str | None = None
    status: AppointmentStatus | None = None


class AppointmentRead(AppointmentCreate, ReadSchema):
    created_at: datetime
