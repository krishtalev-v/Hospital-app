"""The tables exposed by the API."""

from fastapi import APIRouter

from hospital_api import models
from hospital_api.api.crud import CrudResource, build_crud_router
from hospital_api.schemas import (
    appointments,
    departments,
    diagnoses,
    doctors,
    hospitalizations,
    medications,
    patients,
    prescriptions,
    wards,
)

RESOURCES = (
    CrudResource(
        path="departments",
        label="department",
        model=models.Department,
        read_schema=departments.DepartmentRead,
        create_schema=departments.DepartmentCreate,
        update_schema=departments.DepartmentUpdate,
    ),
    CrudResource(
        path="doctors",
        label="doctor",
        model=models.Doctor,
        read_schema=doctors.DoctorRead,
        create_schema=doctors.DoctorCreate,
        update_schema=doctors.DoctorUpdate,
    ),
    CrudResource(
        path="wards",
        label="ward",
        model=models.Ward,
        read_schema=wards.WardRead,
        create_schema=wards.WardCreate,
        update_schema=wards.WardUpdate,
    ),
    CrudResource(
        path="patients",
        label="patient",
        model=models.Patient,
        read_schema=patients.PatientRead,
        create_schema=patients.PatientCreate,
        update_schema=patients.PatientUpdate,
    ),
    CrudResource(
        path="diagnoses",
        label="diagnosis",
        model=models.Diagnosis,
        read_schema=diagnoses.DiagnosisRead,
        create_schema=diagnoses.DiagnosisCreate,
        update_schema=diagnoses.DiagnosisUpdate,
    ),
    CrudResource(
        path="medications",
        label="medication",
        model=models.Medication,
        read_schema=medications.MedicationRead,
        create_schema=medications.MedicationCreate,
        update_schema=medications.MedicationUpdate,
    ),
    CrudResource(
        path="hospitalizations",
        label="hospitalization",
        model=models.Hospitalization,
        read_schema=hospitalizations.HospitalizationRead,
        create_schema=hospitalizations.HospitalizationCreate,
        update_schema=hospitalizations.HospitalizationUpdate,
    ),
    CrudResource(
        path="prescriptions",
        label="prescription",
        model=models.Prescription,
        read_schema=prescriptions.PrescriptionRead,
        create_schema=prescriptions.PrescriptionCreate,
        update_schema=prescriptions.PrescriptionUpdate,
    ),
    CrudResource(
        path="appointments",
        label="appointment",
        model=models.Appointment,
        read_schema=appointments.AppointmentRead,
        create_schema=appointments.AppointmentCreate,
        update_schema=appointments.AppointmentUpdate,
    ),
)

api_router = APIRouter()
for resource in RESOURCES:
    api_router.include_router(build_crud_router(resource))
