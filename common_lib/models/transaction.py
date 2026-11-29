from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SubtransactionDTO(BaseModel):
    model_config = ConfigDict(extra="ignore")

    date_operation: datetime
    number: str
    amount_ttc: Decimal
    memo: str | None = None
    flags: str | None = None
    grpflg: int | None = None
    status: object | None = None
    tva: Decimal | None = None
    tva_memo: str | None = None

    @field_validator('amount_ttc', 'tva', mode='before')
    @classmethod
    def reject_non_finite_subtransaction_decimal(cls, value):
        if isinstance(value, Decimal) and not value.is_finite():
            raise ValueError('Decimal values must be finite')
        return value


class TransactionDTO(BaseModel):
    model_config = ConfigDict(extra="ignore")

    date_operation: datetime
    date_valeur: datetime | None = None
    number: str | None = None
    amount_ttc: Decimal
    memo: str | None = None
    payee: str | None = None
    transfer: str | None = None
    flags: str | None = None
    grpflg: int | None = None
    status: object | None = None
    subtransactions: list[SubtransactionDTO] = Field(default_factory=list)

    @field_validator('amount_ttc', mode='before')
    @classmethod
    def reject_non_finite_transaction_decimal(cls, value):
        if isinstance(value, Decimal) and not value.is_finite():
            raise ValueError('Decimal values must be finite')
        return value
