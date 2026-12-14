from typing import Annotated

from pydantic import Field

from hospital_api.schemas.common import InputSchema, ReadSchema

IcdCode = Annotated[str, Field(min_length=1, max_length=10)]
DiagnosisName = Annotated[str, Field(min_length=1, max_length=200)]


class DiagnosisCreate(InputSchema):
    icd_code: IcdCode
    name: DiagnosisName


class DiagnosisUpdate(InputSchema):
    icd_code: IcdCode | None = None
    name: DiagnosisName | None = None


class DiagnosisRead(DiagnosisCreate, ReadSchema):
    pass
