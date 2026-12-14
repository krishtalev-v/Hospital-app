"""Allowed values of constrained columns.

The values mirror the CHECK constraints in the database and are stored there as-is.
"""

from enum import StrEnum


class WardType(StrEnum):
    GENERAL = "загальна"
    SINGLE = "одномісна"
    INTENSIVE_CARE = "інтенсивна терапія"


class AppointmentStatus(StrEnum):
    SCHEDULED = "заплановано"
    COMPLETED = "завершено"
    CANCELLED = "скасовано"


class Sex(StrEnum):
    MALE = "Ч"
    FEMALE = "Ж"


class BloodType(StrEnum):
    O_POSITIVE = "O+"
    O_NEGATIVE = "O-"
    A_POSITIVE = "A+"
    A_NEGATIVE = "A-"
    B_POSITIVE = "B+"
    B_NEGATIVE = "B-"
    AB_POSITIVE = "AB+"
    AB_NEGATIVE = "AB-"
