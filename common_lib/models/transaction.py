from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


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
