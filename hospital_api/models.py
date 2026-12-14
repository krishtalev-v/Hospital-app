"""ORM mapping of the existing `hospital` database.

The schema is owned by the database; these classes describe it and are never used
to create or migrate tables.
"""

from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import CHAR, ForeignKey, Numeric, String, Text, func, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Entity(Base):
    """A table with an auto-generated integer primary key."""

    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True)


class Department(Entity):
    __tablename__ = "departments"

    name: Mapped[str] = mapped_column(String(100), unique=True)
    floor: Mapped[int | None]
    phone: Mapped[str | None] = mapped_column(String(20))


class Doctor(Entity):
    __tablename__ = "doctors"

    last_name: Mapped[str] = mapped_column(String(50))
    first_name: Mapped[str] = mapped_column(String(50))
    patronymic: Mapped[str | None] = mapped_column(String(50))
    specialty: Mapped[str] = mapped_column(String(100))
    department_id: Mapped[int | None] = mapped_column(ForeignKey("departments.id"))
    phone: Mapped[str | None] = mapped_column(String(20))
    email: Mapped[str | None] = mapped_column(String(100), unique=True)
    hire_date: Mapped[date | None] = mapped_column(server_default=func.current_date())


class Ward(Entity):
    __tablename__ = "wards"

    number: Mapped[str] = mapped_column(String(10), unique=True)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))
    type: Mapped[str] = mapped_column(String(30), server_default=text("'загальна'"))
    capacity: Mapped[int]


class Patient(Entity):
    __tablename__ = "patients"

    last_name: Mapped[str] = mapped_column(String(50))
    first_name: Mapped[str] = mapped_column(String(50))
    patronymic: Mapped[str | None] = mapped_column(String(50))
    birth_date: Mapped[date]
    sex: Mapped[str | None] = mapped_column(CHAR(1))
    phone: Mapped[str | None] = mapped_column(String(20))
    address: Mapped[str | None] = mapped_column(Text)
    policy_number: Mapped[str | None] = mapped_column(String(30), unique=True)
    blood_type: Mapped[str | None] = mapped_column(String(5))


class Diagnosis(Entity):
    __tablename__ = "diagnoses"

    icd_code: Mapped[str] = mapped_column(String(10), unique=True)
    name: Mapped[str] = mapped_column(String(200))


class Medication(Entity):
    __tablename__ = "medications"

    name: Mapped[str] = mapped_column(String(100))
    dosage_form: Mapped[str] = mapped_column(String(50))
    dosage: Mapped[str | None] = mapped_column(String(50))
    price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    stock_quantity: Mapped[int] = mapped_column(server_default=text("0"))


class Hospitalization(Entity):
    __tablename__ = "hospitalizations"

    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"))
    ward_id: Mapped[int] = mapped_column(ForeignKey("wards.id"))
    attending_doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id"))
    diagnosis_id: Mapped[int | None] = mapped_column(ForeignKey("diagnoses.id"))
    admission_date: Mapped[date] = mapped_column(server_default=func.current_date())
    discharge_date: Mapped[date | None]


class Prescription(Entity):
    __tablename__ = "prescriptions"

    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"))
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id"))
    medication_id: Mapped[int] = mapped_column(ForeignKey("medications.id"))
    dose: Mapped[str] = mapped_column(String(50))
    frequency: Mapped[str] = mapped_column(String(100))
    start_date: Mapped[date] = mapped_column(server_default=func.current_date())
    end_date: Mapped[date | None]


class Appointment(Entity):
    __tablename__ = "appointments"

    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"))
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id"))
    appointment_time: Mapped[datetime]
    complaints: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), server_default=text("'заплановано'"))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
