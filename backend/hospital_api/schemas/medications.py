from decimal import Decimal
from typing import Annotated

from pydantic import Field, NonNegativeInt

from hospital_api.schemas.common import InputSchema, ReadSchema

MedicationName = Annotated[str, Field(min_length=1, max_length=100)]
ShortText = Annotated[str, Field(min_length=1, max_length=50)]
Price = Annotated[Decimal, Field(ge=0, max_digits=10, decimal_places=2)]


class MedicationCreate(InputSchema):
    name: MedicationName
    dosage_form: ShortText
    dosage: ShortText | None = None
    price: Price | None = None
    stock_quantity: NonNegativeInt = 0


class MedicationUpdate(InputSchema):
    name: MedicationName | None = None
    dosage_form: ShortText | None = None
    dosage: ShortText | None = None
    price: Price | None = None
    stock_quantity: NonNegativeInt | None = None


class MedicationRead(MedicationCreate, ReadSchema):
    pass
